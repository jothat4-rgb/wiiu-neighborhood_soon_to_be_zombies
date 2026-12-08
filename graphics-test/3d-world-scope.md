# 3D World and Graphics Test — Scope

## Purpose

This test is for the complete playable 3D environment, not just individual meshes. The goal is to build a small, believable suburban test area and inspect how all of its parts work together before expanding the neighborhood or transferring a build to the Wii U.

Target appearance: realistic early-to-mid PlayStation 3-era quality, aiming above GTA: San Andreas while staying within practical Wii U limits. Prefer smart optimization over obvious visual sacrifices.

## First test area

Build a compact test street section with:

- Three distinct suburban houses. They may share hidden construction methods or reusable components, but their visible shapes, rooflines, windows, entrances, colors, and details must make them look like different homes—not repeated copies.
- A road with believable width, pavement markings, curbs, sidewalks, and driveways.
- Lawns, soil, planting areas, trees, bushes, and other natural details.
- Fences, mailboxes, streetlights, utility details, and small neighborhood props.
- Exterior doors and windows with believable depth, frames, glass, and placement.
- At least one house with an inspectable furnished interior and a sensible connection between exterior and interior.

## Whole-world quality checks

The test must examine more than polygon meshes:

1. **World layout and scale** — street width, house spacing, door heights, room sizes, object proportions, and whether the area feels believable from a person's viewpoint.
2. **Terrain and ground** — ground shape, slopes, curbs, sidewalks, driveways, lawn transitions, and objects floating or sinking into the ground.
3. **Materials and surfaces** — believable variation for asphalt, concrete, wood, brick, siding, roofing, glass, soil, grass, and painted surfaces; check for stretched textures, visible seams, and excessive repetition.
4. **Lighting and atmosphere** — daylight, shadows, ambient light, sky, fog/haze, and interior lighting; avoid a flat cartoon appearance.
5. **Vegetation and outdoor details** — natural placement and variation; avoid obvious repeated tree and bush patterns.
6. **Interiors** — room layout, furniture scale, doors, windows, lighting, and whether the interior connects correctly to the outside.
7. **Collision and navigation preparation** — identify missing or misplaced collision shapes, blocked doorways, impossible steps, and objects a player should not pass through. Actual player movement tests can be added when the game runtime is connected.
8. **Visibility and performance preparation** — identify objects that can be hidden when not visible, distant detail that can use simpler versions, oversized textures, excessive materials, and expensive lighting or shadows.
9. **Presentation** — produce overhead, street-level, angled, house close-up, and interior previews so the environment can be judged without launching it on the Wii U.

## Performance and optimization

The build should record measurable information where available:

- Total objects and mesh instances.
- Polygon/triangle counts.
- Texture dimensions and estimated texture memory.
- Material and texture counts.
- Estimated draw-call/material grouping pressure.
- Lighting and shadow features used.
- Geometry and texture sizes by house and by area.

Use configurable conservative Wii U-oriented warning budgets. Do not label estimates as exact Wii U performance predictions. A desktop render or Android preview proves appearance and asset loading only; it does not prove actual Wii U frame rate.

Use sensible optimization techniques where they do not visibly harm quality:

- Reuse materials and hidden construction components without making houses look alike.
- Combine static environment pieces where appropriate.
- Use simpler distant versions of objects where appropriate.
- Avoid unnecessarily large textures.
- Hide objects outside the camera view where the runtime supports it.
- Keep collision geometry simpler than visible geometry.
- Use lighting and shadows selectively.

## Test outputs

Each test build should produce:

- A set of labeled preview images.
- A plain-language report with PASS, WARNING, or FAIL results.
- Counts and measurements for major graphics costs.
- A list of missing, invalid, unusually large, or suspicious assets.
- A list of issues to fix before the next build.

## Development order

1. Inspect the existing neighborhood assets and current preview workflow without deleting or replacing them.
2. Establish the small three-house test area and its complete world-quality requirements.
3. Produce visual previews and basic asset statistics.
4. Improve the environment based on those previews.
5. Add more detailed Wii U-oriented checks as the actual game engine and build process become available.
6. Only later connect the environment to the real Wii U game executable and WUHB packaging pipeline.

## Important limits

This test system is an early-warning and quality-control tool. It cannot perfectly reproduce Wii U hardware, Aroma behavior, or real console frame rate. Final validation on the actual Wii U is still required.