# 09 Power Model Results

`prototypes/engine-power-concept/power_model_v2.py`: 4 s, 33 checks pass, **5 fail**. Nobody has played it. Every part value (exhausts, injectors, turbos, strength) is assumed, not sourced.

## Corrections to doc 04

|Doc|Problem when run|Use instead|
|-|-|-|
|F3, F6|Added without refitting, stock 2JZ-GTE falls to 306 hp, 13B to 244|Refit VE through the full model with stock parts fitted|
|F2 exhaust|"Stock loss" at the *current* flow makes extra boost free on a stock exhaust (427 hp vs 415)|Subtract stock loss at *stock* flow for that rpm|
|F2 density|Fixed gas density overstates high losses|`sqrt(P0^2+2*P0*drop)-P0`|
|F3 blowers|Turbo map gives a Roots blower up to 76%|Roots: fixed 60%. Centrifugal: map|
|F3 limit|PR ignored pipe and core loss|`(P0+boost+cold loss)/P0 <= PR_max`; bisect for boost|
|F4 boost curve|Higher setting raised boost *before* spool (3.2 to 7.9 psi at 3,000 rpm)|`min(boost_held, 12*(rpm/spool)^3)`; spool = rpm at 12 psi|
|F4 A/R|Small housing had no cost, so 0.4 always won|Back-pressure: `boost*(min(3,0.7+0.8*y^2)-1)`, `y=W/(W_max*(AR/0.63)^0.6)`|
|F5 Roots|Ignored hot air: 4.7 psi, should be 8.9|`14.7*(D*r*n/(0.5*L*VE)*T/T0-1)`, `n=0.97-600*sqrt(boost/10)/blower_rpm`; add relief valve|
|F6 core loss|5 psi cap rewards tiny cores (422 hp vs 398)|No cap; `0.5*(W/(3V))^2*(2/density)`; PR limit handles it|
|F7 timing|Knock benefit never tapered; best was about 6 degrees retard|Below zero: `+0.12*(1-exp(s/8))`; best is now near 3 degrees, +2%|
|F8 fuel|Torque floor 0.88: 6x300 cc still made 418 hp|Below phi 0.8: `0.92*phi/0.8`; now 346 hp|
|F8 units|Pump and injector used different fuel densities|0.74 kg/L gasoline, 0.785 E85|
|F9|84.2 wear could fail an 80-condition part in one pull|Stop-at-10 rule is mandatory code|

F5 creep, F7's base limit and F9's shape work as written.

**New pipe rules**
- Charge-pipe volume delays spool: `500*1.18*(V-10)/1000*0.816/(0.3*air_kg_s)` rpm, V = pipe litres + 0.45 x core.
- Pipe wider or narrower than its ports loses pressure (half the sharp-step loss).
- Non-turbo and blower exhausts lose breathing when gas is slow: `0.08*max(0,1-v/70)^2`, relative to stock, v in m/s.

## Results

**Stock, 93 octane:** all eight within 1 hp; S=0, phi>=1, U<=1. No knock on 91. Both turbo engines knock on 87. The GTE's torque peak drifts: 322 lb-ft at 3,300 vs 315 at 4,000.

**Held-out:** GE predicts the GTE at 313 hp / 309 lb-ft (real 320/315; `sim.py` 344/324). Assumed GTE parts swing it 289-338, so this is weak evidence.

**F20C, 12 psi**

|Turbo|Peak hp|lb-ft at 3,500|Boost at 8,500|
|-|-|-|-|
|Small|351, choked|259|9.7|
|Medium|399|221|12.0|
|Large|438|190|13.1|
|Huge|464|171|13.9|

**Safe boost, F20C Medium:** 87/91/93/100/E85 = 3.8/6.1/7.4/11.9/14.2 psi. CR 12/11/10/9/8 = 4.8/7.4/10.5/13.5/16.6. Core 0/4/8/16/28 L = 3.0/2.9/5.7/8.8/9.8.

**Fuel, 2JZ 22 psi:** 6x200/300/440/700/1000 cc = 232/346/442/452/452 hp.

**Wear per pull:** 13B at 12/16/22 psi = 0.2/1.8/26.2. Every damaging build warned before pull one.

**Pipe diameter: peak hp (average hp, 2,500 rpm up)**

|Inches|2|2.5|3|3.5|4|5|
|-|-|-|-|-|-|-|
|Charge, 2JZ 18 psi|427 (321)|429 (321)|429 (320)|429 (319)|429 (318)|429 (315)|
|Exhaust, F20C|229 (157)|248 (164)|256 (166)|259 (167)|260 (166)|256 (163)|
|Exhaust, 2JZ turbo|370 (285)|410 (310)|429 (321)|438 (327)|443 (329)|447 (332)|

A 5 in charge pipe reaches 12 psi 240 rpm later than a 2.5 in one.

**Ladders** (max safe on 93: RX-7 Large 13.1 psi, 340 hp, strength-limited; S2000 Medium 7.4 psi, 371 hp, knock-limited)

|Build|hp|lb-ft|Status|
|-|-|-|-|
|RX-7 stock, 10 psi|255|218|safe|
|+ 3 in exhaust, one cat|266|223|safe|
|+ 14 L intercooler|287|237|safe|
|Twins, 13 psi|310|264|safe|
|Large single, 15 psi, stock fuel|363|317|load 1.06, warns|
|Large 18 psi, E85, strong internals|391|328|safe|
|Huge 22 psi, 3.5 in exhaust|483|391|safe|
|Huge 30 psi|526|409|knocks, wear 4.4|
|S2000 stock|240|155|safe|
|Medium 8 psi, stock fuel|272|241|lean, wear 9.8|
|Medium 8 psi, 4x750 cc|374|242|creeps to 9.1, slight knock|
|Medium 16 psi, E85, CR 9, forged|396|294|safe|
|Large, same|436|300|safe|
|Ranger 4.0 stock|207|238|safe|
|Roots x1.2, no intercooler|225|252|slight knock|
|Roots x1.2, 8 L|235|260|safe|
|Roots x1.4, 8 L|260|288|safe|
|Centrifugal, 7 psi|253|259|safe|

## Remaining failures

1. **Turbo exhaust: widest still wins.** Mostly true in reality; gains shrink (4 to 5 in: +4 hp). Limit it with clearance, weight, price and noise.
2. **Straightest always wins** (12 bends cost under 2 hp). Clearance must force bends. Charge-pipe effects are small, so show spool rpm, not just hp.
3. **A 4 L core is no better than none** for safe boost. Reasonable (high pressure loss), but the kit builder must warn.
4. **Doc's claim that a Small turbo fades below 8 psi when set to 18 is false here:** it holds 10.9.
5. **Blower boost climbs past peak power** (3.7 to 9.8 psi) without a relief valve, because the prototype's VE falloff is invented. The relief valve hides this; it does not fix it.

**Changed after the first run:** assumed F20C injectors 350 to 370 cc (stock read 0.99 phi); stock tested every 50 rpm, not 100; two of my Small-turbo checks rewritten; wear check now applies the stop-at-10 rule; solver damping added after 7 of 648 extreme cases failed (now 0); blower relief valve; RX-7 Huge A/R 1.0 to 0.82.

## Grounded or game choice

- **Physics form:** air mass, compression heat, pipe friction, size-change loss, choke, blower heat, fuel mass, compressible exhaust.
- **Simplified shape, chosen constants:** compressor efficiency, spool, turbine back-pressure, creep, intercooler, rotor leakage, fill delay.
- **Game choice:** knock limit and timing taper, slow-gas penalty (exaggerated), wear, strength ratings, sequential-twin dip.

## Unverified

- No modified build was compared with a real dyno sheet.
- Huge on the 13B hits 22 psi only at 6,350 rpm, probably too late. Tune spool against real pulls.
- Not modelled: surge, E85's extra power and cooling, exhaust heat, porting.
- The exact "extensions off = `sim.py`" mode is not built or tested; the VE refit replaces it.
