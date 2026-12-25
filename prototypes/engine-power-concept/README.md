<!-- PROTOTYPE - NOT FOR PRODUCTION -->
# Engine power model (concept prototype)

**Question:** can one simple model give believable power for stock, turbo, supercharged and re-piped engines?
**Status:** the math works; nobody has played it. Verdict: NOT ASSESSED.
**Run:** `python3 prototypes/engine-power-concept/sim.py`

Rewrite this for Unreal; do not import it. Put `engines.json`'s values in a data table.

**Newer version:** `power_model_v2.py` adds turbo flow, spool, fuel, knock and strength limits (33 checks pass, 5 fail). See `design/master-plan/09-power-model-results.md`.

## How it works
1. Air per minute = displacement x rpm/2 x volumetric efficiency (VE) x charge density. VE is fitted per engine from its factory peak power and torque.
2. Boost raises density. Compressing heats the air (turbo 72% efficient, supercharger 60%); an intercooler removes 70% of that heat.
3. Torque = air x heat per kg x efficiency (from compression ratio) - friction - exhaust back-pressure. A supercharger also takes its drive power from the crank.
4. Pipe loss = friction along the length + 0.3 dynamic heads per 90-degree bend, so diameter, length and bends all change power.
5. Turbo boost builds with rpm squared up to a `spool` rpm: a bigger turbo has a higher one.

## Results (crank hp)
| Check | Result |
|---|---|
| Stock engines | Within 1 hp of factory. This is a fit, not proof. |
| Held-out test: 2JZ-GE given 8.5:1 and 11 psi, vs the real 2JZ-GTE | 344 hp / 324 lb-ft vs 320 / 315 (about 7% high) |
| hp per lb/min of air | 9.1-10.4. The efficiency constant (0.82) was tuned toward Garrett's published 9.5-10.5. |
| Direction checks | More boost, wider exhaust and fewer bends always add power |

| Build | hp |
|---|---|
| F20C stock / 8 psi turbo / same, no intercooler / 8 psi supercharger | 240 / 364 / 314 / 332 |
| D16Y8 8 psi turbo | 192 |
| Ranger 4.0, 6 psi supercharger | 265 |
| 2JZ-GTE 18 psi: narrow bent pipes / wide straight pipes | 351 / 399 |

## Not done
- Turbo airflow limits and compressor maps: a small turbo currently makes big-turbo power up top.
- Knock and damage: `knock` is only a relative number, with no tested limit.
- Fuel limits (injectors, pump), ignition timing, octane, gearing and tire grip.
- The two stock boost figures are assumptions. Redlines, the 13B's and D16Y8's figures and the 2JZ-GE's rpm points and compression need a second source (sources disagree: 10.0 or 10.5).

## Sources
[2008 Ranger](https://www.ford-trucks.com/specs/2008-2/2008-ranger-specifications/) ·
[2JZ](https://www.speedwaymotors.com/the-toolbox/2jz-engine-specs-gte-vs-ge-what-cars-have-a-2jz-engine/145774) ·
[F20C](https://en.wikipedia.org/wiki/Honda_F20C_engine) ·
[Honda D/B](https://honda-tech.com/forums/honda-crx-ef-civic-1988-1991-3/honda-d-series-engine-2409260/page3/) ·
[B-series](https://www.cartechbooks.com/techtips/introductiontohondabseriesengines) ·
[13B](https://www.drifted.com/13b-engine/) ·
[Garrett airflow](https://www.garrettmotion.com/knowledge-center-category/racing-and-performance/how-to-select-a-turbo-part-2-understanding-calculations-to-turbo-any-engine/)
