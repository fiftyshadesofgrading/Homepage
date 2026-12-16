---
published: false
date: 2026-12-18
title: "Grade the sound: I turned a LandXML surface into a synth"
description: "A playhead sweeps across a TIN surface and plays every index contour it crosses. Higher ground, higher notes; steep ground, busy hats. Load your own LandXML and listen to your grading plan."
kicker: "Just for fun"
tags: [landxml, surfaces, contours, webgl, web-audio, music, just-for-fun]
image: /assets/posts/grade-the-sound/share.jpg
---

Before I spent my days staring at contours, I spent my nights staring at waveforms. I've been DJing for a long time, and I've spent plenty of late nights in Ableton building loops, tweaking synth patches and programming drums.

Somewhere along the way I noticed that a grading plan and a step sequencer are the same picture. Contours are evenly spaced, like steps. Every fifth one is heavier, like the downbeat of a bar. A 2% parking lot is a long held note, a pond with 3:1 slopes is a drum fill, and a building pad is a rest. So I built a page that plays a surface like a synth. Here's what it looks like:

<video src="/assets/posts/grade-the-sound/contours-demo.mp4" poster="/assets/posts/grade-the-sound/poster.jpg" autoplay muted loop playsinline width="100%" aria-label="Screen recording: glowing contour lines ripple as a white playhead sweeps across them, a ridge is raised with the brush, then a LandXML grading plan loads in survey and mono styles, and a long ridge-and-valley surface plays in color"></video>

The recording is silent, so you'll have to trust me on the sound. Better yet, play it yourself at [benetelrae.com](https://benetelrae.com), or right here:

<div class="wide">
<iframe src="https://benetelrae.com/" width="100%" height="640" style="border:0" loading="lazy" allow="autoplay; fullscreen" title="Contours: a playable topographic map"></iframe>
</div>

Press **Play the terrain**, turn your speakers up, and drag on the map.

## How the map plays

A white playhead sweeps left to right across the screen every two bars. As it goes, it samples the ground along twelve lanes, top to bottom, and listens for contour crossings:

| On the map | In the music |
|---|---|
| Crossing an **index contour** (every 5th line) | A note, with a little ring where it happened |
| Higher ground | Higher pitch |
| Notes near the top of the screen | Brighter, with the filter opened up |
| Crossing **regular contours** | Hi-hats, louder the more lines you cross |
| Steep ground | Lots of crossings, so a busy hat pattern |
| Flat ground (pads, lots, pond bottoms) | The melody rests; only the drums and pad keep going |

Underneath that there's a kick and clap pattern, a pad playing a four-chord progression, and a delay on the plucks so the notes trail off. Turn on **Chords** and each contour note becomes a triad instead of a single note.

This is the step sequencer idea from Ableton and every drum machine out there, except the grid isn't something you program. It's the ground. Change the ground and you change the song.

## Grading is composing

The **Raise** and **Cut** brushes let you sculpt the surface while it plays. Build a mound in the playhead's path and you've added a run of rising notes. Cut a pond and you get a dip, then a climb back out. Drag a long ridge across the screen and the melody turns into an arpeggio. Clear it and the original ground comes back.

The audio feeds back into the terrain too. The page listens to its own output, splits it into bass, mids and highs, and pushes those back into the map. Kicks swell the ground in the middle, the mids send rings outward, and the highs add a fine shimmer. So the music changes the contours, and the contours change the music. Synth people will recognize that as a feedback loop, and like any feedback loop it gets weird if you let it.

## Turn it up

The terrain listens to more than its own synth. Two things make the reaction obvious:

- **Beat waves:** when the page hears a kick land, it fires a shock wave across the map. The contours ripple outward like a stone dropped in a pond, and the notes along the wave light up.
- **The map as an EQ:** each elevation band is tied to a slice of the frequency spectrum. Low ground glows with the bass, the middle with the mids, and the peaks with the highs. A bass drop lights up the valleys first.

The **React** slider runs from 0 to 200%. Zero gives you a calm plan sheet; 200% gives you a rave on a topo map. Its partner, **Motion**, controls how fast everything drifts: the patterns wiggle and flow, and the palette slides faster when the song gets loud.

There are live effects too, DJ mixer style. **Filter** is one knob: left sweeps a low-pass, right sweeps a high-pass, the middle is off (double-click to reset). **Echo** is synced to the tempo, and **Space** is a big reverb. The effects sit in front of the part that listens, so sweeping the filter changes the map too: roll off the highs and the peaks go dark.

## Show mode

Hit **Full screen** (or press **F**) and the controls fade away until you move the mouse. Every so often the song title and artist slide in at the bottom, read straight from the file's tags (or the file name if it has none). On the built-in synth it shows the seed, key and tempo instead. Put it on a projector, load a mix, and walk away.

## Every seed is a world

There's no single terrain. Hit **New seed** and you get a new world, and the seed controls far more than the shape of the ground:

- **Ground:** scale, how much it warps, ridges or rolling hills, rough or smooth, an island in the middle or a bowl.
- **Color:** where the palette starts, and how fast everything drifts.
- **Key and mode:** any of the twelve keys, in minor or major pentatonic, dorian, aeolian, phrygian, lydian or mixolydian.
- **Tempo:** somewhere from 92 to 136 BPM.
- **Groove:** four on the floor, broken, half-time, sparse or skippy, with or without swing.
- **Sound:** pluck and pad waveforms, the chord progression, and the delay time.

The panel shows what you rolled, something like *C phrygian · 132 BPM · skippy*. If you already know the seed you want, type it into the **Seed** box. Want it faster or slower? The **BPM** slider overrides the seed's tempo anywhere from 60 to 180, and **Back to the seed's tempo** puts it back.

### Seeds 1 through 7

The first seven seeds aren't terrain at all. They're geometry, and they're where the music gets easiest to see:

1. [Flower of Life](https://benetelrae.com/#seed-1): overlapping circles on a hex grid, the classic sacred geometry figure.
2. [Triangles](https://benetelrae.com/#seed-2): three interfering waves that tile into hexagons and triangles.
3. [Hexagram](https://benetelrae.com/#seed-3): two triangles, offset outward line by line.
4. [Golden spiral](https://benetelrae.com/#seed-4): five arms that grow by the golden ratio every quarter turn.
5. [Mandala](https://benetelrae.com/#seed-5): the generated terrain folded into eight mirrored slices.
6. [Yantra](https://benetelrae.com/#seed-6): nine interlocking triangles inside a pair of rings.
7. [Ripple tank](https://benetelrae.com/#seed-7): three point sources whose waves interfere, each one tuned to a different part of the spectrum.

The kick rotates and breathes the figure, and the playhead plays the geometry the same way it plays the ground, so each pattern has its own melody. There's a **Pattern** menu in the panel to jump between them.

### Save the good ones

Seeds live in the link. Every time you roll, the address bar updates to something like `benetelrae.com/#seed-1575`, and anyone who opens that link gets the same world: same ground, same key, same groove. Hit **Copy link** to grab it. The link also remembers your tempo and which demo surface you're on, so a combo like town EG on seed 9713 at 120 BPM is one link: `#seed-9713-town-bpm120`.

A few I keep coming back to:

- [Seed 704](https://benetelrae.com/#seed-704)
- [Seed 8106](https://benetelrae.com/#seed-8106)
- [Seed 9713 on the town EG](https://benetelrae.com/#seed-9713-town): E♭ major pentatonic, 98 BPM, skippy drums over real ground. Absolute fire.

Links only work with the demo surfaces. A surface you load yourself stays on your machine (more on that below), so you'd need to load it again.

## Contours in a shader

All the contours are drawn by one fragment shader, a small program the graphics card runs for every pixel on the screen. Each pixel works out its own elevation, multiplies by the number of contour intervals, and asks one question: how close am I to a whole number? Close means the pixel sits on a contour line. A derivative function (`fwidth`) keeps the lines about one pixel wide however steep the ground gets. Index lines use the same test on every fifth interval and get drawn heavier.

Since this is a grading plan, the contours keep a real plan ratio: one index line for every five intervals. A 1 ft interval gives index contours every 5 ft, and they land on real elevations.

There are four styles: **Spectrum** (the glowing one), **Acid**, **Survey** (brown index contours on paper, like an old plan set) and **Mono**, which is black with shades of grey for when you want to look like you're working.

![Survey style: a grading plan drawn as brown contours on paper, with a building pad, a parking lot and a pond with 3:1 slopes](/assets/posts/grade-the-sound/survey-style.jpg)

## Bring your own LandXML

This is the part I actually wanted. Click **LandXML** (or drag a file onto the page) and it reads any TIN surface out of the file and plays your real ground.

**Your surface never leaves your computer.** The page is a single static file. It reads your LandXML in the browser's memory and has no server, database or analytics to send it to. Nothing is uploaded, saved or logged, and your grading edits aren't kept either. Reload the page and it's all gone, so it's safe to drop in a live project surface.

A LandXML surface is less scary than it looks. Strip it down and it's two lists:

```xml
<Surface name="EG">
  <Definition surfType="TIN">
    <Pnts>
      <P id="1">1000.00 2000.00 103.25</P>
      <P id="2">1006.00 2000.00 103.40</P>
      ...
    </Pnts>
    <Faces>
      <F>1 2 17</F>
      <F i="1">2 18 17</F>
      ...
    </Faces>
  </Definition>
</Surface>
```

Points are `northing easting elevation`, in that order. That trips up everyone who's ever parsed one of these, since every other format on earth puts X first. Faces are triangles that point to point IDs. A face marked `i="1"` is invisible: it's part of the triangulation but outside the surface boundary, so the reader skips it, just like Civil 3D does.

To turn triangles into something a shader can use, the page rasterizes the TIN onto a grid, about 720 cells on the long side. Each cell takes its elevation from the triangle it sits in. That grid goes to the graphics card as a texture, and from there the contours draw exactly like the generated ones. Cells outside the surface are marked empty, so the edge of the map is the edge of your surface.

A few details that matter if you build one of these yourself:

- **Coordinates:** state plane northings run into the millions, and graphics cards work in 32-bit floats, which run out of precision well before that. The page reads the file in full double precision and only sends elevations to the card, so the big numbers never get there.
- **Units:** the reader takes them from `linearUnit` in the file, so the contour slider turns into a real **interval**: 1 ft, 2 ft, 0.5 m and so on.
- **Multiple surfaces:** if a file holds more than one, a picker shows up. EG and FG in the same file is the classic.

![A long ridge-and-valley existing ground surface playing in Spectrum style, the playhead crossing it with rings at each note](/assets/posts/grade-the-sound/real-surface.jpg)

The **Demos** menu has a few surfaces to try:

- **Grading plan:** a made-up site I generated, with a building pad, a 2% parking lot, a swale and a detention pond with 3:1 side slopes. The pond sounds great.
- **Parcel 3A, ridge and valley, town EG and First Street:** Civil 3D's own tutorial data, the same surfaces every Civil 3D user has had access to since about forever. I trimmed each file to points and faces and moved it to a local origin, which took them from 6.7 MB down to 2.9 MB.

To use your own surface, export it from Civil 3D through the Output tab's LandXML export, or right-click **Surfaces** in Prospector and choose **Export LandXML**. Check that the surface goes out with its faces, not just points. Drop the file on the page and listen to your site.

## What else is in there

- **Track:** load an MP3 or WAV and the terrain reacts to your song instead. The playhead takes a break.
- **Groove On:** a track by [KORE](https://soundcloud.com/kpm815) is right on the start screen if you want a real song to try it with. The geometry seeds with his track are a good time.
- **Seed box, BPM and Copy link:** type a seed to jump straight to it, change the tempo, and copy a link to share it.
- **Minimize:** the **–** in the corner of the controls panel tucks it away when you just want to watch.
- **Keys:** Space plays and pauses, **F** toggles full screen, **R** and **X** switch between raise and cut, **C** clears your grading, **S** rolls a new seed, **H** toggles chords, **[** and **]** sweep the filter, **\\** resets it and **M** mutes.
- **Stack:** one HTML file. WebGL2 for the graphics and the Web Audio API for the sound, with no libraries and no build step, hosted for free on GitHub Pages.

## What's next

Next I want a MIDI mode, where clips from Ableton play the instruments and the map decides which ones. I'd also like a mic input so a live DJ set can push the terrain around without loading a file, and a way to export a loop.

Until then, go play your grading plan. If you have a surface that sounds especially good or especially cursed, send it my way. Somebody out there has a site that plays perfect techno, and I want to hear it.
