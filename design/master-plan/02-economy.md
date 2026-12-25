# 02 Economy

Every number is an invented **tuning start**. The simulator ran; no person has played this. "Hours" means all play time, including decorating. Tags: CORE, PLUS, DREAM.

Run: `python3 prototypes/economy-concept/economy_sim.py` (about 1 second, same output every time, exit code 1 if a check fails).

**Rule of thumb:** reputation sets the pace, cash sets the flavor. Most players are waiting on their level, so spending on looks costs little progress.

## 1. Formulas (CORE)

| What | Formula |
|---|---|
| Job pay | `base × (1 + 0.02 × min(10, L − L_job)) × (0.5 + 0.5q) × (1 + style)` |
| Job XP | `minutes × xp_rate × (0.5 + 0.5q)` |
| XP to next level | `170 + 10L + 1.05L²` |
| Style bonus | `min(0.18, 0.05 × log10(1 + V / 200))` |
| Flip profit | `max(0, sale × roll × (0.85 + 0.15q) × (1 + style/3) − buy − parts)` |
| Own-car XP | `minutes × best open xp_rate × 0.9`, once per slot per car |
| Decorating XP | `3 min × best open xp_rate × 0.7`, once per item type |

`L` level; `L_job` level the job unlocks; `q` work quality, 0-1; `V` dollars of looks items owned; `roll` 0.90-1.10; `minutes` the job's expected time, never the clock.

- Style bonus: $2,000 of looks gives 5%, $20,000 gives 10%, $150,000 gives 14%.
- Total XP: L6 1,057 · L15 4,494 · L28 15,643 · L42 40,587 · L50 63,020.
- Customers pay for job parts, so **a job never needs money up front**.
- A finished job pays at least half. An unfinished one pays nothing and costs nothing.

## 2. Tuning table (CORE)

**Tiers**

| Tier | Level | Cost |
|---|---|---|
| T2 | 6 | $1,500 |
| T3 | 15 | $5,000 |
| T4 | 28 | $22,000 |
| T5 | 42 | $75,000 |

**Jobs and the tools that unlock them**

| Job | Level / tier | Tool to buy | Tool cost | Min | Base pay | XP/min |
|---|---|---|---|---|---|---|
| Service, bulbs, filters | 1 / T1 | Loaner kit | $0 | 5 | $240 | 10 |
| Brakes, suspension | 3 / T1 | Hand tools, jack | $600 | 8 | $460 | 12 |
| Simple diagnosis, small bench | 4 / T1 | Basic scanner, folding bench | $350 | 9 | $560 | 12 |
| Advanced diagnosis, rebuilds | 6 / T2 | Pro scanner, bench | $1,000 | 10 | $800 | 14 |
| Engine rebuild | 12 / T2 | Hoist, engine stand | $3,000 | 14 | $1,450 | 16 |
| Lift work, swaps | 15 / T3 | Two-post lift | $6,000 | 20 | $3,000 | 19 |
| Turbo, exhaust piping | 19 / T3 | Welder, pipe bench | $12,000 | 16 | $2,900 | 22 |
| Dyno tune | 28 / T4 | Own dyno | $20,000 | 24 | $6,600 | 26 |
| Full performance build | 35 / T4 | Machine shop bundle: press, measuring set, balancer | $35,000 | 32 | $11,000 | 30 |
| Showroom restoration | 42 / T5 | Paint booth (sold from L38) | $65,000 | 40 | $18,000 | 34 |

Before owning a dyno, hoist or paint booth, rent one for your own car: $50-$400 a use.

**Flips** (small ones CORE, barn finds and auctions PLUS)

| Car | Level / tier | Buy + parts | Usual sale | Min | XP/min |
|---|---|---|---|---|---|
| Runabout | 4 / T1 | $1,000 | $2,000 | 18 | 10 |
| Used daily | 10 / T2 | $3,500 | $6,400 | 28 | 12 |
| Barn find | 17 / T3 | $13,500 | $20,000 | 38 | 15 |
| Sports car | 28 / T4 | $41,000 | $56,500 | 50 | 20 |
| Collector car | 38 / T4 | $93,000 | $118,500 | 62 | 24 |

**Hero cars**, full build including a tasteful power upgrade. Order and levels follow `01-progression.md`.

| RX-7 (L6) | Supra (L17) | Civic (L22) | S2000 (L30) | Ranger (L36) |
|---|---|---|---|---|
| $26,000 | $60,000 | $28,000 | $46,000 | $34,000 |

Split each: shell 10%, body and paint 20%, engine 30%, driveline and chassis 20%, interior 10%, power kit 10%. The RX-7 shell is given, so move its share to paint. The sim charges 24 equal parts of 8 minutes each.

## 3. Price bands (CORE)

| Category | Budget | Mid | Premium |
|---|---|---|---|
| Lights | $25-80 | $100-400 | $600-2,500 |
| Tool boxes | $60-250 | $400-1,500 | $3,000-12,000 |
| Shelves, cabinets, benches | $40-150 | $200-900 | $1,500-6,000 |
| Floor or wall finish, per bay | $80-300 | $500-1,500 | $2,500-8,000 |
| Decor, signs, furniture | $15-100 | $150-800 | $1,000-10,000 |
| Service parts | $10-80 | $80-250 | $250-600 |
| Bolt-on performance parts | $100-400 | $500-1,800 | $2,000-6,000 |
| Turbo or supercharger | $600 | $1,500 | $4,500 |
| Complete running engine | $1,200 | $4,500 | $15,000 |
| Pipe, per foot + per bend | $8 + $10 | $18 + $20 | $60 + $60 (titanium) |

Recoloring and moving are always free. Used parts cost 40-70% of new.

## 4. Simulation results (second run: milestones, new car order, simple diagnosis)

40 fixed seeds per player; median hours to reach each tier.

| Player | T2 | T3 | T4 | T5 | T5 range | L50 |
|---|---|---|---|---|---|---|
| Target | 2 | 8 | 20 | 40 | | |
| **Typical** | 2.1 | 7.8 | 19.4 | 39.0 | 37.4-40.2 | 52.5 |
| **Job grinder** | 1.9 | 6.2 | 16.3 | 33.3 | 32.7-34.0 | 46.2 |
| **Car flipper** | 2.0 | 7.2 | 20.3 | 42.0 | 40.5-43.4 | 57.6 |
| **Decorator** | 2.1 | 9.2 | 23.2 | 47.8 | 45.5-49.3 | 64.0 |
| Clumsy and 30% slower | 3.0 | 12.6 | 31.8 | 65.6 | 63.4-67.8 | 90.5 |

- Slowest against fastest at T5: **1.43x**. Every run reached T5.
- At T5 the typical player has earned $302,000, spent $38,000 on looks and built 1.8 hero cars; the decorator spent $143,000 on looks.
- The typical player finishes the RX-7 at 21.0 h, the Supra at 43.0 h and the Civic at 52.0 h.
- **Failed first:** with T3 at $7,500, the decorator reached T3 1.67x slower than the fastest. Dropping it to $5,000 gives 1.46x. The limit is 1.5x, so this is tight.
- **Speed bonuses:** if gear, skills and shortcuts save 25% of job time, the typical T5 falls to 35.7 h. 25% is the cap.
- Pay cuts or an easier XP curve break the 1.5x limit (first-run test), so change them carefully.

## 5. Can you get stuck? No, by these rules (CORE)

1. The service job needs only the loaner kit and $0, and pays $120 or more even when botched.
2. The loaner kit, and the last copy of a job tool, cannot be sold. Tools can only be traded up.
3. One bay or driveway spot is always kept for customer work, so projects cannot block income.
4. No rent, wages, loans, fines or decay.
5. A finished flip never sells below its cost. An abandoned flip can be sold back for the price paid.

The sim checked all 128,000 mixes of level, tier and owned tools: a free, paying job was open in each. At $0 with earlier tools kept, the next job tool took at most 3.7 hours to earn (paint booth, T5). Rules 2, 3 and abandoned flips are design rules the sim does not exercise.

## 6. Exploits and fixes (CORE)

| Exploit | Fix |
|---|---|
| Buy, place, refund, repeat for XP | One XP award per item type, given only after its refund window closes |
| Decorate, collect the style bonus, refund | Refundable items do not count toward `V` |
| Buy and sell for profit | Used items sell for 50% |
| Rush jobs for half pay | All required steps must be finished before payment |
| Strip a customer's car | Customer parts are tagged and must be returned |
| Remove and refit own-car parts for XP | Each slot pays once per car |
| Strip a flip, then sell the shell | Sale price and the cost floor count only fitted parts |
| Flip one model forever | Each repeat sells 8% lower, down to 24%; every other sale restores 8%. Never below cost |
| Reload for a better sale roll | Roll is fixed when the car is bought |
| Farm easy jobs at high level | Pay growth stops at +20%; better jobs pay more per minute |

## 7. Endgame money sinks

At T5, perfect restoration work earns about $27,000 an hour before bonuses. Finishing all five hero cars costs $194,000 in total.

| Sink | Cost | Tag |
|---|---|---|
| Remaining hero cars | $28,000-60,000 | CORE |
| Second full setup for a hero car | $15,000-60,000 | PLUS |
| Engine wall, per restored display engine | $4,000-25,000 | PLUS |
| Premium themes: floor, walls, lighting | $20,000-80,000 | CORE |
| Turntable, car elevator, mezzanine | $40,000-150,000 | PLUS |
| One-off pieces: neon, titanium kits, custom machines | $5,000-50,000 | PLUS |
| Second building or outdoor paddock | $250,000+ | DREAM |

All sinks are optional and permanent. **Sandbox (CORE):** a separate save with everything free, offered from the first launch.

## 8. After the first playtests

Log real minutes per job, share of time by activity, and cash on hand at each tier. Then change numbers in this order: job minutes, XP curve, pay, tier costs. If players reach the level but wait on cash for more than about 2 hours in a tier, cut that tier's tool prices first.

**Refunds:** full price until the next job is paid or the game closes, then 50%. XP and style bonus count from that moment.

**Not modeled:** quality or first-time XP bonuses above 1.0, repeat-flip discounts, resale, rentals, idle time. Treat "Min" as the time with typical gear for that level. Large speed bonuses on top would make every tier arrive early.
