# 3D World and Graphics Test — Scope

## Purpose

Build and test a small, believable, fully walkable 3D neighborhood environment before expanding the town or transferring a game build to the Wii U.

The priority at this stage is the **world itself**: map layout, believable scale from the player's viewpoint, architecture, interiors, physics, collision, doors, objects/items, materials, lighting, and navigation. The player character's visible body is deliberately out of scope for now. The initial test uses an invisible first-person player/camera. We can design and add the visible body later without holding up the world.

This is not just a collection of separate meshes. The environment must feel like a real place that the player can move around in and interact with.

Target appearance: realistic early-to-mid PlayStation 3-era quality, aiming above GTA: San Andreas while staying within practical Wii U limits. Prefer smart optimization over obvious visual sacrifices. Reusable construction methods are fine, but the finished houses must not look like repeated copies.

## Player viewpoint and world scale — highest priority

All world dimensions must be judged from the actual first-person camera position and movement scale, not only from overhead views or editor screenshots.

- Use a consistent human-sized player reference for camera height, movement speed, collision width, and step height.
- The player body remains invisible in this first stage. Do not spend time modeling arms, legs, torso, shadows, or body animations yet.
- Set house dimensions, door heights, ceiling heights, hallway widths, stairs, furniture, counters, and props relative to the first-person viewpoint.
- Make rooms feel full-sized when viewed from the normal standing camera position. A room that looks large from above but feels cramped at eye level must be corrected.
- Test sightlines across rooms, through doorways, from the entrance into the house, and from inside toward windows and the street.
- Avoid camera clipping through walls, floors, ceilings, furniture, and door panels.
- Keep a stable first-person camera height while walking, using stairs, and passing through doorways. Camera movement should not make the world appear to change scale.
- Provide a simple scale reference in the test scene (for example, a human-height measuring marker) for visual inspection; it is a measurement aid, not a visible player character.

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

## Map, physics, collision, and objects

The world must behave like a physical environment, not just look convincing.

- Build a continuous map with connected ground surfaces, roads, sidewalks, driveways, lawns, house foundations, steps, and interior floors.
- Use consistent collision so the player cannot walk through solid walls, closed windows, fences, large furniture, or other solid objects.
- The player should walk naturally from pavement to curb, driveway, lawn, steps, and interior floors. Avoid invisible bumps, gaps, snagging edges, and unexpected drops.
- Stairs and steps must be usable with the planned first-person movement and collision. Avoid decorative stairs that cannot actually be climbed.
- Objects should rest on surfaces correctly: no floating mailboxes, sinking furniture, props intersecting floors, or tree trunks hovering above the ground.
- Use appropriate physics categories: fixed/static world geometry; movable objects with mass and collision; and interactive objects that respond to a player action.
- Movable objects should not behave weightlessly, jitter uncontrollably, pass through floors, or launch away from small collisions. Keep physics stable and affordable for Wii U.
- Use simple collision shapes where possible instead of expensive detailed mesh collision. The visible model can remain detailed.
- Small decorative clutter can be non-physical when realistic physics would add cost without improving gameplay. Important objects should have intentional collision and interaction behavior.
- Establish a consistent interaction approach for usable objects, such as doors, drawers, switches, lights, and pickup items. The first test should prove the system with a few representative objects rather than making every decoration interactive.
- Items intended to be picked up later should have sensible placement, scale, collision, and interaction points. Actual inventory systems can be added after the basic world interaction is working.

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

1. **Player-view scale** — house size, room proportions, ceiling height, doorway clearance, furniture scale, camera height, and whether spaces feel full-sized at eye level.
2. **World layout** — street width, house spacing, paths, access to entrances, and natural connections between outdoor and indoor areas.
3. **Terrain and ground** — ground shape, slopes, curbs, sidewalks, driveways, lawn transitions, steps, and objects floating or sinking into the ground.
4. **Architecture** — wall thickness, roof construction, foundations, trim, window and door placement, room connections, and interior/exterior alignment.
5. **Materials and surfaces** — believable variation for asphalt, concrete, wood, brick, siding, roofing, glass, soil, grass, painted surfaces, and fabrics; check for stretched textures, visible seams, and excessive repetition.
6. **Lighting and atmosphere** — daylight, shadows, ambient light, sky, fog/haze, and interior lighting; avoid a flat cartoon appearance.
7. **Vegetation and outdoor details** — natural placement and variation; avoid obvious repeated tree and bush patterns.
8. **Interiors** — complete room layouts, furniture scale, ceiling height, doorways, windows, lighting, and whether rooms feel like usable spaces rather than shallow scenery.
9. **Physics and collision** — walking surfaces, steps, walls, furniture, movable props, collision gaps, snagging, and object stability.
10. **Interactions and items** — door opening/closing, switches or drawers where included, pickup-ready objects, interaction range, and collision changes.
11. **Seamless traversal** — verify that entering and exiting houses does not trigger a cutscene, teleport, fade, or separate scene transition.
12. **Visibility and performance preparation** — identify objects that can be hidden when not visible, distant detail that can use simpler versions, oversized textures, excessive materials, and expensive lighting or shadows.
13. **Presentation** — produce overhead, street-level, eye-height, house close-up, room, doorway, and interior-to-exterior previews so the environment can be judged without launching it on the Wii U.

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
- Movable and interactive object counts.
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
- Keep physics calculations limited to objects that need them; use fixed collision for static scenery.

## Test viewpoints and actions

Capture and inspect:

- Overhead view of the complete test street.
- Street-level view in both directions.
- First-person eye-height views approaching each house.
- Close views of each distinct exterior.
- View from the front door looking into the house.
- Interior views from the normal standing camera height, with no visible player body.
- Views across larger rooms to judge their real sense of space.
- View looking from inside through windows and open doors to the outside.
- Door fully closed, partly open, and fully open.
- Walk-through tests entering and leaving the furnished house.
- Tests walking over curbs, steps, stairs, grass, and thresholds.
- Tests colliding with walls, furniture, fences, and movable props.
- Views with normal gameplay lighting, not only special editor lighting.

## Test outputs

Each test build should produce:

- A set of labeled preview images, especially first-person eye-height views.
- A plain-language report with PASS, WARNING, or FAIL results.
- Counts and measurements for major graphics and physics costs.
- A list of missing, invalid, unusually large, or suspicious assets.
- A list of scale, collision, physics, door, and world-layout issues.
- A list of issues to fix before the next build.

## Development order

1. Inspect the existing neighborhood assets and current preview workflow without deleting or replacing them.
2. Establish the small three-house test area and the first-person scale reference.
3. Build the map, ground surfaces, street, house shells, and basic collision.
4. Build one complete, full-size furnished house with a real interactive front door and a seamless street-to-interior connection.
5. Test first-person scale, room proportions, furniture clearance, door movement, collision, and indoor/outdoor sightlines with the player body invisible.
6. Add representative physics objects and simple interactions/items to prove the world interaction system.
7. Build two additional distinct houses and finish the surrounding street environment.
8. Produce visual previews and basic graphics/physics statistics.
9. Improve the environment based on those previews.
10. Add more detailed Wii U-oriented checks as the actual game engine and build process become available.
11. Only later add the visible player body and connect the environment to the real Wii U game executable and WUHB packaging pipeline.

## Important limits

This scope defines the intended design and tests; it does not mean the interactive game or physics have already been implemented. Door behavior, physics, collision, and seamless traversal must be implemented in the game runtime, then tested there. Static renders can show appearance but cannot prove interaction works.

This test system is an early-warning and quality-control tool. It cannot perfectly reproduce Wii U hardware, Aroma behavior, or real console frame rate. Final validation on the actual Wii U is still required.
