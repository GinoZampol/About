# Using our generator as the base for World Creator 4

Research notes from December 2026, written down so they survive between sessions. Facts are taken from the
pages linked below (read in a headless browser on 2026-12-04). Anything not confirmed there is marked as unverified.

## The idea

Our generator does the **world-scale design and physics**: the seeded layout (central sea, one great granite
massif, one contained badlands country, islands, provinces, rim), a multigrid erosion simulation with a coherent
drainage network, glaciers, a river network, rock types and ecology masks. World Creator 4 adds the
**close-range detail** on top: fine erosion, sediment, terraces in the badlands, snow, sand, debris, and
scattering. Unreal Engine does the rendering.

```
generate.mjs (layout + erosion, ~21 m)  ->  export for World Creator (32-bit heights + mask bands)
  -> World Creator 4 (headless CLI or MCP): fine erosion / sediment / snow / sand, masked per region, ~2.5-5 m
  -> export tiles (EXR heights + masks)  ->  Unreal Engine Landscape (World Partition) + PCG vegetation
```

Every step is a program run with a seed. Nothing is sculpted by hand.

## What our data actually is (checked in the repository)

- `height.bin`: 4096 x 4096 heights over the generated square (`sizeM` 86 000 m), so **about 21 m per sample**.
  The 80 x 40 km play area is about 3 800 x 1 900 samples. Heights are stored in 12.5 cm steps.
- `maps.bin`: 13 channels at 1024 x 1024, so **about 84 m per pixel**: rock id, strata, precipitation, forest
  cover, dark forest, wetness, sand, ambient occlusion, badlands mask, flow, ice, warm (savanna), cold (winter).
- `rivermask.bin` / `lakes.bin`: 2048 x 2048 (about 42 m per pixel); `rivers.bin`: river polylines with water
  level, width and depth.
- `World.ground(x, z)` in `shared/world.mjs` adds fine relief and carves river channels below 21 m. That fine
  relief is synthetic. World Creator would replace it, so the export to World Creator should use the eroded
  heights, not `ground()`.
- `tools/export_unreal.mjs` already writes a 16-bit Landscape heightmap, eight weightmaps and river splines, but
  only for the folder `data/` and a square area (see `docs/HANDOFF_UNREAL.md`).

## What is worth keeping from our work, and what is not

Keep (World Creator does not do these):
- The seeded layout: where the sea, massif, badlands, islands and heartlands go, and the rules behind it.
- The large-scale erosion: valleys and ridges that drain consistently to the sea. Because the base already
  drains properly, World Creator's fine erosion should deepen our valleys rather than fight them. A base made
  from noise does not have this property.
- Rock types, the badlands mask, the river network and the ecology masks (tree cover, warm, cold). They drive
  World Creator's erosion strength per region, and later Unreal materials and vegetation.
- The web preview, for scouting seeds quickly.

Replaced once the game moves to Unreal:
- The three.js client's shaders, textures and vegetation (Unreal and its assets replace them).
- The synthetic fine relief in `ground()` (World Creator's erosion replaces it).

Honest limits of our side: 21 m samples and 84 m masks are coarse, and many of the generator's constants were
tuned by eye, not derived from physics.

## World Creator 4 facts that matter here

Source: World Creator 4 documentation, https://www.bitethebytes.com/docs/world-creator-4/

- **Platform:** Windows x64, or a Mac with Apple Silicon running **macOS 26 or later** (Getting Started,
  Introduction). Rendering on macOS uses Metal. Linux is not supported yet, so it cannot run in a Linux cloud
  container: it has to run on your Mac.
- **Early Access:** builds are numbered 4.0.<build>; "some areas are not complete yet".
- **Price:** Individual perpetual $149 one-time (up to $200K annual revenue), Company $899 per seat; buying
  includes World Creator 3 (https://www.bitethebytes.com/products/world-creator/pricing). A 20% Black Friday
  discount was shown on 2026-12-04.
- **Size and resolution** (Terrain Area, Dataset Processing):
  - Area: 1 m to 1 000 km per axis, rectangular allowed (so 80 x 40 km is fine).
  - **GPU mode:** interactive, up to 8K samples along the longest side (4K by default).
  - **Dataset mode:** up to **64K** along the longest side, processed in pages with RAM and disk budgets.
    Erosion, Wide Flows, Sediment, Fluvial Particles, rivers, water, sand, snow and debris simulations all
    work in Dataset mode.
  - For 80 km: 8K is about 10 m per sample, 16K about 5 m, 32K about 2.5 m, 64K about 1.2 m.
  - "A finer Precision gives later filters, erosion and simulations more samples to work with, but it cannot
    create detail that imported data does not contain." Detail has to come from World Creator's own nodes.
- **Importing our base** (GIS and Real World Data):
  - The GIS Terrain node imports GeoTIFF (including 32-bit float and BigTIFF), ASCII grid, XYZ, raw rasters with
    a header, and others.
  - Each band gets a role: Height, Color, **Mask** or Classification. Mask bands become named mask outputs that
    can drive other nodes. So our badlands, rock, cold and river masks can come in as masks.
  - Free placement works without a coordinate system; Height Scale, Height Offset and Height Zero set the
    vertical mapping.
  - `use_landscape_source` (a graph command) makes an imported source the base of the landscape and fits the
    Terrain Area to it.
  - The simpler Terrain Stamp 2D is limited to 4096 px per axis and 32 MiB per image.
- **Export** (Export): heights as 16-bit PNG/RAW/TIFF or **32-bit EXR/TIFF in metres**; any mask output of the
  graph; albedo, normal, roughness and AO maps; a GLB/OBJ mesh; tiling by count or by physical tile size; up to
  65 537 px per side. Row 0 is at the -Z edge. `export.json` records the height range.
- **Automation without the window** (Automation: CLI, MCP and Batch). This corrects an earlier note in this
  project that said the command line was undocumented: it is documented.
  - `WorldCreator --cli new | inspect | edit | validate | export | batch | pack ...` with JSON graph commands
    (add, connect, set_parameter, use_landscape_source, ...). On macOS the executable is
    `World Creator.app/Contents/MacOS/WorldCreator`.
  - MCP: `--mcp` (separate session with no window) or `--mcp --connect` (drives the open editor, with undo).
  - Batch manifests produce many variants, for example different seeds.
  - It needs a signed-in license on the same computer.

## Unreal Engine on an M1 Max: a catch

From Epic's macOS development requirements page
(https://dev.epicgames.com/documentation/unreal-engine/macos-development-requirements-for-unreal-engine):
- **Nanite and Virtual Shadow Maps: Apple Silicon M2+ (Beta support).** An M1 Max is not covered, so Nanite
  Landscape, Nanite tessellation and Nanite foliage will not run on it.
- Lumen with software ray tracing: M1+. Lumen hardware ray tracing and MegaLights: M2+ (Experimental).
- TSR runs on M1+, with a runtime cost.

The M1 Max is fine for World Creator and for running our generator. For Unreal it can build the world, but it
cannot show the Nanite version. Testing that needs a Windows PC with a recent GPU, or an M2-or-later Mac.

## Other findings

- **Close-range detail in Unreal** comes from: rock and cliff meshes placed on steep slopes (the usual AAA
  method: Ghost of Tsushima keeps cliffs and rock formations as separate models on a heightmap terrain);
  triplanar cliff materials; height-blended layers; Nanite tessellation (UE 5.4+, still has open bugs in
  5.7 and 5.8); PCG scattering (production ready since 5.7); Nanite Foliage (experimental in 5.7; the 5.9
  preview adds experimental Dynamic Wind).
- **Megascans are free again** on Fab since November 2026, under the Fab Standard License, which allows
  commercial use in any engine (https://cgchannel.com/2026/11/epic-has-made-megascans-free-again-for-good-this-time).
- **Real elevation data:** USGS 3DEP 1 m lidar DEMs are public domain
  (https://www.usgs.gov/3d-elevation-program/about-3dep-products-services). Useful as a reference for what real
  badlands or canyon country looks like at game scale.

## Risks to test first

1. **Coastline drift.** Erosion and sediment change heights near sea level, which can move the coast. Mask
   erosion off below a small height, or restore the sea mask after World Creator.
2. **Rivers.** World Creator's erosion may cut channels slightly off our river polylines. Either let World
   Creator's channels win and recompute water from its flow mask, or keep our rivers and mask erosion
   along them.
3. **Upsampling.** 21 m to 5 m must use 32-bit heights and smooth interpolation, or terraces appear.
4. **Early Access.** Some nodes may change or fail between builds; pin the build used for a world.
5. **Memory.** Dataset mode at 32K or 64K for 80 x 40 km needs RAM and disk budgets; 64 GB of unified memory
   should cover 16K comfortably. The larger sizes are untested.

## First test (one or two days, on the Mac)

1. Add an exporter that writes the eroded heights of the play area as a 32-bit float GeoTIFF, plus masks as
   extra bands (badlands, granite massif, sea, river, cold, forest), with a small JSON describing scale and
   offset.
2. In World Creator 4 (via `--cli`, or MCP with the editor open): import with GIS Terrain using free placement,
   `use_landscape_source`, set the Terrain Area to 80 x 40 km at 8K (GPU) or 16K (Dataset).
3. Add Erosion + Sediment masked strongly on the badlands, a Terrace filter on the badlands strata, snow on the
   massif, and light erosion on the plains. Protect the sea mask.
4. Export one hero tile (the badlands, 4 x 4 km) at about 1 m and the whole world at 5 m as EXR, then compare
   in grey shading with our own web preview from the same viewpoints.
