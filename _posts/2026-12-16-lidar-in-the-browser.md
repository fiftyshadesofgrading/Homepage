---
published: false
date: 2026-12-16
title: "LiDAR in the browser: Potree vs Forma"
description: "Two ways to share a point cloud with someone who doesn't have ReCap: a free, static Potree site, or publishing the RCP to Forma Data Management and opening it in the browser."
kicker: "Reality capture"
tags: [point-clouds, lidar, potree, forma, recap, web]
---

The [point cloud post](/blog/2026/12/14/geolocated-point-clouds/) ended with the LiDAR sitting nicely in Civil 3D. That's great for me. It's no help to the client, the reviewer or the project manager who doesn't have ReCap, InfraWorks, or Civil 3D and just wants to look at the dang thing. There are two good ways to put a point cloud in a browser: Autodesk's own viewer in Forma, or an open-source viewer called Potree that I host myself.

## Option 1: Forma Data Management (the Autodesk way)

If the project already lives in Autodesk's cloud, this is the path of least resistance. ReCap Pro can **publish** a project to Forma Data Management (formerly Autodesk Docs and BIM 360) or Autodesk Drive, and anyone with view access can open it in the browser in the ReCap Viewer.

1. Make sure **Desktop Connector** is running.
2. In ReCap Pro, open the project and choose **Publish** from the Home menu.
3. Point it at a folder in the Forma project (through the connected drive) and publish.
4. In Forma, click the RCP. The viewer opens right in the browser, and you can orbit, zoom and switch between point cloud views and RealViews.

Things to know:

- **Only RCP projects can be viewed.** A single RCS on its own can't be uploaded and viewed, so publish the project, not a loose scan.
- **Big clouds have a density slider now.** ReCap Pro 2027 added point density controls to the viewer, so you can trade detail for smoother navigation on something like a full 3DEP tile set.
- **Access is the project's access.** Whoever can see the folder can see the cloud, with the same permissions as everything else in the project. That's exactly what you want for a project team, and exactly what you don't want for a public link.

TK: screenshot of the 3DEP tile set in the viewer, and whether anything else (a model, a map) can be shown alongside it.

## Option 2: Potree (the open way)

[Potree](https://github.com/potree/potree) is a free, open-source WebGL point cloud viewer. It's what a lot of public LiDAR portals and survey firms use, and the whole thing is static files: no database, no app server, nothing running on the back end. Same idea as the [Waffle House map](/blog/2026/11/17/waffle-house-weather/).

### Convert

Potree can't draw a LAS or LAZ file as is. **PotreeConverter** reorganizes the points into an octree, a level-of-detail structure where the browser loads a coarse version first and only fetches finer detail for the part you're zoomed into. That's how a browser can show a cloud far bigger than it could ever load in one go.

For the demo below I used the pump room scan from the [libE57 sample data](http://www.libe57.org/data.html): five registered scans in one E57. PotreeConverter only reads LAS and LAZ, so the cloud went through CloudCompare first:

1. Open the E57, select all five scans and **Edit → Merge**.
2. Clean up the stray points (**Tools → Clean → SOR filter**).
3. Select only the merged cloud and **File → Save** as LAS. With a group selected, CloudCompare only offers its own BIN format.

Then convert it. Brotli compression is worth turning on:

```bash
PotreeConverter pump.las -o potree/pump --encoding BROTLI
```

1.1 million points converted in about two seconds, and the output is 4.8 MB.

Version 2 of the converter writes just three files (the metadata, the hierarchy and one big octree file) instead of the thousands of tiny files older versions made. Much friendlier to copy and upload.

**Building it on Linux.** There's no package for it, so it gets built from source, and a current Ubuntu needed three fixes:

- **Build the release tag, not `master`.** The main branch currently calls `__debugbreak()`, which only exists in Microsoft's compiler. `git checkout 2.1.1` builds cleanly.
- **CMake 4 refuses the bundled Brotli** because it asks for an ancient CMake minimum. Add `-DCMAKE_POLICY_VERSION_MINIMUM=3.5`.
- **GCC 15 is stricter about includes.** `-DCMAKE_CXX_FLAGS="-include cstdint"` covers it.

```bash
git clone https://github.com/potree/PotreeConverter.git && cd PotreeConverter
git checkout 2.1.1
mkdir build && cd build
cmake .. -DCMAKE_BUILD_TYPE=Release -DCMAKE_POLICY_VERSION_MINIMUM=3.5 -DCMAKE_CXX_FLAGS="-include cstdint"
make -j$(nproc)
```

### Where that octree came from

The trick isn't new, and it didn't start in a browser. It came out of a graphics lab at TU Wien, where people were trying to look around laser scans of a Roman catacomb: about 2 billion points and 12 km of tunnels.

- **[Out-of-Core Selection and Editing of Huge Point Clouds](https://www.cg.tuwien.ac.at/research/publications/2011/scheiblauer-2011-cag/)** (Scheiblauer and Wimmer, 2011) introduced the **modifiable nested octree**. Every node holds a thinned-out sample of the cloud, each level down adds detail, and every original point lives in exactly one node: no duplicates, no made-up points. "Modifiable" means you could select, delete and add points without rebuilding the whole thing.
- **[Interactions with Gigantic Point Clouds](https://www.cg.tuwien.ac.at/research/publications/2014/scheiblauer-thesis/)** (Scheiblauer's 2014 PhD thesis) is the deep version, built into a desktop viewer called Scanopy.
- **[Potree: Rendering Large Point Clouds in Web Browsers](https://www.cg.tuwien.ac.at/research/publications/2016/SCHUETZ-2016-POT/)** (Schuetz's 2016 master's thesis) took that structure into the browser. He dropped the editing, since a viewer doesn't need it, and made two big changes. Points are thinned with Poisson-disk sampling (an even minimum spacing that halves each level) instead of a grid. And the hierarchy itself is split into its own little octree, so the browser doesn't have to download a map of millions of nodes before it can draw anything.

So when you run PotreeConverter on your site, you're building a fifteen-year-old research data structure, tuned for slow networks. I like that.

Before converting:

- **Crop first.** Convert the site, not the whole tile set. The limit box from the ReCap processing, or a clip in your LiDAR tool of choice, pays off again here.
- **Decide on classes.** A ground-only cloud is small and clean. Keeping buildings and vegetation looks better and lets viewers toggle classes.
- **Keep the coordinates.** The converter stores an offset, so real-world state plane or UTM coordinates survive the trip. The coordinate readout in the viewer will be in the cloud's units.

### The page

The converter only makes the data. The viewer comes from the [Potree 1.8.2 release](https://github.com/potree/potree/releases) zip: copy its `build/` and `libs/` folders next to your point cloud. They aren't committed to the git repo, so cloning it doesn't get you them. Then write one small page and point it at your `metadata.json`:

```js
const viewer = new Potree.Viewer(document.getElementById("potree_render_area"));
viewer.setEDLEnabled(true);
viewer.setShowBoundingBox(false);
viewer.useHQ = true;
viewer.loadGUI(() => viewer.setLanguage("en"));

Potree.loadPointCloud("pointclouds/pump/metadata.json", "pump", e => {
  const pc = e.pointcloud;
  pc.material.pointSizeType = Potree.PointSizeType.ADAPTIVE;
  pc.material.activeAttributeName = "elevation";
  viewer.scene.addPointCloud(pc);

  viewer.scene.view.position.set(0.195, -7.668, 1.48);
  viewer.scene.view.lookAt({x: -0.376, y: -2.623, z: -0.952});
});
```

To pick a starting camera, orbit to a view you like, then run `viewer.scene.view.position` and `viewer.scene.view.getPivot()` in the browser console and paste the numbers in.

To test it locally, don't use Python's built-in `python -m http.server`. Potree streams the octree with HTTP range requests (asking for just bytes 0–8513 of a file, say), and that server ignores them. `RangeHTTPServer` handles them:

```bash
uv run --with rangehttpserver python -m RangeHTTPServer 8000
```

What a reader gets for free:

- **Measurements:** distances, areas, angles and point coordinates.
- **Elevation profiles:** draw a line and get a section through the cloud. This is the one civil people love.
- **Coloring:** by elevation (with a gradient), intensity, return, or classification, with classes you can switch on and off.
- **Clipping volumes and annotations:** cut out a box, label a spot.

### Hosting

I expected this to be the hard decision, and for a small cloud it wasn't. Potree output is just static files, so whether it fits on GitHub Pages comes down to size. Pages caps any single file at 100 MB and expects a whole site to stay around 1 GB. The whole demo is:

- **Point cloud:** 4.8 MB
- **Potree viewer (`build/`):** 23 MB, with the source maps deleted
- **Libraries (`libs/`):** 11 MB, after removing every folder the page never loads

That's under 40 MB and about 390 files, so it lives in the blog repo next to the posts. No bucket, no DNS changes, no CORS rules. Push it with git rather than the GitHub web uploader, which stops at 100 files at a time.

**The catch: it broke on Pages.** The viewer worked perfectly on my machine, then came up empty on the live site with `RangeError: invalid array length` repeating in the console. The Network tab showed every `hierarchy.bin` request coming back **400 Bad Request**. Potree 1.8 sends `content-type: multipart/byteranges` on its range requests. That header has no business on a GET, the local server ignored it, and GitHub's CDN rejects the request outright. Deleting the header fixes it:

```bash
sed -i -E "s/['\"]content-type['\"]: *['\"]multipart\/byteranges['\"], *//g" build/potree/potree.js
```

It's in two places in `potree.js`, the hierarchy loader and the node loader, and the command removes both.

**When it doesn't fit:** a cropped 3DEP site or a full building scan can easily run to hundreds of megabytes. Then the data belongs in object storage, with the page staying on the blog. I'd use Cloudflare R2, because it doesn't charge for egress, and every visitor streaming tiles is egress; on S3 or Azure that's a per-GB bill. Either way you'll need a CORS rule so the page can read from the bucket. My NAS is off the table: it stays private, and a demo isn't a reason to change that.

## Which one when

| | Forma Data Management | Potree |
|---|---|---|
| **Audience** | the project team | anyone with the link |
| **Setup** | publish from ReCap | convert, build a page, host the files |
| **Cost** | part of an Autodesk subscription | free software; you pay for hosting |
| **Access control** | project permissions | public, unless you put it behind something |
| **Tools** | orbit, navigate, RealViews | measure, profiles, classification, clipping |
| **Best for** | client and team review on a real project | public data, portfolios, blog posts like this one |

For project work, I'd use Forma. It's where the project already is, and the permissions come for free. For public data like 3DEP, and anything I want to share with the world, Potree wins.

## Try it

Here's the pump skid, starting in elevation coloring. Measure a pipe, cut a profile through the skid, or switch to RGB in the sidebar.

<iframe src="/demo/pump-skid/" width="100%" height="600" style="border:0" loading="lazy" allowfullscreen title="Pump skid point cloud in Potree"></iframe>

[Open the viewer full screen](/demo/pump-skid/). The scan is from the [libE57 sample data](http://www.libe57.org/data.html), used under its Test Data License; the full credit is on the viewer page.
