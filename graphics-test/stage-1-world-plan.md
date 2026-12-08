# Stage 1 — Build the neighborhood world

## Goal

Create a small, original 3D neighborhood test area and inspect it in rendered images before trying to run anything on the Wii U. This stage is about the world itself—not the player or gameplay.

The first test area will be a short suburban street with three noticeably different houses, yards, sidewalks, driveways, and neighborhood details. It should be large enough to judge the overall look but small enough to build and improve quickly.

## Visual direction

- Aim for a grounded, believable early-to-mid PS3-era look, within sensible Wii U limits.
- Avoid a toy-like, overly smooth, or cartoon appearance.
- Create our own materials, colors, surface treatment, lighting, and scene design.
- Existing models may be reused only if they meet the quality target. Reusing a model does not mean keeping its old textures, materials, lighting, or visual style.
- The three houses must have different shapes and details. They should not look like the same building copied three times.
- Use small natural variations in lawns, plants, fences, surface wear, and object placement so the area does not look stamped out.

## What belongs in the first test area

1. **Street:** asphalt, road edges, curbs, sidewalks, driveways, road markings, and a little believable wear.
2. **Three different houses:** distinct roof shapes, exterior materials, colors, windows, doors, garages or porches, and trim.
3. **Yards:** lawns, planting beds, bushes, trees, paths, fences, and varied ground details.
4. **Neighborhood props:** mailboxes, bins, streetlights, utility details, and small decorations.
5. **Original graphics:** custom materials and colors, natural lighting and shadows, and surface detail that helps the scene feel less artificial.
6. **One interior sample:** build at least one room/interior section as a later visual check, while keeping the first main preview focused on the outdoor area.

## Build and inspection order

- First, create the small outdoor test area.
- Render an overhead view, an angled view, and close views of each house.
- Inspect the images and improve anything that looks obviously duplicated, flat, toy-like, or out of proportion.
- Then add or improve the sample interior and render it separately.
- Keep the scene organized and reasonably lightweight so it can eventually be adapted for the Wii U.

## Explicitly not part of Stage 1

Do not start the player, first-person camera controls, visible body, zombies, survival systems, or gameplay yet. Do not spend this stage implementing door interactions, physics, or movable objects. Those belong to later stages.

The buildings should still be designed with believable real-world proportions so a first-person view can be added later without rebuilding the whole neighborhood.

## Important testing limit

A Blender render is a visual inspection tool. It does not prove that the scene will run at a particular frame rate on Wii U. Later we will need to check asset sizes, simplify expensive details where needed, and eventually test on the actual console.
