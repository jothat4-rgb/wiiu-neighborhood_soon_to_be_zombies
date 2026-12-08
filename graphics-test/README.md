# Graphics Test Area — Design Brief

## Purpose

Create a small, computer-rendered neighborhood prototype to prove that the project can achieve believable, non-cartoonish visuals before any Wii U integration is attempted.

This is a visual-quality test, not the full game and not a replacement for the existing neighborhood project.

## Visual target

- Realistic proportions and materials, aiming above late-PS2-era visuals and toward an attainable early-to-mid-PS3 look.
- Natural, restrained colors; avoid toy-like shapes, exaggerated proportions, glossy plastic surfaces, and overly saturated colors.
- Good enough to look like a playable game environment, not a photorealistic showcase.
- Prioritize what is visible at normal first-person viewing distance.

## Prototype scope

Build one compact residential street segment containing:

- Three visibly distinct American suburban houses.
- One house with a furnished, inspectable interior.
- Road, curb, sidewalk, driveways, lawns, and believable lot boundaries.
- Trees, shrubs, fences, mailboxes, bins, and a small number of street details.
- Doors and windows modeled with sensible proportions; interaction can be added after the visual test.
- Street-level and elevated preview cameras, with first-person-height views treated as the primary quality check.

## Avoiding obvious repetition

Reuse efficient construction methods where appropriate, but do not make the houses look like duplicated kits. Give each house its own overall silhouette and layout: vary roof form, footprint, porch/garage arrangement, window rhythm, exterior finish, and landscaping. Reuse should happen mostly in hidden construction details and shared material sets, not in repeated whole-house designs.

## Performance-aware art direction

- Prefer efficient geometry and shared materials where they do not harm the visible result.
- Use texture detail and carefully chosen material variation instead of excessive geometry.
- Keep distant scenery simpler than nearby scenery.
- Avoid expensive effects unless the prototype demonstrates that they materially improve the image.
- Do not optimize so aggressively that the result becomes visibly crude.

## Validation

The first pass must be rendered and inspected on a computer workflow without requiring a Wii U. Produce views that show:
1. The full street layout.
2. The houses from normal street-level / first-person height.
3. Close views of exterior materials and architectural details.
4. The furnished interior.
5. A neutral daylight view and, if affordable, a simple evening/night view.

A successful render only proves the visual direction. Actual Wii U performance and in-game appearance must be validated separately later.

## Working approach

The project owner is acting as director and is not expected to supply assets, write code, use Blender, or perform technical assembly. The development assistant should handle design, asset creation or sourcing, scripts, workflow setup, and repository organization wherever available. Ask the owner only for meaningful visual approvals or decisions that cannot reasonably be made on their behalf.

## First milestone

Deliver a small, coherent, believable street segment with three distinct houses and one furnished interior. Expand only after the visual result is acceptable.
