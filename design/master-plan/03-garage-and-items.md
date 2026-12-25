# The Garage and Everything In It

All dimensions, bonuses and limits are **tuning starts**; nothing here has been tested. Tags: C = CORE, P = PLUS, D = DREAM. Prices belong to the economy plan.

## 1. Five tiers

Feet, width x depth x ceiling, seen from the street.

| Tier | Size | Doors | Holds |
|---|---|---|---|
| T1 Bare single bay | 14x24x9 | 1 | One car, one bench wall, one bulb |
| T2 Two-car home garage | 24x24x10 | 2 | Project car, job car, engine corner |
| T3 Four-bay workshop | 48x30x14 | 4 | Full-height lifts, tyre corner, first welding |
| T4 Performance shop | 72x50x18 | 5 front, 1 rear | Dyno, paint booth, fabrication, engine room |
| T5 Full-scale dream garage | 120x80x24 | 7 front, 2 rear | Showroom, lounge, mezzanine, car storage, yard |

Suggested T5 plan; each earlier garage survives inside the next.

```
REAR 0       24       48       72            120
  80 +--------+--------+--------+-------------+
     |Storage |Fab hall|Wash/way|Lounge+office|
  50 +--------+--------+--------+-------------+
     |Engines |Welding |Paint   |             |
  30 +--------+--------+--------+  Showroom   |
     |T1/T2   |T3 bays |Dyno    |             |
   0 +--------+--------+--------+-------------+
STREET
```

Rooms are suggestions: interior walls are placeable items.

### Expanding without wrecking the layout (CORE)
1. The front-left corner is the permanent origin. The building grows only **right, back and up**, so saved positions stay valid.
2. Floor items never move unless asked.
3. For each replaced wall, choose: **move it** (mounted items travel with it, keeping their spacing) or **keep it** as an interior wall with an opening.
4. Ceiling items rise with the roof; hanging lights can keep their old height on longer cables.
5. A walk-through preview and automatic restore point come first.
6. Anything that cannot fit goes to free, unlimited storage, customization intact. Nothing is sold or deleted.

## 2. Item catalog (128)

Tier is when an item reaches the shop.

A permanent, unsellable **loaner kit** also arrives with the first job, and a plain driveway spot exists from the start.

**Hand tools**
1. Ratchet and socket set [T1-C]: undoes most bolts
2. Combination wrenches [T1-C]: reach tight bolts
3. Screwdriver set [T1-C]: trim and clamps
4. Plier set [T1-C]: clips, hoses, wire
5. Hammer and mallet [T1-C]: free stuck parts
6. Hex key set [T1-C]: interior, brake fasteners
7. Torque wrench [T1-C]: earns quality bonus
8. Breaker bar [T1-C]: frees seized bolts
9. Pry bars [T1-P]: separate mounts, panels
10. Brake bleeder [T2-C]: finishes brake work
11. Bearing puller [T2-C]: hubs and pulleys
12. Tap and die set [T2-P]: repairs threads
13. Precision measuring set [T3-C]: checks engine wear

**Power tools**
14. Corded drill [T1-C]: drills metal
15. Angle grinder [T2-C]: cuts metal
16. Cordless impact wrench [T2-C]: faster wheel work
17. Air impact wrench [T2-C]: fast heavy bolts
18. Air ratchet [T2-P]: faster engine-bay work
19. Heat gun [T2-P]: wrap, shrink tubing
20. Orbital sander [T2-C]: paint preparation
21. Machine polisher [T3-P]: restores gloss
22. Die grinder [T3-P]: ports cylinder heads
23. Battery charging station [T2-P]: docks cordless tools

**Tool boxes and organisation**
24. Portable tool box [T1-C]: first tool home
25. Rolling tool cart [T1-C]: tools beside car
26. Five-drawer roller cabinet [T2-C]: working drawers
27. Top chest [T2-C]: stacks on cabinets
28. Side locker [T3-P]: tall tools, jackets
29. Modular tool wall [T4-C]: chests, lockers, worktop
30. Full-length tool suite [T5-P]: player-sized sections
31. Foam drawer organiser [T2-P]: tool-shaped cut-outs
32. Pegboard [T1-C]: hangs tools
33. Slatted wall panel [T2-P]: hooks, bins, shelves
34. Magnetic parts tray [T1-P]: holds removed bolts

**Shelving and storage**
35. Folding workbench [T1-C]: basic parts repair
36. Steel workbench [T2-C]: holds vise, machines
37. Bench vise [T2-C]: clamps parts
38. Wire shelf [T1-C]: stores visible parts
39. Heavy steel shelf [T2-C]: stores large parts
40. Floating shelf [T1-P]: small displays
41. Parts bin rack [T2-C]: sorts hardware
42. Wall cabinet [T2-C]: closed storage
43. Tyre rack [T2-C]: shows owned wheels
44. Overhead platform [T2-P]: uses ceiling space
45. Pallet racking [T4-P]: stores engines
46. Body panel rack [T3-P]: hangs doors, hoods

**Lighting**
47. Bare bulb [T1-C]: starting light
48. Clamp work light [T1-C]: aims anywhere
49. Tube shop light [T1-C]: broad, cheap light
50. Magnetic inspection light [T1-C]: highlights faults
51. LED strip [T2-C]: cut to length
52. Hexagon light grid [T3-P]: ceiling pattern editor
53. High-bay light [T3-C]: lights tall ceilings
54. Track spotlight [T3-P]: features cars
55. Custom neon sign [T2-P]: player's text, shape
56. Toe-kick lighting [T3-P]: glow beneath cabinets
57. Recessed floor light [T4-P]: outlines bays
58. Vintage pendant [T2-P]: warm hanging light
59. Moving show light [T5-D]: car reveals

**Lifts and heavy equipment**
60. Floor jack [T1-C]: raises one end
61. Jack stands [T1-C]: allow undercar work
62. Creeper [T1-P]: faster undercar work
63. Portable scissor lift [T2-C]: suits low ceilings
64. Two-post lift [T3-C]: full undercar access
65. Four-post lift [T3-P]: work or stacked parking
66. In-ground lift [T5-P]: clean showroom floor
67. Transmission jack [T3-C]: gearbox removal
68. Car dollies [T2-P]: push cars sideways
69. Overhead crane [T5-D]: moves engines across shop
70. Car turntable [T5-P]: rotates display cars

**Engine room**
71. Engine hoist [T2-C]: removes engines
72. Engine stand [T2-C]: rotates engines
73. Parts washer [T2-C]: cleans reusable parts
74. Hydraulic press [T3-C]: bearings, bushes
75. Valve spring compressor [T3-C]: head rebuilds
76. Head flow bench [T4-P]: measures ported heads
77. Rotating assembly balancer [T4-P]: high-rpm builds
78. Cylinder boring machine [T5-P]: oversize builds
79. Engine run stand [T4-P]: starts engines outside cars
80. Ultrasonic cleaner [T3-P]: restores injectors

**Fabrication**
81. MIG welder [T3-C]: steel exhausts, brackets
82. TIG welder [T4-C]: stainless, aluminium, titanium pipe
83. Welding table [T3-C]: clamps work
84. Tubing bender [T3-C]: makes pipe bends
85. Tubing notcher [T3-C]: fits tube joints
86. Metal band saw [T3-C]: straight pipe cuts
87. Bead roller [T4-P]: helps hoses grip
88. Sheet metal brake [T4-P]: folds panels
89. Plasma cutter [T4-P]: flanges, custom signs
90. Metal lathe [T4-P]: turns adapters
91. Milling machine [T5-P]: custom mounts
92. 3D printer [T4-P]: ducts, badges, decor

**Dyno, paint and tyres**
93. Chassis dyno [T4-C]: measures wheel power
94. Dyno fan [T4-C]: cools longer pulls
95. Dyno screen wall [T4-P]: compares graphs
96. Portable spray kit [T2-C]: basic painting
97. Paint booth [T4-C]: best finishes
98. Paint mixing station [T4-C]: custom colours
99. Tyre machine [T3-C]: mounts tyres
100. Wheel balancer [T3-C]: completes tyre jobs
101. Alignment rack [T4-C]: handling jobs

**Compressor and air lines**
102. Pancake compressor [T2-C]: runs one tool
103. Upright compressor [T3-C]: feeds whole shop
104. Rigid air pipe [T2-C]: snaps along walls
105. Retractable hose reel [T2-C]: extends reach
106. Air dryer [T3-P]: improves paint quality

**Tech**
107. Fault-code scanner [T1-C]: electronic diagnosis
108. Shop computer [T2-C]: orders, jobs, layouts
109. Tuning laptop [T3-C]: changes engine maps
110. Smart lighting controller [T3-P]: scenes, schedules
111. Sound system [T2-P]: plays player's local music
112. Camera and monitor [T3-P]: live views, timelapse

**Safety**
113. Fire extinguisher [T1-C]: completes welding setup
114. Glove and goggles station [T1-P]: changes worn gear
115. Welding curtain [T3-P]: blocks glare; divides space
116. Exhaust extraction hose [T3-P]: clears engine smoke

**Office, lounge and decor**
117. Shop stool [T1-P]: sit and work
118. Leather sofa [T3-P]: sit, admire cars
119. Mini fridge [T2-P]: opens; choose contents
120. Arcade cabinet [T4-D]: playable original minigame
121. Trophy case [T3-P]: milestones, retired parts
122. Poster frame [T1-P]: shows player's images

**Floors, walls, doors and ceilings**
123. Floor kit [T1-C]: paint, epoxy, tile, plate
124. Wall kit [T1-C]: finishes, windows, interior walls
125. Garage door kit [T1-C]: roll-up, sectional, glass
126. Ceiling kit [T2-P]: panels, beams, skylights

**Exterior and yard**
127. Driveway and facade kit [T2-P]: paving, siding, sign
128. Yard kit [T4-P]: fence, container storage, trailer

## 3. Customizing everything

One shared editor serves every item; its record lists which controls apply.

| Control | Options | Tag |
|---|---|---|
| Colour | Separate body, trim, handle, accent; saved swatches | C |
| Finish | Matte, satin, gloss, metallic, chrome, brushed, wrinkle | C |
| Material | Steel, stainless, aluminium, wood, carbon, plastic, where sensible | C |
| Size | Width/height variants; modular pieces, never stretched | C |
| Contents | Drawers, shelves, racks, fridges | C |
| Light | Any colour, 1800-10000 K, brightness, beam, groups | C |
| Effects | Fade, pulse, chase, music reactive; reduced-flash switch | P |
| Decals | Text, stripes, imported images; layered | P |
| Hardware | Handles, wheels, legs, worktops | P |
| Wear | New-to-weathered slider | P |

Copy a style between items or recolour all matching items at once. Moving and recolouring owned items are free.

### Tool boxes with real tools (CORE)
- Every drawer opens individually and holds the exact tools owned, in their chosen colours.
- Taking a tool leaves its outline empty; finishing a step returns it.
- Drag to arrange, label drawers, or auto-sort.
- Closed drawers do not draw their contents, for performance.

### Placement
- **Snap** (default): 6-inch grid, 15-degree turns, wall and edge snapping.
- **Free**: any position and angle; small items sit on surfaces.
- Duplicate, multi-select, group, lock, undo and redo.
- Overlays show door swing, lift height and car access. Only true overlaps or insufficient lift height block placement; the rest is advice.

### Walls, ceilings, power and air
- **Mounts:** wall items need a wall; ceiling items need a ceiling or beam. Deleting a wall sends its items to storage.
- **Power:** place 120 V and 240 V outlets anywhere; large machines need 240 V. Auto-connect routes cords. Breakers never trip.
- **Air:** compressor, pipe, then outlet or reel (30-foot reach). Auto-route available. Compressor size limits which tools connect; air never runs out mid-job.
- Cords and pipes can be hand-routed, coloured or hidden.

### Saved layouts and blueprints
- **Layout (CORE):** the whole garage, in unlimited named slots. Loading rearranges owned items; missing ones appear as ghosts with a shopping list; unused ones go to storage.
- **Blueprint (PLUS):** a reusable group, such as a welding corner, including colours, drawers and wiring.
- **Dream planner (PLUS):** design with every item and tier for free, then save it as a goal.

## 4. How gear affects play

1. **Access:** jobs ask for a capability, such as "weld aluminium", not a named item. Any suitable item works.
2. **Speed:** gear, skills and shortcuts together save **at most 25% of a job's listed minutes**. Single steps can feel much faster (an impact wrench on one bolt). Gear grades: basic 0%, good 8%, professional 15%, best 20%. Duplicates do not stack.
3. **Quality:** better gear can raise pay or finish; basic gear carries no penalty.

**Protecting pretty layouts**
- Hand tools count even in storage. Large machines must be placed and connected, anywhere on the property.
- Distance, tidiness, colour and theme never affect bonuses. No item has negative stats.
- Every style within a grade performs identically.
- A free headlamp keeps work readable in dark, moody rooms.

## 5. Garage styles (PLUS)

Presets change finishes and lighting, never positions. Mix freely or save your own.

- **Clean Showroom:** white walls, gloss grey floor, hexagon lights
- **Midnight Neon:** black surfaces, magenta and cyan strips
- **Old-School:** brick, wood benches, warm pendants, worn red steel
- **Race Team:** checker floor, matching cabinets, numbered bays
- **Street Tuner:** raw concrete, stickers, stacked wheels
- **Industrial Fab:** exposed beams, conduit, amber light
- **Luxury Collection:** stone, walnut, glass, gallery spotlights
- **Desert Barn:** weathered timber, metal roof, string lights

## 6. Building it

- **ADR-0001 fit:** each item is a data record: size, mount, capabilities, power/air needs, controls, content slots. Saves store ids and changes. New behaviours, such as an arcade game, still need code.
- **First slice:** items 1, 24, 32, 38, 47, 49, 123 and 124, the shared editor, placement and one layout slot. Prove one tool box and one light first.
- **Main risk:** many shadowed lights and visible tools. Measure early on the owner's PC.

**Done when:** a filled, recoloured T1 garage expands to T2 with every item, drawer and colour intact, and reloads identically.
