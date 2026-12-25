# 07 Technical roadmap

Nothing here is built or tested. * marks tuning starts. Everything is CORE unless tagged PLUS or DREAM.

## 1. Milestones

Each ends in a packaged, playable build. Every time: tests pass, older saves load, budgets are measured and a screenshot is kept.

|#|Playable build|Contents|Done when|Owner does by hand|
|---|---|---|---|---|
|**M1 First Light**|A bare bay you can make your own|Walk and build cameras; buy, place, move, rotate and recolor 8 items; money; one bench job; simple photo mode and an automatic day-one picture; save/load; RX-7 on display and paintable. Run spikes S1-S4|A second tool box is added with data alone; the garage reloads exactly; the first job pays for a light|Install Unreal, Visual Studio and Blender; download the RX-7 and 13B; choose where models are stored (section 5); play the first minute|
|**M2 Wrenching**|Strip and rebuild the RX-7's outside, wheels and brakes|Slot tree; remove/fit loop; tool requirements; part condition; three job types|Shell to complete and back with no lost parts; blocked parts explain why|Judge the RX-7 against photos; say whether wrenching feels good|
|**M3 Heartbeat**|Pull, build and dyno the 13B|Hoist, stand, engine assembly, power math in C++, dyno screen, engine sound|C++ matches the prototype within 1 hp; a missing part stops the engine starting, with a reason|Download hoist and stand; judge the sound|
|**M4 Boost Lab**|Design a turbo kit and see it make power|Pipe editor, turbo, intercooler and exhaust; before/after dyno; airflow, fuel and knock limits; one supercharger. **Kit Lab** opens on the main menu|Diameter, length and bends change power in the right direction; pipes collide in the packaged build; pipes reload exactly|Download turbo parts; build three kits|
|**M5 Real Career**|Tiers T1-T3 as a proper game|Reputation, skills, economy, job board, about 60 catalog items*, garage expansion|A simulated career reaches T2 and T3 near 2 h and 8 h; a new save can always earn money|Play from a new save to T2; say what drags|
|**M6 Swap Shop**|Supra, and a 2JZ in the RX-7|Second car; mount kits; engine swaps; more engines with models|The Supra needs data and art, no new rules code; a swap survives save/load|Find or buy a stock Supra model; download engines|
|**M7 The Hunt**|Junkyard, auctions, barn finds|Small separate locations; car condition generator; restore and flip|The same seed gives the same find; no purchase can strand the player|Say which trip is most fun|
|**M8 Honda Bay**|Civic and S2000, tier T4|Two cars, their engines, about 90 items*|Each passes the car checklist (section 4)|Find a clean Civic model; decide on missing engines|
|**M9 Dream Garage**|Ranger, tier T5, full catalog|120+ items, large garage, lighting scenes; photo mode (PLUS)|A full T5 garage meets the budgets|Decide on a paid 2008 Ranger; build and photograph a dream garage|
|**M10 Out on the Road**|Test track and meets|Straight-line run first; meets (PLUS); free driving (DREAM)|Times improve with power and weight in the right order|Playtest the driving feel|

**Why this order:** M1-M4 answer the brief's fun question and face the worst risks with one car. M5 adds progression once that core is fun. **Change from the brief:** M7 comes before the last three cars, because it needs only two. The owner can reverse this.

**Build order is not unlock order.** Unlock order now matches: RX-7, Supra, Civic, S2000, Ranger. Customer cars also reuse hero models, so jobs before M6 are bench work or RX-7s.

**Gate after M4:** if wrenching or piping is not fun, fix that before adding content.

## 2. Systems map

|Module|Owns|May depend on|
|---|---|---|
|**GarageRules** (C++)|Money, reputation, skills, jobs, fitting rules, power, pipe losses, save data and migrations|Unreal core types only; no levels, actors or meshes|
|**GarageGame** (C++)|Placement, interaction, car assembly, pipe meshing, loading, disk saves|GarageRules|
|**GarageEditor** (C++, editor only)|Data import, content checks, model import settings|Both|
|**Data**|Text tables for items, parts, cars, engines, jobs, tiers and skills|Nothing|
|**Blueprints**|Menus, dyno screen, animation, lighting, sound|Call GarageGame; hold no rules|

Code lives in `Source/<Module>/`. Data stays as CSV/JSON in Git and is imported into Unreal tables by script.

**Flow:** action > rules return a result and reason > state changes > an event updates visuals. Only the rules change money or fitted parts.

## 3. Data types

**Item record** (shared by gear, parts, engines and cars)
`id, kind, name, price, unlock{level, tier, skill}, size_cm, placement{floor|wall|ceiling|surface, snap}, tags[], provides[], customize[], stats{}, mesh (optional), credit_id`

- Ids never change and are never reused.
- **If the mesh is missing, a labelled box of the right size appears.**
- `credit_id` points to author, link, license and download date. Import fails without it.

**Slot definition** (on a part)
`slot_id, accepts_tags[], required, blocked_by[], tool_tag, fasteners, socket`

**Part instance** (in a save)
`instance_id, item_id, parent_instance, parent_slot, condition, finish, tune{}`

The tree is saved as a flat list with parent links, because Unreal structs cannot contain themselves. A mount kit adds the tag that lets a swapped engine fit, so swaps need no special code.

**Pipe spec**
`pipe_id, role{intake|charge|exhaust|manifold}, from_port, to_port, points_cm[], bend_radius_cm, outer_diameter_mm, wall_mm, material, finish`

- Points are relative to the car.
- Length, total bend angle and flow loss are calculated, never saved.
- The mesh and power math share one smoothed path.

**Save schema**
`schema_version, content_version, created, played_s, rng_seed, player{cash_cents, rep_xp, skills[]}, garage{tier, surfaces, placed[], layouts[]}, cars[], parts[], pipes[], jobs[], world{listings, finds, messages}, stats`

- One small migration per version step, run in order (1>2>3).
- Write to a temporary file, check it, then replace. Keep 10 rolling autosaves*, as in the UX plan.
- Unknown ids go to a refundable "lost and found" list, never silently deleted.
- An older build refuses a newer save and never overwrites it.

## 4. Asset pipeline for each car

1. **Check the page:** license, original work, model year. Record the credit.
2. **Owner downloads it** (sign-in needed) into the ignored `SourceArt/` folder.
3. **Scale** in Blender to the maker's published length, width, height and wheelbase; compare with photos.
4. **Report:** a script lists objects, materials, triangles and holes. Repair or replace *before* splitting.
5. **Split** to a shared part list: shell, doors, hood, hatch, bumpers, fenders, glass, lights, seats, dash, wheels, brakes, suspension, exhaust, engine bay.
6. **Fill gaps:** outside-only models have nothing behind the panels. Use shared suspension, brake and bay parts, labelled as not 1:1.
7. **Pivots and sockets** at hinges and mounts, using fixed names.
8. **Materials:** separate paint, trim, glass, metal and rubber.
9. **Export and import by script:** Nanite for solid parts, ordinary meshes for glass, simple collision.
10. **Check:** strip and rebuild, paint, save/load, budget, owner approval.

Later cars start only after the RX-7 passes.

## 5. Hard risks and early spikes

**Throwaway spikes, all during M1:**

|Spike|Question|Pass|If it fails|
|---|---|---|---|
|**S1 Pipes**|Can a pipe be drawn and collide in a *packaged* build?|20 pipes edited smoothly; clicks hit them|Spline meshes with simple capsule collision, then snap-together pieces|
|**S2 RX-7 split**|Can this model become parts?|Door, hood, wheel and one inner area come off cleanly|Fewer, bigger parts, or another model|
|**S3 Heavy garage**|Do 5 car-weight models and 60 lights* hold the frame target?|Budget met on the owner's PC|Fewer shadowed lights, lighter models|
|**S4 Editor connection**|Can Claude place, save and reopen work reliably?|10 edits survive a restart|Text data, C++ and editor scripts; owner clicks the rest|

|Risk|Level|Mitigation|
|---|---|---|
|**Splitting cars**|High|S2; step 4 report; shared inner parts; one car at a time|
|**Models on a public repo**|High|This repo is a public fork (checked). Commit **no** downloaded or bought models, nor `.blend`, `.uasset` or textures made from them: a listed license does not prove ownership, and Git history is hard to erase. Commit links, credits, scripts and data. Add ignore rules *before* the first download|
|**Git LFS**|High|[GitHub limits LFS pushes to public forks and charges the parent's quota](https://docs.github.com/en/repositories/working-with-files/managing-large-files/collaboration-with-git-large-file-storage); the [free quota is 10 GiB storage and 10 GiB bandwidth](https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-storage-and-bandwidth-usage). Do not use LFS in this fork|
|**Missing engines**|High|No free model was found for the D16, F20C or Ranger engines. Buy, build from dimensions, or start those cars with a swap|
|**Runtime pipes**|High|S1; saved data is independent of drawing method. Epic's guide says Geometry Scripting meshes [do not support Nanite or Lumen](https://dev.epicgames.com/documentation/unreal-engine/geometry-scripting-users-guide-in-unreal-engine); recheck on 5.8|
|**Save breakage**|Medium|Versioning from M1; one sample save kept per milestone|
|**Lights and triangles**|Medium|S3. MegaLights uses hardware ray tracing for shadows by default, so confirm the graphics card first|
|**Unreal MCP**|Medium|Experimental, with [user reports of missing tools](https://forums.unrealengine.com/t/5-8-stable-mcp-is-not-initializing-exposing-tools-was-no-an-issue-in-5-8-preview/2729455). Commit before bulk edits, one call at a time, reopen to confirm|
|**Driving**|Medium|Chaos Vehicles is experimental. M10 starts with a straight-line run calculated by our own math|
|**Scope**|High|The gate after M4, and the cut list|

**Owner decision: where do models live?**
- **A. Private storage on the PC plus a backup drive (recommended):** simplest, no quotas, but the owner must keep the backup.
- **B. A new private repo:** version history, but quotas apply. GitHub [does not let a public fork be made private](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/working-with-forks/about-permissions-and-visibility-of-forks).

## 6. Performance budgets (starting targets*)

The owner's PC is unknown, so reset these after S3.

|Budget|Target|
|---|---|
|Frame rate|60 fps at 1440p in a full T5 garage|
|Game logic / graphics per frame|6 ms / 14 ms|
|Hero car|400k triangles, 120 separate parts|
|Visible at once|5 cars, 300 placed items, 60 lights|
|Pipe redraw while dragging|5 ms, light preview; full mesh on release|
|Full dyno curve|5 ms|
|Load garage / save|15 s / 0.5 s with no visible hitch|
|Graphics memory|80% of the card|

## 7. Automated tests

- **Rules (every change):** money never goes negative; fitting, blocking and removal; tier and level gates; job payouts.
- **Power:** match prototype results within 1 hp; more bends never add power; wider pipe never loses it in the current model. Each new engine matches published factory figures.
- **Pipes:** known paths give known length and bend angle; bad points are rejected.
- **Saves:** save, load, save again gives identical data; old samples migrate; damaged files fall back.
- **Content checks:** unique ids, valid tags, every required slot fillable, every item reachable by its tier, every mesh credited.
- **Career simulation:** a scripted player with a fixed seed measures time to each tier.
- **Packaged check:** launch, load a sample garage, take a screenshot, quit.

Rules tests run without graphics on the owner's PC. Content checks also run as a plain script. Feel, looks and sound stay with the owner.

## 8. If it drags, cut in this order

1. Free driving, keeping the straight-line run
2. Meets
3. Auctions, keeping the junkyard and barn finds
4. Centrifugal superchargers, keeping the first type
5. Engines beyond the five cars and two favourite swaps
6. Catalog from 120+ to 70, using color and finish variety
7. Ranger or Civic, *postponed* until a good model exists; never cut without asking the owner
8. Inner engine parts, keeping major assemblies
9. Five garage tiers down to three

**Never cut:** garage customization, the RX-7 build, your own pipes changing power, Kit Lab, a supercharger, the five named cars, or reliable saves.
