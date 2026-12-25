> Written before the fixes. Its blocking items have been applied to files 01-07; `README.md` is the current plan.

# 08 Independent review

Nothing was run. New numbers are tuning starts.

**Verdict:** strong plan, not yet one game. The career asks for cars, money and tools the other docs do not supply in time. Fix the eight blockers, then re-run the simulator.

## 1. Contradictions

### Blocking

| # | Conflict | Resolution |
|---|---|---|
| B1 | **Hero order.** 01 §7: RX-7, Ranger L17, Civic, S2000, Supra L36. 07 §1 builds the Supra second (M6) and the Ranger last (M9). M6's Supra needs L36, but T4 ships in M8. 05 §3 and §8 already put a barn Supra in T3 and let you keep it | New order: **RX-7 L6, Supra L17, Civic L22, S2000 L30, Ranger L36.** The barn Supra *is* the hero Supra: free shell, long project. If its clues are ignored, it still arrives |
| B2 | **Tier milestones vs money.** 01 §2 needs a finished RX-7 for T4 (20 h) and a Supra with a built 2JZ for T5. In 02 §4 the RX-7 finishes at 22.2 h, and players reach T5 with 1.1-2.7 hero cars; a Supra costs $90,000. 02 §8 admits milestones are not modeled | T4: RX-7 *running*, with a pipe design that beats its baseline. T5: **any** owned hero car hits one of three dyno targets. Add all four milestones to the simulator |
| B3 | **Diagnosis and bench work.** 01 §1-3 teaches them at L4-5 and needs them for the T1 milestone. 02 §2 opens them at L6/T2. 03 puts the scanner and folding bench in T1 | Simple diagnosis L4, small bench rebuilds L5, with cheap T1 tools. 02's $1,000, L6 row becomes *advanced* diagnosis |
| B4 | **Pipe builder timing.** 01: exhaust at L11/T2. 02: exhaust at L19/T3 with $12,000 of gear. 03 and 04 §10: welding and routing T3. 04 also holds blank kits until T4, yet 01's T3 milestone needs your own design | Own-car exhaust at L11: you draw it, Halfway Parts makes it for a fee. Boost piping, welder and customer pipe jobs at L19. **Blank designs are never locked** |
| B5 | **Two reputation systems.** 01 §4: 600 XP to L6, 300-1,600 an hour, quality 0.4-1.25, first-time bonus 1.5. 02 §1: 1,057 XP to L6, 10-34 a minute, quality 0.5-1.0, no first-time bonus | Use 02's formulas; only they were simulated. Replace 01 §4's numbers. Leave out the first-time bonus unless it passes the simulator |
| B6 | **Customer cars do not exist.** 05 §4 needs Ranger and Civic jobs in T1, S2000 and Supra in T2. M5 has only the RX-7. 02's five flip classes have no models. The brief forbids generic cars | Give every regular a bench or pallet version until their car ships. Before M6, flips are broken components and engines; afterwards, worn hero models. Never add invented cars |
| B7 | **Speed bonuses.** 03 §4 allows 60% off step time. 06 §3's impact gun is 83% quicker than a hand wrench, plus "Finish the rest". 02 models none and warns that every tier would arrive early | Tools may feel dramatically faster per bolt, but gear, skills and shortcuts together save **at most 25% of a job's listed minutes**. Simulate at 0% and 25% |
| B8 | **Superchargers.** The owner asked for them. 01 says CORE, 07 M4 says PLUS and lists them as cut 4 | One positive-displacement blower is CORE in M4. Centrifugal is PLUS. Remove from the cut list |

### Should-fix

| # | Conflict | Resolution |
|---|---|---|
| S1 | **Skills sell what is free.** 01 §5 Quick Hands, Ghost Route, Flow View, Smart Snap, Layout Slots, Architect, Matched Parts and Knock Watch repeat free features in 03 §2-3, 04 §5-7 and 06 §3-5. Penetrating Oil fixes snapped bolts, which 06 rules out | Free wins. Cut to 15 distinct skills, one point every third level (L3-45) |
| S2 | **Refunds.** 06 §11: full price until the game closes. 02 §6: window undefined, yet it delays XP and style bonus, so decorating would feel unrewarded | Full refund until the next job is paid or the game closes; 50% after. XP and style count then |
| S3 | **Loaner tools.** 00: no tools. 01: first job needs none. 02: loaner kit. 06: borrowed tools. 03: not listed | You *own* nothing. A permanent, unsellable loaner kit arrives with job one and covers Service. Add to 03 |
| S4 | **First job.** 01: filter and bulb on a car. 05 §11: Juno's brakes. 07 M1: a bench job, RX-7 display only | M1: fit a bulb to a headlight on the bench. Juno's brakes move to M2 |
| S5 | **Paint booth.** 01 rents at L6, 03 sells in T4, 02 sells at L42/T5 | Rent L6, buy L38, showroom jobs L42 |
| S6 | **Hoist and stand.** 01 L6-8, 02 L12 | Buy or rent L7; customer rebuild *jobs* L12 |
| S7 | **Places.** Salvage L4 (05) or L12 (01). Barns L10 CORE (05), L17 PLUS (02), L36 DREAM (01). Auction L15 (05) or L23 (01). Track L28 PLUS (05), after T5 DREAM (01), CORE (07). Meets L6 CORE (05), PLUS in M10 (07) | Follow section 4 |
| S8 | **Swaps and engines.** 04 allows only "E" swaps in T3, but 01 holds the LS and 1JZ until L32. SR20DET, 4A-GE and 4G63 arrive in T3, where every swap is "F" (T4) | LS V8 and 1JZ to L24; those three to L28 |
| S9 | **EJ257.** Bashir's job starts in T2; 01 unlocks it at L32 | Customer engines need only the job type. L32 governs *buying* one |
| S10 | **Tuning.** Laptop T3 (03), tuning T4 (01), Simple T3 and Expert T4 (04) | Simple L19, Expert L28 |
| S11 | **Pipe materials.** 06 §5: no power effect. 04 F2: friction and weld quality do. 01's Mandrel Bends skill adds power although skills "never" do | Material and weld look are cosmetic, plus price and heat clearance. Mandrel or crushed is a priced choice, not a skill |
| S12 | **Titanium and manifolds.** Titanium: skill gate L18 (01), TIG T4 (03), T5 (04). Manifolds: L24 or L32, both in 01 | Stainless L28, manifolds L32, titanium L42 |
| S13 | **Botched work is undefined.** Jobs pay by quality, but 04 blocks wrong order and 06 removes timing tests and assist penalties | Quality = condition of parts fitted + faults found + optional finishing steps |
| S14 | **Machine shop.** 02 sells one for $35,000; 03 has no such item | Define it as a bundle: press, measuring set, balancer. The boring machine is optional |
| S15 | **Photos.** 06: photo mode CORE, day-one picture. 07: M9, PLUS | Simple photo mode and the day-one picture in M1; the picture cannot be recreated later |
| S16 | **T1 space.** 03 holds one car; 02 promises a customer spot and a T1 flip | A plain driveway spot exists from the start |
| S17 | **Tools vs jobs.** Brake bleeder T2 but brake jobs L3; Mags's tires and alignment start in T2 but machines are T3 and T4 | T1 brakes means pads and discs. Mags starts in T3 |

### Minor

- **Names:** "Grand Opening" (01) and "Open Door Night" (05) are one finale; keep **Open Door Night**, any time in T5. Rename the skill "Regulars", which clashes with 05's characters. Junkyard, parts yard and salvage become **Second Wind Salvage**.
- **Grid:** 6 inches (03) or 10 cm (06). Use 6 inches and show feet and inches throughout.
- **Job card:** 06 deducts parts from a $180 job; in 02 customers pay for parts. Fix 06.
- **Rentals:** no place offers them. Add a page to Halfway Parts.

## 2. The owner's wishes

| Wish | Verdict |
|---|---|
| Start from nothing, build to full scale | Honored well |
| Tools, tool boxes, shelves, lights | Honored; the best-developed area |
| Everything fully customizable | Honored. **Weak:** hero-car paint, wheels and interior choices have no spec like 03 §3 |
| 1:1 cars | **At risk.** Stock Supra, clean Civic and 2008 Ranger models are not secured; shared underbody parts are not 1:1. Agree "close enough" with the owner now |
| The five named cars | Included, but Ranger and Civic are on 07's cut list. Postpone, never cut, without asking |
| Many popular 1:1 engines | **Weak.** 13 models are listed; only three have power data; D16, F20C and Ranger engines have no model |
| A *program* for kits on each car | **Missing as asked.** Exhausts wait about five hours, boost about eleven. Add **Kit Lab**: a free sandbox on the main menu from M4, any finished car and engine, no career effect |
| Supercharger kits | **Weak** until B8 |
| Exhaust and intercooler piping "however I want" | Honored once blank kits are unlocked (B4) |
| Realistic turbo power; mechanic-sim features | Honored; salvage, barns, auctions and track come late |
| "Just for me to have fun" | Sandbox only after T5 (02 §7). Offer it from the start |

## 3. Fun and bloat

**Protect**
1. Drag a pipe, watch horsepower move, then see the dyno draw over the last run.
2. Drawers that open and hold your actual tools, in your colors.
3. Expansion that never wrecks a layout, with lights coming up bay by bay.
4. The Outline Wall and Open Door Night.
5. Hold-and-sweep wrenching with "Finish the rest".

**Cut or postpone**
1. 40 skills: keep 15.
2. Eight regulars and 120 messages: launch with Dess, Juno and Teo, about 45 messages.
3. Catalog of 128: ship 60-70, with variety through color and finish.
4. Power outlets, cords and air lines: decorative only.
5. Seasons, weather and meet judging: postpone.
6. Auctions: postpone until salvage and barns are fun.
7. Free driving and laps: straight-line run first.
8. Weld leaks, wastegate creep and choke detail: Expert only, after the basic model is fun.

## 4. Canonical unlock table

Tier entry also needs its expansion cost (02 §2). "Build" is the 07 milestone.

| Level | Tier | Opens | Build |
|---|---|---|---|
| 1 | T1 | Service jobs, loaner kit, Halfway Parts, lights, shelves, all recoloring, photo mode | M1 |
| 2 | T1 | Hand tools, tool box | M1 |
| 3 | T1 | Brake and suspension jobs, jack, stands | M2 |
| 4 | T1 | Simple diagnosis, scanner, component flips | M5 |
| 5 | T1 | Folding bench, small rebuilds. *Gate: Dead on Arrival* | M5 |
| **6** | **T2** | **RX-7 shell**, bodywork, spray kit, booth rental, advanced diagnosis | M2-M5 |
| 7 | T2 | Hoist, stand, 13B | M3 |
| 10 | T2 | Dyno rental, first whole-car flips | M3-M6 |
| 11 | T2 | Exhaust builder, own cars, outside fabrication | M4 |
| 12 | T2 | Engine rebuild jobs, salvage yard. *Gate: First Start* | M5, M7 |
| **15** | **T3** | Two-post lift, lift jobs, easy swaps | M5-M6 |
| 17 | T3 | **Supra** with 2JZ, barn finds | M6-M7 |
| 19 | T3 | Welder, turbo and intercooler piping, customer pipe jobs, Simple tune, 12 psi | M4-M5 |
| 20 | T3 | Car meet (PLUS) | M10 |
| 22 | T3 | **Civic** with B16 | M8 |
| 23 | T3 | Supercharger, Chevy 350, auctions (PLUS) | M4-M7 |
| 24 | T3 | LS V8, both 1JZ. *Gate: My Pipes, My Power* | M6 |
| **28** | **T4** | Own dyno, dyno-tune jobs, Expert tune, E85, fabrication swaps, TIG and stainless, 25 psi, SR20DET, 4A-GE, 4G63, test track (PLUS) | M8, M10 |
| 30 | T4 | **S2000** | M8 |
| 32 | T4 | EJ257, FA20, custom manifolds | M8 |
| 35 | T4 | Machine shop, forged parts, full performance builds | M8 |
| 36 | T4 | **Ranger**, usually with the Chevy 350 | M9 |
| 38 | T4 | Own paint booth, collector flips. *Gate: Dyno Night, any hero car* | M8 |
| **42** | **T5** | Showroom and jobs, extreme swaps, titanium, supercharged LS, no design cap, Open Door Night | M9 |
| 47-50 | T5 | Legacy rewards (PLUS) | M9 |

Kit Lab and sandbox are never level-locked.
