# 06: UX, feel, sound and photo mode

Tags: **CORE** needed, **PLUS** strong add, **DREAM** later. Numbers marked * are tuning starts. Nothing here has been playtested.

**Rules for every screen**
1. The garage is the interface; use a screen only when it does the job better.
2. One button always goes back, and going back never loses work.
3. Show price, fit and hp change before asking for a decision.
4. Repetition shrinks as you learn. Pride moments never do.

## 1. Controls and modes (CORE)

| Action | Mouse / keyboard | Gamepad |
|---|---|---|
| **Everywhere:** back, tablet, pause | Esc, Tab, P | B, View, Menu |
| **Walk:** move, look | WASD, mouse | Sticks |
| Use | E or left click | A |
| Tool wheel, flashlight | Hold Q, F | Hold LB, D-pad up |
| Build mode | B | Y |
| **Build:** orbit, pan, zoom | Right-drag, middle-drag, wheel | Right stick, left stick, triggers |
| Pick up or place, rotate | Left click, Q/E | A, LB/RB |
| Recolour, duplicate, store | C, V, Delete | X, Y, D-pad down |
| Undo, redo | Ctrl+Z, Ctrl+Y | D-pad left, right |
| **Wrench:** orbit, zoom | Right-drag, wheel | Right stick, left trigger |
| Choose bolt or part | Point | Left stick snaps to nearest |
| Turn or fit | Hold left click | Hold right trigger |
| See-through, finish the rest | X, R | Y, hold X |
| **Pipe:** add or drag point | Left click, drag | A, left stick |
| Point depth | Shift + drag | Hold LB + left stick |
| Diameter, remove point | [ and ], Delete | D-pad up/down, X |
| **Dyno:** throttle, compare | Hold W, C | Hold right trigger, X |
| **Tablet:** move, choose, tabs | Mouse, or arrows, Enter, Q/E | Left stick, A, LB/RB |

Pipe mode orbits and undoes like build mode. **Keyboard only:** arrows move the selection, item or point; Enter acts; Shift + arrows orbits; Page Up/Down sets zoom or depth.

**Moving between modes**
- Walk is home. Use an engine to wrench, a pipe end to draw, the dyno desk to test. Back returns you to where you stood.
- The camera glides in 0.4 s*, or cuts with reduced motion.
- Finishing a pipe offers "Dyno it"; a dyno result offers "Change piping".
- A bottom strip shows up to five live actions, with icons for the last device used.
- The tablet pauses the world.

```
1. WALK
+--------------------------------------------+
| $1,240   Rep 4 [####----]                  |
|                                            |
|                [Engine bay]                |
|                E  Work on engine           |
|                                            |
| Job: brake pads 2/4                        |
| E Use   Q Tools   B Build   Tab Tablet     |
+--------------------------------------------+
```

## 2. The tablet (CORE)

At launch it sits on the workbench in your saved garage, showing **Continue**, so the main menu gets better looking as you do. In play you raise it in your hand.

| Tab | Holds |
|---|---|
| Jobs | Pay, parts, tools needed, rough length; one pinned job |
| Shop | Tools, gear, parts; "fits my car" and "I can afford" filters; wish list |
| Garage | Tier progress, storage, layouts, before/after |
| Cars | Build tree, missing parts, dyno history |
| Skills | Points and plain effects |
| Map | Parts yard, auctions, barn finds, test track, as they unlock |

- Locked items stay visible with a reason: "Rep 15" or "$320 short".
- Buying shows cash before and after. Large items go straight to placement.
- Settings, Photos and Save share a corner button.

```
2. TABLET
+--------------------------------------------+
| JOBS SHOP GARAGE CARS SKILLS MAP    [gear] |
|--------------------------------------------|
| > Brake pads, hatchback     $180  Short    |
|   Clutch, coupe             LOCKED: Rep 9  |
|--------------------------------------------|
| Tools: all owned   Parts $60   Keep $120   |
|            [ Pin ]   [ Take job ]          |
+--------------------------------------------+
```

## 3. Wrenching: satisfying, not a chore

**Hold is the default (CORE).** Resistance, a crack as the bolt breaks free, a quick spin, then it lands in a magnetic tray. Keep holding and sweep to the next bolt. No click-per-turn, timing test or accidental stripping.

| Tool | Per bolt* | What you see |
|---|---|---|
| Hand wrench | 1.2 s | Full arm strokes |
| Ratchet | 0.7 s | Fast clicks |
| Electric ratchet | 0.4 s | Steady spin, small light |
| Impact gun | 0.2 s | Hammering burst |
| Pro set (T4+) | 1 s for the whole pattern | Moves around the bolts itself |

- Groups show 2-6 bolts*, even when the real part has more.
- The part is the payoff: it lifts free with weight and leaves a clean gap.
- Fitting snaps in when close and ends with a torque-wrench click.
- See-through view outlines whatever blocks a part.
- Wrong tool: the game names the right one and offers to swap.

**Finish the rest (CORE).** After doing a part type by hand three times*, hold one button to finish its bolts in a short, sped-up sequence for full reward. A skill later extends this to whole assemblies. First engine start, first turbo and a hero car's final panel stay hands-on unless assists are on.

**Assists (CORE):** Relaxed (one hold per part), Standard, or Hands-on (every bolt). Change any time, with no reward penalty.

```
3. WRENCH
+--------------------------------------------+
| Turbo > Exhaust housing      Bolts 3 of 5  |
|          (x)------(x)       x = out        |
|           | TURBO  |        O = selected   |
|          (O)      ( )                      |
|              (x)                           |
| Ratchet, 14 mm: right size                 |
| Hold LMB Turn  X See-through  R Finish     |
+--------------------------------------------+
```

## 4. Placing and recolouring (CORE)

- Items preview in their real colour and align to walls, neighbours and a 10 cm grid*. Hold Alt (gamepad: click left stick) for free placement.
- Fits: solid outline and tick. Blocked: striped outline, cross and a reason, such as "Lift needs 40 cm more height".
- Moving a filled shelf moves its contents. Storing is free.
- Recolouring previews live: pick a zone, a colour, then matte, satin, gloss or metallic. "Copy look" paints matching items.
- Lights preview switched on, with colour and brightness sliders.
- **PLUS:** saved layouts and garage-wide colour themes. **DREAM:** signs and decals from your own images.

```
4. BUILD AND RECOLOUR
+--------------------------------------------+
| BUILD  $860              Undo  Redo  Done  |
|                            +--------------+|
|     ______                 | TOOL BOX     ||
|    |______|  [tick] fits   | Zone: Body   ||
|    |______|                | [][][][] +   ||
|    |______|                | Matte *Gloss ||
|  - - wall line - -         | [Copy look]  ||
| Rotate Q/E   Free Alt      +--------------+|
+--------------------------------------------+
```

## 5. Drawing pipes for a non-engineer (CORE)

**Start with something that works.** Choose a start; only matching ends glow. Choose an end and the game draws a sensible route, so you improve a pipe instead of facing empty space.

1. **Pull it.** Drag the pipe to add a bend; drag a point to move it.
2. **Judge depth.** Points slide on the plane facing you. A drop line shows height, and three arrows allow exact moves.
3. **Smooth corners.** Bends round themselves and cannot fold too tightly.
4. **Clear clashes.** Stripes and a label: "Touches radiator". "Nudge clear" finds a small fix. A clashing pipe can be saved as a draft, not fitted.
5. **Size it.** Small, Medium or Large, with inches beside them.
6. **Finish it.** Material, polish, wrap and weld look change appearance and price, not power.

**Live hp**
- One large number: peak hp, with the change against the fitted pipe. Arrow, sign and colour agree.
- It updates while dragging, up to 10 times a second*. Changes under 1 hp are hidden.
- One plain reason, always the biggest loss: "Two tight bends cost 6 hp". Select it to highlight the section.
- "More" shows length, pressure loss and the power curve. Never required.
- Pipe screen and dyno use the same rules and saved data, so they must agree.
- A scenic, slower route is valid and never called wrong.

**PLUS:** "Suggest a better route" as an optional ghost, mirrored twin pipes, saved kits, animated airflow. **DREAM:** cut-and-weld fabrication.

```
5. PIPE BUILDER (numbers illustrative)
+--------------------------------------------+
| Turbo -> Intercooler        PEAK 372 hp    |
|                             UP  +8 vs now  |
|   [TURBO]==o                               |
|            \\                              |
|             o====o///  Touches radiator    |
|                  \\        [Nudge clear]   |
|                   [INTERCOOLER]            |
| Biggest loss: 2 tight bends, -6 hp  [Show] |
| Size: Small [Medium] Large   $140   More   |
| Undo  Redo  Save draft          [ Fit it ] |
+--------------------------------------------+
```

**Dyno:** the curve draws live over the last run's dashed line, then shows one result, the change and its cause. Release to stop.

## 6. Teaching by doing (CORE)

Hints are one line of 12 words at most*, appear after a 6 s* pause, and stop once you've done the action twice*. The tablet keeps them under Help.

| Moment | Learned by doing |
|---|---|
| Dark garage; the tablet buzzes | Look, walk, open tablet |
| First job, with borrowed tools | Turn, fit, get paid |
| Buy a light | Shop, place, see the room change |
| Buy a tool box | Recolour, store |
| First dyno | Hold throttle, read one number |
| First pipe, already routed | Pull one bend, watch hp move |

## 7. Sound

- **Tools (CORE):** contact, strain, break-free and drop, with 4-6 variations*. Heavy parts land lower.
- **Engines (CORE):** idle, load and lift-off layers by family: rotary, inline four, inline six, V6, V8, flat four. Exhaust size and muffler shift the tone.
- **Boost (CORE):** turbo spool follows simulated boost, with blow-off on lift; supercharger whine follows rpm.
- **Room tone (CORE):** bare concrete echoes, and filling the room softens it. Bulb hum, compressor, rain on the roof.
- **Radio (PLUS):** only original music or tracks licensed for use in games. Log title, author, licence, source and date. "Free online" is not a licence. **DREAM:** play the owner's local files.
- Effects follow the same licence rule. Never extract audio from other games.
- **Vibration (PLUS):** soft while turning, one tap at break-free. Adjustable or off.

## 8. Lighting moments

- **CORE:** the first light replaces the bare bulb's gloom; each new tier lights bay by bay, skippable; first start sweeps headlights over the wall.
- **PLUS:** a finished car gets strip reflections running along its paint; Work, Show and Night scenes on one switch; chosen time of day through the open door.

## 9. Photo mode and the garage's story

- **Photo mode (CORE):** from pause or the tablet. Free camera, zoom, blur, exposure, hide interface.
- **PLUS:** light presets, turntable, door and bonnet posing, dyno-sheet overlay, prints for your wall.
- **Before/after (CORE):** automatic pictures from fixed corners on day one and at each tier, compared with a slider.
- **Timelapse (PLUS):** saves log garage changes as item ids and positions, then replay them in 30-60 s*. Later model swaps will alter replays, so the pictures are the true record.
- **DREAM:** walk through your garage as it was at each tier.

## 10. Accessibility

| Need | Provision | Tag |
|---|---|---|
| Text | 100-200% scaling, body at least 18 px at 1080p*, high contrast | CORE |
| Colour | Shape, pattern or words with every colour; palette choices | CORE |
| Controls | Full remap; hold or toggle everywhere; sensitivity, invert | CORE |
| Motion | Cuts instead of glides, no sway or shake, field of view, centre dot | CORE |
| Effort | Auto-assist finds bolts, swaps tools, routes pipes | CORE |
| Hearing | Captions for speech and key sounds; visual engine warnings | CORE |
| Flashing | Reduction on by default; none required | CORE |
| One-handed | Mouse-only click-to-walk and action wheel; left/right key presets | PLUS |

First launch asks four things with live previews: text size, motion, controls, assists.

## 11. Saves, undo and settings (CORE)

- **Autosave** after jobs, purchases, fitted parts and mode exits, plus every 5 min*. Keep 10 rolling* and unlimited named saves. A damaged save offers the previous one. Mid-job state is kept.
- **Undo:** 50 steps* in build and pipe modes, including colours. It never reverses purchases or pay.
- **Refunds:** full price until the next job is paid or the game closes, then 50% (see `02-economy.md`).
- Wrenching needs no undo: refit the part, or reverse "Finish the rest" in one action.
- Confirm only selling a car, scrapping a part or deleting a save.
- **Settings:** Display, Sound (separate volumes), Controls, Accessibility, Assists, Game. Changes apply live, with reset per section.

## 12. Checks before calling it good

- The owner finishes the first job, places a light and recolours a box without outside help.
- The owner improves a pipe and can say why hp rose.
- By the tenth repeated job, wrenching is not described as a chore.
- Pipe hp and dyno hp match for the same build.
- Every CORE flow works on keyboard only, gamepad only, at 200% text and in greyscale.
