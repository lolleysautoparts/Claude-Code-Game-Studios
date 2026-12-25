# ADR-0001: How the garage game is built in Unreal

## Status

Accepted

## Date

2026-12-25

## Last Verified

2026-12-25

## Decision Makers

The project owner approved it. Drafted by Claude.

## Summary

The garage game needs endless customization and power figures that respond to real parts, built mostly by Claude for one owner. It uses C++ for rules, data files for content, and Blueprints for looks and menus.

## Engine Compatibility

| Field | Value |
|-------|-------|
| **Engine** | Unreal Engine 5.8 or later (installed version not yet confirmed) |
| **Domain** | Core |
| **Layer** | Foundation |
| **Knowledge Risk** | HIGH |
| **References Consulted** | `docs/engine-reference/unreal/VERSION.md`, `current-best-practices.md`, `PLUGINS.md` |
| **Post-Cutoff APIs Used** | Unreal MCP Server plugin (experimental, 5.8), editor only; the game does not depend on it |
| **Verification Required** | Runtime pipe drawing and collision in a packaged build |

## ADR Dependencies

| Field | Value |
|-------|-------|
| **Depends On** | None |
| **Enables** | Later decisions on saving, pipe drawing and driving |
| **Blocks** | All Unreal game code |
| **Ordering Note** | Items, placement and saving come before cars and engines |

## Context

### Problem Statement
Choose where rules, content and visuals live before any Unreal code exists.

### Constraints
- Single-player, one owner, one PC.
- Claude writes most of it through Unreal's experimental editor connection.
- Free 3D models vary in quality and must be easy to replace.

### Requirements
- Everything is customizable, and new cars, engines and gear keep being added.
- Power responds to parts and piping, with math that can be tested.

## Decision

| Layer | Holds |
|---|---|
| **C++ rules** | Money, jobs, part fitting, engine power, pipe losses, saving |
| **Data** | Each car, engine, part and garage item: price, size, specs, 3D model, credit |
| **Blueprints** | Menus, dyno screen, animation, lighting, sound |

1. **Everything you buy is an item record** plus the player's changes (position, color, finish). A new tool box needs data, not code.
2. **Cars are a tree of slots.** The shell has an engine slot, the engine has a turbo slot, and so on. Each slot lists what fits.
3. **A pipe is saved as points, diameter and material.** The 3D pipe is drawn from that, and the power math reads the same data.

### Implementation Guidelines
- Blueprints call the rules; rules never depend on a specific Blueprint or mesh.
- The power math takes plain values and returns plain values, so it runs in automated tests without a level.
- Saves store item ids and changes, never mesh references, plus a save version number.
- Rewrite the power prototype; do not import it.

## Alternatives Considered

### Alternative 1: All Blueprints
- **Pros:** quickest start; easy for the owner to edit.
- **Cons:** complex math gets tangled; files are hard to compare in Git; hard to test.
- **Rejected because:** it grows badly to many cars and parts.

### Alternative 2: All C++
- **Pros:** tidy in Git; easy to test.
- **Cons:** slow for menus and visual changes; hard for the owner to tweak.
- **Rejected because:** much of this game is visual.

## Consequences

### Positive
- Content, model swaps and saves stay simple as the game grows, and the numbers can be tested.

### Negative
- Needs Visual Studio and a longer first setup.
- Downloaded cars must be split into separate parts by hand or in Blender.

## Risks
- **Pipe drawing.** Spline meshes have [reported runtime collision problems](https://forums.unrealengine.com/t/collision-detection-of-spline-meshes-at-runtime/767527). *Mitigation:* try [Geometry Scripting](https://dev.epicgames.com/documentation/en-us/unreal-engine/geometry-scripting-users-guide-in-unreal-engine) first; rule 3 lets the method change without breaking saves.
- **Driving.** Chaos Vehicles is experimental. *Mitigation:* the test track stays last.

## GDD Requirements Addressed

Foundational - no GDD requirement (this project uses `design/game-brief.md`). Enables: garage building, buildable cars, engine power, kit and pipe builder.

## Performance Implications
Not measured. Watch many lights and high-triangle models; test MegaLights and Nanite early.

## Migration Plan
None; no Unreal code exists yet.

**Rollback plan**: the data and power math carry over if the Blueprint/C++ split changes.

## Validation Criteria
- A second tool box or light can be added with data alone.
- A saved garage reloads exactly.
- The C++ power math matches `prototypes/engine-power-concept/` results within 1 hp.
- Player-made pipes collide correctly in a packaged build.

## Action Items
1. [ ] Install Unreal 5.8+ and Visual Studio 2022 (17.14 or newer) with C++ game tools
2. [ ] Build item records, placement and saving, using one tool box and one light
3. [ ] Rebuild the power math in C++ and check it against the prototype
4. [ ] Test both pipe methods in a packaged build, checking collision and speed
5. [ ] Break the RX-7 into slots as the pattern for the other cars

## Related
- `design/game-brief.md`, `design/model-sources.md`, `docs/unreal-pc-setup.md`
