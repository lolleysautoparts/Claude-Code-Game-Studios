# Game Brief: Dream Garage *(provisional title)*

## In your words
> Use my gut hub repo to create a game for me to play. I want a game where I can build my dream garage. I want to be able to start from nothing and eventually build up to a full scale dream garage build. Include everything I would put inside the garage also. Like tools, tool boxes, shelves, lights. Make everything fully customizable.

> I like all of those features. Are you able to connect to my unreal engine to build my game?

("Those features" are the eight question topics; each usual is spelled out below.)

> Straight to unreal. I want my cars to be 1:1 replicas of actual cars though. Maybe we can find an open source model for these cars

> The buildable cars should be a mark 4 Supra, 6th gen Honda civic hatchback, a 2008 ford ranger, fd rx7, and a Honda s2000. It's just for me to play and have fun with.

> I want you to find a bunch of different popular engine models and try to find 1:1 models of each one. Also add a program where I can make custom turbo/supercharger kits for each car. I want to be able to make my own exhaust and intercooler piping however I want. I also want to have realistic engine control so if I add a turbo it will increase power. Just find a bunch of popular engine models and do research to model each one. Take key features and mechanics from the game mechanic simulator.

> I want you to use a swarm of agents to plan out the games progression and any thing else you can think of. Be ambitious.

**Pitch:** Start with an empty one-car garage and a little cash, and build it into your dream garage while you build real cars part by part, down to the turbo kit and piping you designed.

**Genre:** garage builder and car-mechanic sim

**Controls:** mouse and keyboard; orbit camera for building, first person for walking and wrenching *(provisional)*

**Question:** is it satisfying to place garage gear, build an engine, and see your own turbo kit make power on the dyno? *(guessed)*

**Hooks:** the garage is fully customizable; piping you route yourself changes real power numbers.

**Intent:** soft or no failure (provisional)

## Look and references
- Look: clean stylized realism, glossy paint, LED glow, showroom polish *(provisional)*
- References: Car Mechanic Simulator (jobs, part-by-part repair, auctions, barn finds, junkyards, skills, garage upgrades, test track). Our own versions; none of its art, names or UI.
- View: 3D · Camera: orbit and zoom, plus first-person walk *(provisional)*

## First minute
*(guessed)* You stand in a bare, dim one-car garage. A first customer job pays cash. You buy a light and a tool box, place them, recolor them, and the room visibly comes alive.

## Challenge
*(provisional)* You can't go broke; the challenge is saving for the next big thing. A botched job pays less. Later, too much boost for the fuel and parts breaks things.

## Core loop
- Do customer jobs or restore and flip cars for cash
- Buy, place and customize tools, tool boxes, shelves, lights and the garage itself
- Better tools unlock better jobs, engine builds and kits
- Build your own cars, dyno them, show them off, expand the garage

## Goal & fail state
- Grow from a bare one-car garage to the full-scale dream garage, then keep building freely. No hard fail. *(provisional)*

## Features
- [ ] Garage building: buy, place, move, rotate, recolor; walls, floors, lighting, expansion
- [ ] Items: tools, tool boxes, shelves, lights, lift, workbench, engine stand and hoist
- [ ] Customer jobs and money
- [ ] RX-7 built part by part from a bare shell
- [ ] Engine removal, assembly and swaps
- [ ] Dyno using the engine power model
- [ ] Turbo/supercharger kit builder with freely routed exhaust and intercooler piping
- [ ] Supra, Civic hatch, Ranger and S2000, built the same way

## Your systems
- garage building · in the slice *(guessed)*
- tools, tool boxes, shelves, lights · in the slice *(guessed)*
- buildable cars · in the slice (RX-7 first) *(guessed)*
- engines and realistic power · thin stand-in *(guessed)*
- turbo/supercharger kits and custom piping · later *(guessed)*
- auctions, barn finds, junkyards, skills, test track · later *(guessed)*

## Keep
-

## Avoid
- Generic or made-up cars: they should be 1:1 replicas of real ones
- Copying Car Mechanic Simulator's art, names or UI *(guessed)*

## Out of scope
- Selling or publicly releasing it: it is for personal play. That would need automaker permission and a license check of every model.
- Multiplayer *(guessed)*

## Build order
1. Garage building, one customer job, money, and the RX-7 placed and paintable. Goal: afford the first upgrade.
2. RX-7 part by part, engine swaps, dyno
3. Turbo/supercharger kit and pipe builder
4. The other four cars, then more engines
5. Auctions, barn finds, junkyards, skills, test track

---
**Who it's for / what they feel:** the owner, playing for fun: pride in a garage and cars that are entirely theirs.

**Platform:** Unreal Engine on the owner's PC. Installed version not yet known; the editor connection needs 5.8 or later.

**Full plan:** `design/master-plan/README.md` (replaces the build order above where they differ)

**Related:** `design/model-sources.md` · `docs/unreal-pc-setup.md` · `prototypes/engine-power-concept/README.md`
