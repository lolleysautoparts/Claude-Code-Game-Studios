# Dream Garage master plan

Planned 2026-12-25 by nine specialist agents and combined by Claude. **Nothing here has been built or played.** Numbers are starting points; the two Python programs test the math, not the fun.

If files disagree, this one wins. The owner's own words are in `design/game-brief.md`.

## The game in one minute
You get the key to Unit 9: bare concrete, one bulb, $500, and a pegboard painted with the outlines of missing tools. You fix cars, buy and customize everything in the garage, build your five real cars from shells, and design your own turbo and supercharger kits, with every pipe you draw changing real power. It ends on Open Door Night in your own finished dream garage. Then you keep building.

## Five garages
| Garage | Size (ft) | Typical hours to reach* | Signature moment | Milestone that opens the next |
|---|---|---|---|---|
| 1 Single bay | 14x24 | 0 | Your first light turns a cave into your garage | **Dead on Arrival:** start a dead car |
| 2 Two-car | 24x24 | 2.1 | The RX-7 fires for the first time | **First Start:** RX-7 on wheels, rebuilt rotary running |
| 3 Four-bay | 48x30 | 7.8 | Your own pipes move the dyno curve | **My Pipes, My Power:** your design beats the RX-7's baseline |
| 4 Performance shop | 72x50 | 19.4 | Your own dyno, whole shop lit around it | **Dyno Night:** any hero car hits a target you picked |
| 5 Dream garage | 120x80 + yard | 39.0 | Lights up on every car you built | **Open Door Night,** whenever you want |

*Simulated, using guessed job times.

## Unlock table (the only one)
"Build" is the roadmap milestone that creates it. **Kit Lab, sandbox, paint, colors and placement are never locked.**

| Level | Garage | Opens | Build |
|---|---|---|---|
| 1 | 1 | Service jobs, loaner kit, parts store, lights, shelves, recoloring, photo mode | M1 |
| 2 | 1 | Hand tools, tool box | M1 |
| 3 | 1 | Brake and suspension jobs, jack, stands | M2 |
| 4 | 1 | Simple diagnosis, scanner, component flips | M5 |
| 5 | 1 | Folding bench, small rebuilds | M5 |
| **6** | **2** | **RX-7**, bodywork, spray kit, booth rental, advanced diagnosis | M2-M5 |
| 7 | 2 | Hoist, engine stand, 13B rotary | M3 |
| 10 | 2 | Dyno rental, whole-car flips (once M6 exists) | M3-M6 |
| 11 | 2 | Exhaust builder for your own cars | M4 |
| 12 | 2 | Engine rebuild jobs, salvage yard | M5, M7 |
| **15** | **3** | Two-post lift, lift jobs, easy engine swaps | M5-M6 |
| 17 | 3 | **Supra** with 2JZ, barn finds | M6-M7 |
| 19 | 3 | Welder, turbo and intercooler piping, customer pipe jobs, Simple tuning, 12 psi | M4-M5 |
| 20 | 3 | Car meets | M10 |
| 22 | 3 | **Civic** with B16 | M8 |
| 23 | 3 | Superchargers, Chevy 350, auctions | M4-M7 |
| 24 | 3 | LS V8, 1JZ | M6 |
| **28** | **4** | Own dyno, dyno-tune jobs, Expert tuning, E85, fabricated swaps, stainless, 25 psi, SR20DET, 4A-GE, 4G63, test track | M8, M10 |
| 30 | 4 | **S2000** | M8 |
| 32 | 4 | EJ257, FA20, custom manifolds | M8 |
| 35 | 4 | Machine shop, forged parts, full performance builds | M8 |
| 36 | 4 | **Ranger** | M9 |
| 38 | 4 | Own paint booth, collector flips | M8 |
| **42** | **5** | Showroom and its jobs, extreme swaps, titanium, no boost design cap | M9 |
| 47-50 | 5 | Legacy rewards: neon sign, engine wall, turntable, final plaque | M9 |

## Build order: ten playable versions
| # | Name | You can |
|---|---|---|
| M1 | First Light | Decorate a bare bay, earn a first paycheck, save, take photos |
| M2 | Wrenching | Strip and rebuild the RX-7's outside, wheels and brakes |
| M3 | Heartbeat | Pull, rebuild and dyno the rotary |
| M4 | Boost Lab | Design turbo and supercharger kits in **Kit Lab** |
| | | *Stop here until wrenching and pipes are fun* |
| M5 | Real Career | Play garages 1-3 with jobs, money, levels and skills |
| M6 | Swap Shop | Build the Supra and swap engines |
| M7 | The Hunt | Salvage yard, barn finds, auctions |
| M8 | Honda Bay | Build the Civic and S2000 in garage 4 |
| M9 | Dream Garage | Ranger, garage 5, full 128-item catalog |
| M10 | Out on the Road | Test track and car meets |

## Ideas to protect
1. Drag a pipe, watch the horsepower move, then see the new dyno curve draw over the old one.
2. Tool box drawers that open and hold the tools you really own.
3. Bigger garages that never wreck your layout.
4. The Outline Wall and Open Door Night.
5. Hold-and-sweep wrenching, with "Finish the rest" once you have done it by hand.

## Known problems
- **Models:** no clean 1:1 stock Supra, Civic or 2008 Ranger; no D16, F20C or Ranger engine model. Eight engine families still need sourced power figures.
- **Customer cars:** until more cars exist, jobs arrive as parts or engines on a pallet, or as your five models.
- **Power model v2:** 33 checks pass, 5 fail. No modified build has been compared with a real dyno sheet. The straightest pipe always wins on power, so engine-bay clearance must force the bends. Details in `09`.
- **Pacing:** the balance between play styles is 1.43x against a limit of 1.5x, so it is tight.

## Decisions
Claude proposed these on 2026-12-25 as the defaults; the owner saved the plan without changing them. Easy to change.
1. **Versions:** Civic Type R (B16B), Ranger 4.0 V6, Supra Turbo (2JZ-GTE).
2. **"1:1"** means exact outside size and shape; hidden parts underneath may be shared and generic.
3. **Car models** live on the owner's PC plus a backup drive, never in this public repo, nor files made from them.
4. **First car:** RX-7.

## Files
`01-progression` · `02-economy` + `prototypes/economy-concept/economy_sim.py` · `03-garage-and-items` · `04-cars-engines-kits` · `05-world` · `06-ux-and-feel` · `07-roadmap` · `08-review` (before fixes) · `09-power-model-results` + `prototypes/engine-power-concept/power_model_v2.py`
