# 3D World and Graphics Test — Scope

## Purpose

Build and test a small, believable, fully walkable 3D neighborhood environment before expanding the town or transferring a game build to the Wii U.

This is a test of the complete world: its layout, architecture, interiors, materials, lighting, atmosphere, scale, navigation, and interactive objects—not just a collection of separate meshes.

Target appearance: realistic early-to-mid PlayStation 3-era quality, aiming above GTA: San Andreas while staying within practical Wii U limits. Prefer smart optimization over obvious visual sacrifices. Reusable construction methods are fine, but the finished houses must not look like repeated copies.

## First test area

Create a compact street section containing:

- Three visibly different suburban houses, each with its own silhouette, roofline, exterior finish, window arrangement, entrance, colors, and architectural details.
- A believable road, pavement markings, curbs, sidewalks, driveways, lawns, planting beds, and transitions between surfaces.
- Trees, bushes, grass, fences, mailboxes, streetlights, utility details, bins, and small neighborhood props.
- Realistic exterior doors and windows with frames, thickness, glass, handles, and appropriate placement.
- At least one complete, furnished, fully enterable house. The other houses should be designed so their interiors can be added without rebuilding their exteriors.
- A continuous playable space from the street through the front entrance and into the house.

## House scale and architectural construction

The player should feel as though they are inside a real full-size home, not a small room built for a toy.

- Use believable human-scale measurements for doors, ceilings, hallways, stairs, furniture, counters, beds, and other fixtures.
- Rooms should have enough floor area and ceiling height to feel comfortable and distinct. Avoid cramped layouts unless a space is intentionally a closet, bathroom, or narrow utility area.
- Build complete room layouts with sensible connections: entryway, living room, kitchen, dining area, bedrooms, bathrooms, closets, hallways, and stairs where appropriate.
- Include wall thickness, door frames, baseboards, trim, skirting, thresholds, window sills, ceiling edges, and believable floor-to-wall connections.
- Exterior walls and interior walls must join correctly. Windows must look correct from both outside and inside, with believable depth and placement.
- Include ceilings and roof/interior construction so rooms do not feel like open display boxes. Where ceilings are hidden for inspection previews, that must be a preview option, not the actual world design.
- Furnish rooms with correctly scaled furniture and enough space to walk around it. Include smaller lived-in details such as lamps, curtains, shelves, kitchen items, rugs, pictures, and clutter, without filling every surface.
- Give each house its own floor plan and furnishing style. Do not simply duplicate one interior and change its colors.

## Interactive doors — required feature

Doors must be real interactive objects in the playable world, not painted-on details or automatic scene transitions.

- The player can approach a door and interact with it using the game's normal interaction control.
- A door opens and closes in real time by rotating around a correctly placed hinge/pivot.
- The movement should be smooth and physically understandable, with a sensible opening angle and direction.
- The player should be able to walk through the doorway while the door is open.
- Door collision must update correctly: a closed door blocks the player; an open door should not leave an invisible wall blocking the doorway.
- Door frames, handles, hinges, thresholds, and the door leaf must line up correctly.
- Doors must not detach, slide sideways, rotate around their center, clip through frames, or pass through nearby walls and furniture.
- The door should stay in its opened position until closed or otherwise moved by an intended game interaction. It should not instantly snap back.
- Interaction should work from sensible distances and positions. The player should not need to stand at an exact pixel or interact through a wall.
- Door state should be consistent when the player walks away and returns. If the game later supports saving, the design should allow door states to be saved.
- Add appropriate opening and closing sounds when the game audio system is available. Sound is supplementary; the door must still work correctly without it.
- Support different door types later, such as interior doors, exterior doors, closets, and possibly sliding doors. The first test should prioritize reliable hinged doors.

## Seamless entry — no cutscene or separate interior load

Walking into a house must feel like continuing through the same world.

- The player walks from the sidewalk or driveway, opens the front door, crosses the threshold, and enters the interior without a cutscene, teleport, fade-to-black, or separate loading screen.
- Exterior and interior geometry must connect at the doorway with no gap, sudden scale change, or mismatched floor height.
- The interior must exist as part of the same continuous playable environment from the player's perspective.
- If memory limits eventually require background asset streaming, it must happen invisibly where possible and must not interrupt movement with a scene transition.
- The player must be able to look back through the open door and see the exterior correctly, and look out through windows from inside.
- Lighting should transition naturally between outdoor daylight and interior spaces. Avoid a sudden artificial brightness change at the doorway.
- Test entering and exiting repeatedly, including with the door left open.

## Whole-world quality checks

The test must examine more than polygon meshes:

1. **World layout and scale** — street width, house spacing, room sizes, door heights, ceiling heights, furniture proportions, and whether the area feels believable from a person's viewpoint.
2. **Terrain and ground** — ground shape, slopes, curbs, sidewalks, driveways, lawn transitions, steps, and objects floating or sinking into the ground.
3. **Architecture** — wall thickness, roof construction, foundations, trim, window and door placement, room connections, and interior/exterior alignment.
4. **Materials and surfaces** — believable variation for asphalt, concrete, wood, brick, siding, roofing, glass, soil, grass, painted surfaces, and fabrics; check for stretched textures, visible seams, and excessive repetition.
5. **Lighting and atmosphere** — daylight, shadows, ambient light, sky, fog/haze, and interior lighting; avoid a flat cartoon appearance.
6. **Vegetation and outdoor details** — natural placement and variation; avoid obvious repeated tree and bush patterns.
7. **Interiors** — complete room layouts, furniture scale, ceiling height, doorways, windows, lighting, and whether rooms feel like usable spaces rather than shallow scenery.
8. **Interactions** — door opening/closing, hinge pivots, collision changes, doorway clearance, and interaction distance/position.
9. **Collision and navigation** — identify missing or misplaced collision shapes, blocked doorways, impossible steps, snagging corners, and objects a player should not pass through.
10. **Seamless traversal** — verify that entering and exiting houses does not trigger a cutscene, teleport, fade, or separate scene transition.
11. **Visibility and performance preparation** — identify objects that can be hidden when not visible, distant detail that can use simpler versions, oversized textures, excessive materials, and expensive lighting or shadows.
12. **Presentation** — produce overhead, street-level, angled, house close-up, room, doorway, and interior-to-exterior previews so the environment can be judged without launching it on the Wii U.

## Performance and optimization

Record measurable information where available:

- Total objects and mesh instances.
- Polygon/triangle counts.
- Texture dimensions and estimated texture memory.
- Material and texture counts.
- Estimated draw-call/material grouping pressure.
- Lighting and shadow features used.
- Geometry and texture sizes by house, room, and outdoor area.
- Collision object counts and complexity.
- Any loading or streaming events used by the runtime.

Use configurable conservative Wii U-oriented warning budgets. Do not label estimates as exact Wii U performance predictions. A desktop render or Android preview proves appearance and asset loading only; it does not prove actual Wii U frame rate.

Use sensible optimization techniques where they do not visibly harm quality:

- Reuse materials and hidden construction components without making houses look alike.
- Combine static environment pieces where appropriate, but keep doors and other moving objects independently interactive.
- Use simpler distant versions of objects where appropriate.
- Avoid unnecessarily large textures.
- Hide objects outside the camera view where the runtime supports it.
- Keep collision geometry simpler than visible geometry.
- Use lighting and shadows selectively.
- Avoid loading every interior's highest-detail assets at once if the eventual runtime cannot fit them in memory. Any background streaming must preserve seamless entry and exit.

## Test viewpoints and actions

Capture and inspect:

- Overhead view of the complete test street.
- Street-level view in both directions.
- View approaching each house.
- Close views of each distinct exterior.
- View from the front door looking into the house.
- Interior views from normal player eye height.
- Views across larger rooms to judge their real sense of space.
- View looking from inside through windows and open doors to the outside.
- Door fully closed, partly open, and fully open.
- Walk-through tests entering and leaving the furnished house.
- Views with normal gameplay lighting, not only special editor lighting.

## Test outputs

Each test build should produce:

- A set of labeled preview images.
- A plain-language report with PASS, WARNING, or FAIL results.
- Counts and measurements for major graphics costs.
- A list of missing, invalid, unusually large, or suspicious assets.
- A list of door, collision, scale, and world-layout issues.
- A list of issues to fix before the next build.

## Development order

1. Inspect the existing neighborhood assets and current preview workflow without deleting or replacing them.
2. Establish the small three-house test area and full-world quality requirements.
3. Build one complete, full-size furnished house with a real interactive front door and a seamless street-to-interior connection.
4. Test room proportions, furniture clearance, door movement, collision, and indoor/outdoor sightlines.
5. Build two additional distinct houses and the surrounding street environment.
6. Produce visual previews and basic asset statistics.
7. Improve the environment based on those previews.
8. Add more detailed Wii U-oriented checks as the actual game engine and build process become available.
9. Only later connect the environment to the real Wii U game executable and WUHB packaging pipeline.

## Important limits

This scope defines the intended design and tests; it does not mean the interactive game or doors have already been implemented. The actual door behavior and seamless traversal must be implemented in the game runtime, then tested there. Static renders can show appearance but cannot prove interaction works.

This test system is an early-warning and quality-control tool. It cannot perfectly reproduce Wii U hardware, Aroma behavior, or real console frame rate. Final validation on the actual Wii U is still required.
