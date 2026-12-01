---
published: false
date: 2026-12-19
title: "Building Civil 3D plugins in VS Code"
description: "No Visual Studio required: the .NET SDK, one project file, a HELLO command, and a debugger attached to Civil 3D. Plus the things that bit me along the way."
kicker: "Civil 3D automation"
tags: [civil-3d, autocad, csharp, dotnet, vs-code, automation]
---

<!--
TK notes:
- "What bit me" section: swap in your own war stories, keep or cut the ones I seeded from our earlier sessions.
- Paths assume a default C:\Program Files\Autodesk\AutoCAD 2027 install.
-->

Every Civil 3D API tutorial I found starts the same way: install Visual Studio, pick the class library template, add references through a dialog. That's fine if you live in Visual Studio. I don't. I already write my LISP, SQL and web pages in VS Code, and I wanted one editor for all of it. So here's how I build Civil 3D plugins with nothing but VS Code and the free .NET SDK.

This is the setup the rest of my C# posts build on, starting with Monday's [layer table round trip](/blog/2026/12/21/layer-table-csv-round-trip/).

## Why VS Code (and when you'd still want Visual Studio)

- **One editor for everything.** C#, AutoLISP (Autodesk publishes its own [AutoLISP extension](https://marketplace.visualstudio.com/items?itemName=Autodesk.autolispext) for VS Code), SQL, Markdown, HTML.
- **It's light.** It opens fast, and the project is a folder and a text file instead of a solution you have to click through.
- **I can edit anywhere.** The code lives in git, so I can read and write it on any machine. Building is a different story (more on that below).

Visual Studio still wins on a few things: a more polished debugger, designers for WPF dialogs, and it's what Autodesk officially lists for each release. If you're building big UI-heavy tools, use it. For commands that read and fix drawings, VS Code is plenty.

## Which .NET goes with which Civil 3D

This is the part that changed under everyone's feet, so check it first.

| Civil 3D | Target framework |
|---|---|
| 2021 to 2024 | .NET Framework 4.8 |
| 2025, 2026 | .NET 8 (`net8.0-windows`) |
| 2027 | .NET 10 (`net10.0-windows`) |

Two wrinkles:

- **2027 isn't binary compatible with 2025 and 2026.** A DLL built for one won't load in the other. Recompile for each.
- **2025 and 2026 got .NET 10 runtime updates during 2026**, because Microsoft's support for .NET 8 ended in November. Plugins built for .NET 8 are expected to keep working on the updated releases, but it's worth one test after you install the update.

Everything below targets 2027. For 2025 or 2026, change the framework and the install path.

## Install

1. **The .NET SDK.** On Windows 11: `winget install Microsoft.DotNet.SDK.10`. Check it with `dotnet --version`.
2. **VS Code**, plus the **C#** extension from Microsoft. That extension is enough for building and debugging. The C# Dev Kit adds a solution explorer and test runner, but it's licensed like Visual Studio Community, so read the terms before you put it on a work machine.

On a locked-down work machine, this is a conversation with IT, not a workaround.

## The project file

Make a folder, open it in VS Code, and create one file, `HelloCivil.csproj`:

```xml
<Project Sdk="Microsoft.NET.Sdk">

  <PropertyGroup>
    <TargetFramework>net10.0-windows</TargetFramework>
    <PlatformTarget>x64</PlatformTarget>
    <ImplicitUsings>disable</ImplicitUsings>
    <Nullable>disable</Nullable>
    <AcadDir>C:\Program Files\Autodesk\AutoCAD 2027\</AcadDir>
  </PropertyGroup>

  <ItemGroup>
    <Reference Include="AcCoreMgd"><HintPath>$(AcadDir)AcCoreMgd.dll</HintPath><Private>False</Private></Reference>
    <Reference Include="AcDbMgd"><HintPath>$(AcadDir)AcDbMgd.dll</HintPath><Private>False</Private></Reference>
    <Reference Include="AcMgd"><HintPath>$(AcadDir)AcMgd.dll</HintPath><Private>False</Private></Reference>
    <Reference Include="AecBaseMgd"><HintPath>$(AcadDir)ACA\AecBaseMgd.dll</HintPath><Private>False</Private></Reference>
    <Reference Include="AeccDbMgd"><HintPath>$(AcadDir)C3D\AeccDbMgd.dll</HintPath><Private>False</Private></Reference>
  </ItemGroup>

</Project>
```

What matters in there:

- **The references point at your install.** The AutoCAD DLLs sit in the install root, and the Civil 3D ones are tucked into the `ACA` and `C3D` subfolders. That trips up everyone the first time.
- **`<Private>False</Private>`** is Visual Studio's "Copy Local = No." Without it, the build copies Autodesk's DLLs into your output folder. Civil 3D already has them loaded, and a second copy sitting next to your DLL causes confusing load errors. It also keeps you from accidentally zipping up and shipping Autodesk's files, which aren't yours to hand out.
- **x64.** Civil 3D is 64-bit only.

Autodesk ships sample projects under `C3D\Sample\Civil 3D API` in the install folder. When I'm not sure how a reference or a property should look, I open those first, because they're guaranteed to match the version I have.

## A first command

Next to the project file, add `Commands.cs`:

```csharp
using Autodesk.AutoCAD.EditorInput;
using Autodesk.AutoCAD.Runtime;
using Autodesk.Civil.ApplicationServices;
using AcApp = Autodesk.AutoCAD.ApplicationServices.Application;

[assembly: CommandClass(typeof(HelloCivil.Commands))]

namespace HelloCivil
{
    public class Commands
    {
        [CommandMethod("HELLOCIVIL")]
        public void HelloCivil()
        {
            Editor ed = AcApp.DocumentManager.MdiActiveDocument.Editor;
            CivilDocument civ = CivilApplication.ActiveDocument;
            int count = civ.GetAlignmentIds().Count;
            ed.WriteMessage($"\nHello from Civil 3D. This drawing has {count} alignment(s).");
        }
    }
}
```

It prints a line and counts alignments. That's enough to prove both the AutoCAD and the Civil 3D halves of the API are wired up.

Build it from the VS Code terminal:

```
dotnet build
```

The DLL lands in `bin\Debug\net10.0-windows\`.

## Load it

1. Start **Civil 3D**, not plain AutoCAD. Plain AutoCAD doesn't load the Civil 3D assemblies, and the command will fail.
2. Run `NETLOAD` and pick `HelloCivil.dll`.
3. Run `HELLOCIVIL`.

If you get a security warning about an unsigned file, that's `SECURELOAD` doing its job. Add your build folder to **Trusted Locations** (Options → Files) for development, not your whole Downloads folder.

![Civil 3D command line: NETLOAD, then HELLOCIVIL, then "Hello from Civil 3D. This drawing has 12 alignment(s)."](/assets/posts/civil-3d-plugins-in-vs-code/hellocivil-command-line.png)

## Debug it

This is the step that makes VS Code feel like a real IDE. Create `.vscode\launch.json`:

```json
{
  "version": "0.2.0",
  "configurations": [
    {
      "name": "Attach to Civil 3D",
      "type": "coreclr",
      "request": "attach",
      "processId": "${command:pickProcess}"
    }
  ]
}
```

Then:

1. Start Civil 3D.
2. In VS Code, open **Run and Debug** (Ctrl+Shift+D), pick **Attach to Civil 3D** from the dropdown, and click the green ▶. Type `acad` in the process list and pick it. I skip F5 here on purpose: with C# Dev Kit installed, F5 tried to *launch* my project instead of attaching to anything.
3. Set a breakpoint in `HelloCivil()`.
4. `NETLOAD` the Debug build and run the command. Civil 3D pauses at your breakpoint, and you can step through and hover over variables.

If the breakpoint shows hollow, the DLL that's loaded isn't the one you just built, or the `.pdb` file isn't next to it. Which leads nicely into the next section.

Autodesk has a [write-up and sample repo](https://aps.autodesk.com/blog/debugging-autocad-and-civil-3d-plugins-cursor-modern-developer-workflow) for the same attach workflow in Cursor, which is a fork of VS Code, if you want a second take.

![VS Code paused on a breakpoint inside HELLOCIVIL, attached to Civil 3D: the highlighted line, the Locals panel with ed, civ and count, and the debug console showing HelloCivil.dll loaded with symbols](/assets/posts/civil-3d-plugins-in-vs-code/breakpoint-hit.png)

The line to look for in the debug console is `Loaded '...HelloCivil.dll'. Symbols loaded.` If it says the module was built without symbols, the `.pdb` isn't next to the DLL and your breakpoints won't hit.

## Load it automatically (optional)

`NETLOAD` every session gets old. An autoloader bundle tells Civil 3D to load the DLL at startup. Make a folder called `HelloCivil.bundle` in `C:\Program Files\Autodesk\ApplicationPlugins\`, put your DLL in a `Contents` subfolder, and add `PackageContents.xml`:

```xml
<?xml version="1.0" encoding="utf-8"?>
<ApplicationPackage SchemaVersion="1.0" ProductType="Application"
    Name="HelloCivil" AppVersion="1.0.0"
    ProductCode="{NEW-GUID-HERE}" UpgradeCode="{ANOTHER-NEW-GUID}">
  <CompanyDetails Name="Me" />
  <Components>
    <RuntimeRequirements OS="Win64" Platform="AutoCAD*" SeriesMin="R26.0" SeriesMax="R26.0" />
    <ComponentEntry AppName="HelloCivil" ModuleName="./Contents/HelloCivil.dll"
        LoadOnAutoCADStartup="True" />
  </Components>
</ApplicationPackage>
```

- **`R26.0`** is the 2027 release number.
- **`Platform="AutoCAD*"`** covers AutoCAD and every toolset built on it, Civil 3D included.
- **The GUIDs** are how the autoloader tells bundles apart. `[guid]::NewGuid()` in PowerShell makes one.
- **Program Files needs admin** to write to. That's deliberate: it's the one location Autodesk treats as trusted. Older guides (and my first attempt) put bundles in `%APPDATA%\Autodesk\ApplicationPlugins\`. On my 2027 install, Civil 3D never even looked there.

To check what the autoloader actually sees, run `APPAUTOLOADER` and choose **Reload**. It prints every bundle it scans with `Ok`, `Incompatible` or `failed`. If yours isn't in the list at all, Civil 3D isn't looking in that folder.

I keep the bundle for "this works, I use it daily" builds and stick with `NETLOAD` while I'm iterating, so I always know which copy is loaded.

## What bit me

TK: add your own here. A few from my notes:

- **Building from the wrong folder.** My first `dotnet build` came back with "Specify a project or solution file." Nothing was broken: PowerShell was still sitting in my home folder. `cd` into the folder with the `.csproj` and build from there.
- **The bundle that never loaded.** My autoload bundle sat in my AppData folder, and `HELLOCIVIL` came back "Unknown command." `APPAUTOLOADER` → Reload listed every bundle in Program Files and not a single one from AppData. Same bundle, copied to `C:\Program Files\Autodesk\ApplicationPlugins\`: loaded on the first restart.
- **The DLL is locked until Civil 3D closes.** .NET can't unload a loaded assembly, so a rebuild fails with a file-in-use error while Civil 3D is open. Close Civil 3D, build, reopen. Every time.
- **Testing the wrong build.** I chased a "fix that doesn't work" for longer than I'd like to admit, and the fix was fine. Civil 3D had loaded an older DLL. Now every plugin I write has a version command. The .NET SDK already stamps the git commit into the assembly's informational version when you build inside a git repo, so the command is short (add `using System.Reflection;` at the top of the file):

  ```csharp
  [CommandMethod("HELLOVERSION")]
  public void HelloVersion()
  {
      string v = typeof(Commands).Assembly
          .GetCustomAttribute<AssemblyInformationalVersionAttribute>()?
          .InformationalVersion;
      AcApp.DocumentManager.MdiActiveDocument.Editor.WriteMessage($"\nHelloCivil {v}");
  }
  ```

  If the hash on the command line doesn't match `git log`, you're testing old code.
- **Only the Civil 3D machine can build.** The reference DLLs only exist where Civil 3D is installed. I can edit the code on any machine, but builds happen on the Windows box with Civil 3D. The same goes for cloud tools and AI assistants: they can read your code, but they can't compile it without those DLLs.
- **Headless is different.** A command that works in Civil 3D may not load in `accoreconsole`, especially if it touches the editor or the Civil 3D UI. If you plan to batch it (see my [accoreconsole post](/blog/2026/12/02/accoreconsole/)), test the headless run early.

## Where to go from here

The pattern for almost every real command is the same four beats: get the document, get its database, open a transaction in a `using` block, then read or change objects by their ObjectId and commit. Monday's [layer table round trip](/blog/2026/12/21/layer-table-csv-round-trip/) is a full command built that way, on exactly this setup.
