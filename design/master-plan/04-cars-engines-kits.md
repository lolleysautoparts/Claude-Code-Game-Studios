# 04 Cars, Engines, Kit Builder, Dyno

> **Section 6 formulas were later run and several were wrong.** Use `09-power-model-results.md` and `prototypes/engine-power-concept/power_model_v2.py` wherever they differ.

Numbers are **unplayed tuning starts** unless credited to the prototype. Real-car facts are general knowledge needing a source check. Everything is CORE unless tagged PLUS or DREAM.

## 1. Car slot tree (89 slots)

|Group|Slots|No.|
|-|-|-|
|Body|shell, hood, rear closure, roof, doors L/R, bumpers F/R, fenders L/R, grille, skirts, aero|13|
|Glass, lights|windshield, rear glass, side set, headlights L/R, tail lights L/R, markers|8|
|Interior|dash, gauges, steering wheel, seats L/R, carpet, door cards, cage|8|
|Engine|block, crank, bearings, rods, pistons, rings, head gasket, head, cams, valves, timing drive, oil pump, oil pan, water pump, front cover, flywheel|16|
|Air, boost|intake, throttle, intake manifold, exhaust manifold, turbo/blower A, turbo B, wastegate, blow-off valve, intercooler, cold pipes|10|
|Fuel, electrical|injectors, rail, pump, tank, ignition, ECU, harness, alternator|8|
|Cooling|radiator, fans, oil cooler|3|
|Exhaust|downpipe, midpipe/cat, muffler, tips|4|
|Driveline|mounts, clutch, transmission, driveshaft, differential, axles|6|
|Suspension|subframes F/R, arms F/R, springs/dampers F/R, steering rack, sway bars|8|
|Brakes, wheels|brakes F/R, hydraulics, wheels, tires|5|

Each slot stores accepted tags, parent, blockers, fasteners, tool and tier. Cars disable, rename or add slots through data.

|Car|Layout|Stock engine|Differences|
|-|-|-|-|
|FD RX-7|Unibody, front-mid, rear drive|13B-REW|Rotary slots, sequential twins, pop-up lights, tight bay|
|MK4 Supra|Unibody, rear drive|2JZ-GE/GTE|Long bay, GTE sequential twins, targa option|
|Civic hatch|Unibody, transverse, **front drive**|D16, or B16B (EK9)|Transaxle; no driveshaft or rear differential|
|2008 Ranger|**Body on frame**|2.3 I4/4.0 V6|Cab, bed, frame separate; leaf-sprung solid rear axle|
|S2000 AP1|Open body, front-mid, rear drive|F20C|Soft top; 8,800 rpm; high compression limits boost|

**13B:** housings, eccentric shaft, rotors, **apex/side/corner seals** and side irons replace block, crank, pistons, rings and head. Rods, cams and valves are disabled. Compression is tested per rotor face. Seals take double knock wear. Removing oil metering requires premixed fuel (PLUS).

**Sequential twins:** turbo A works alone below 4,500 rpm, then both, with a 2 psi dip across 400 rpm. Bad vacuum lines leave turbo B asleep: a signature diagnosis job. Single-turbo conversion removes the system.

## 2. Condition and repair

- Good 80-100, Worn 50-79, Poor 20-49, Critical 1-19, Failed 0. Inspection reveals it.
- Workbench restores to 80, machine shop 95, new 100. Repairs always succeed; parts are never destroyed.
- Gaskets, belts, fluids and filters are replaced only.
- Rust and paint never affect power.

**F1:** `f_c = min(1, 0.85 + 0.1875*C/100)`, multiplies volumetric efficiency (VE).

|Symbol|Type|Range|Meaning|
|-|-|-|-|
|C|float|0-100|mean condition: seals, head, valves|
|f_c|float|0.85-1|minimum C=0; maximum C>=80|

C=40 gives 0.925. A Failed part also caps rpm at 3,000, so the car still moves.

## 3. Engine stand flow

1. **Remove:** drain, disconnect, support transmission, free mounts, hoist.
2. **Tear down:** rotate on stand; blocked parts highlight their blocker; parts go to labeled trays.
3. **Inspect:** clean, measure, repair, machine, or choose forged parts and compression.
4. **Assemble:** reverse order, hold to torque. Wrong order is blocked, never punished.
5. **Install:** oil, timing, hoist, connections, first start. Stand test-run PLUS.

"Assemble group" skips repetition after one hand build.

## 4. Engine swaps

Seven checks: mounts, transmission/bellhousing, driveshaft/axles, wiring/ECU, cooling, fuel, clearance (hood, firewall, steering, subframe). Each shows green, amber or red and names its fix.

**S** stock; **E** easy, kit parts, T3; **F** fabrication, T4; **X** extreme, T5. *Game difficulty, not verified fitment.*

|Model|RX-7|Supra|Civic|Ranger|S2000|
|-|-|-|-|-|-|
|2JZ-GTE|F|S/E|X|F|F|
|1JZ VVTi, bare|F|E|X|F|F|
|1JZ, internals|F|E|X|F|F|
|13B-REW|S|F|X|F|F|
|LS V8|E|F|X|F|F|
|LS, supercharged|F|F|X|F|X|
|Chevy 350|F|F|X|E|X|
|EJ257|X|F|X|F|X|
|FA20|F|F|X|F|F|
|B16|X|X|S/E|X|X|
|SR20DET|F|F|X|F|F|
|4A-GE|F|F|F|F|F|
|4G63|F|F|F|F|F|

Labor multipliers: E 1, F 2, X 4. Only 13B-REW, 2JZ-GTE and B16B have prototype power data; others need sourcing.

## 5. Kit builder

1. **Start:** car, engine, then turbo, twin, positive-displacement or centrifugal blower; template or blank.
2. **Place:** compressor, manifold, intercooler, wastegate, blow-off valve. Ports snap.
3. **Route:** connect ports; drag, add or delete points; 15-degree snap. Auto-route drafts an editable path.
4. **Shape:** diameter 1.5-5 in per segment, automatic reducers, bend radius at least 1.5 diameters.
5. **Material:** aluminum (cold side), mild steel, stainless, titanium. Sets price, weight, color, sound, friction.
6. **Clearance:** green 15+ mm, amber 5-14, red under 5. Hot pipes need 40 mm from paint, hoses and wires; wrapped, 15. Red blocks installing, not saving.
7. **Join:** welds, V-bands or cold-side couplers (rated 25 psi). Trace seams for quality `Q`; auto-weld gives 0.9.
8. **Control:** gate, spring, boost controller. No blow-off valve means flutter and 1 turbo wear per pull.
9. **Preview:** power, pressure loss, spool, cost, warnings, versus last version.
10. **Save:** name, color, badge, version. Designing is free; fabrication costs cash.

**Saved data:** kit, car, engine and hardware ids; per pipe, ports, points, diameters, radii, material, joints. Moving a kit to another car re-snaps ports and rechecks clearance.

PLUS: blueprint posters. DREAM: compound turbos, anti-lag.

## 6. Power-model extensions

Base: `sim.py`, rewritten in C++. Extensions off must reproduce it (ADR-0001's 1 hp check). Solve boost, air, heat, fuel, knock and strength at each rpm, repeating until stable. W is lb/min; boost is gauge psi.

### F2 Pipes
The prototype gives stock engines zero exhaust loss, so custom exhausts can only lose power. Fix: charge the difference from stock.

`p_drop = (f*len/d + 0.3*(sum(angle/90*k_b)+N_dev))*0.5*rho*v^2`
`p_net = p_drop(custom) - p_drop(stock)`, replaces `exdrop`
`W_comp = W/(1 - min(0.15, sum(0.02*(1-Q))))`

|Symbol|Type|Range|Meaning|
|-|-|-|-|
|f|float|0.019-0.022|material friction|
|len, d|float|0-9, 0.038-0.127|metres|
|angle, k_b|float|0-180, 1-1.8|bend; mandrel 1, crushed 1.8|
|N_dev|float|0-8|cat 3, straight-through muffler 1, chambered 4|
|rho, v|float|>0|gas kg/m3, m/s|
|Q|float|0-1|joint quality|
|p_net|float|>= -p_drop(stock)|Pa; negative is gain|
|W_comp|float|W to 1.18W|compressor flow including leaks|

p_net has no maximum: floor torque at zero and warn. Example (prototype 2JZ, 18 psi): 1.90 to 0.76 psi is about -1.14 net. Four Q=0.5 joints turn 40 lb/min into 41.7.

### F3 Compressor choke
`x = W_comp/W_max`; `eta_c = clamp(0.76-1.5*(x-0.65)^2, 0.50, 0.76)`
`boost` = highest value up to `boost_held` with x<=1 and pressure ratio<=PR_max

|Symbol|Type|Range|Meaning|
|-|-|-|-|
|W_max|float|25-120|choke flow, active turbos|
|PR_max|float|2-3.8|pressure ratio limit|
|boost_held|float|0-40|from F5|
|eta_c|float|0.50-0.76|replaces 0.72; best x=0.65|
|boost|float|0-boost_held|delivered|

If x>1 at zero boost, show "turbo too small". Example: the prototype F20C needs 37 lb/min at 8 psi and 50 at 18, so a 36 lb/min turbo set to 18 fades below 8 at high rpm.

### F4 Spool
`spool = clamp(3000*((W_max/L)/15)^0.6*(AR/0.63)^0.4*k_brg, 1800, 7000)`

|Symbol|Type|Range|Meaning|
|-|-|-|-|
|L|float|1.3-7|litres per 2 revs|
|AR|float|0.4-1.3|turbine housing|
|k_brg|float|0.92-1|ball bearing 0.92|
|spool|float|1800-7000|rpm, clamped|

On 2.0 L, AR 0.63: Small (36) 3,350; Medium (48) 3,980; Large (65) 4,770; Huge (90) 5,800.

### F5 Wastegate and blowers
`p_t = max(p_spring, p_set)`; `boost_held = min(40, p_t + creep)`
`creep = clamp(10*(1 - p_t/p_cap - 0.55*(d_g/38)^2*40/W), 0, 8)`
Positive displacement: `boost = clamp(14.7*(0.9*D*r/(0.5*L*VE)-1), 0, 20)`
Centrifugal: `boost = p_red*(rpm/redline)^2`

|Symbol|Type|Range|Meaning|
|-|-|-|-|
|p_spring, p_set|float|3-25, 0-40|psi|
|p_cap|float|14.7-41.2|14.7*(PR_max-1)|
|d_g|float|32-66|gate mm|
|W|float|5-120|peak air|
|boost_held|float|3-40|lowest spring to highest setting|
|D, r|float|0.5-3, 1-3|blower L/rev, drive ratio|
|VE|float|0.7-1.2|fitted|
|p_red|float|0-20|psi at redline|
|blower boost|float|0-20|slow/small to fast/large|

8 psi, PR_max 2.8, 38 mm, 37 lb/min: 1.0 psi creep. D 1.7, r 1.4, L 4, VE 0.8: 5.0 psi. Centrifugal 10 psi at half redline: 2.5. Blowers obey F3 and keep the prototype's drive loss.

### F6 Intercooler
`ic = min(0.85, k_pos*(1-exp(-3.9*V/W)))`
`p_core = min(5, 0.5*(W/(3*V))^2)`, added to cold loss

|Symbol|Type|Range|Meaning|
|-|-|-|-|
|V|float|3-30|core litres|
|W|float|5-120|air|
|k_pos|float|0.8-1|top mount 0.8, front 1|
|ic|float|0.07-0.85|lowest: small core, high air|
|p_core|float|0.002-5|psi|

Uncapped, p_core reaches 89 psi, hence the proposed cap plus warning; alternative: refuse undersized cores. 14.2 L front, 40 lb/min: 0.75, 0.44 psi.

### F7 Knock and timing
`K = (T/T0)*(P/P0)^0.28*(CR/9)^0.45` (prototype)
`K_lim = 1.30 + 0.012*(AKI-91) - 0.015*s - 0.5*(1-phi_c)`
`S = clamp((K-K_lim)/0.10, 0, 3)`; torque factor `f_s = 1+0.004*s-0.0008*s^2`

|Symbol|Type|Range|Meaning|
|-|-|-|-|
|T/T0, P/P0|float|1-1.6, 1-4|absolute charge ratios|
|CR|float|7.5-13|compression|
|AKI|float|87-108|octane; E85 counts 105|
|s|float|-15 to 8|timing degrees; negative safer|
|phi_c|float|0.7-1|from F8|
|K_lim|float|0.98-1.73|87/+8/lean to 108/-15/full|
|S|float|0-3|0 is safe|
|f_s|float|0.76-1.005|lowest -15, highest +2.5|

Prototype 2JZ, 18 psi: K=1.35. On 93, K_lim=1.324, S=0.26. Two degrees retard: K_lim=1.354, S=0, costing 1.1% torque.

### F8 Fuel
`need = 60*W/AFR`; `cap = min(n*cc*0.85/10.5, 1.65*Q_p*(1-0.015*boost))`
`phi = cap/need`; `phi_c = clamp(phi,0.7,1)`; torque factor `1-0.4*(1-phi_c)`

|Symbol|Type|Range|Meaning|
|-|-|-|-|
|AFR|float|8.2-12.8|E85 8.2, boosted 11.8, non-turbo 12.8|
|n, cc|int, float|4-16, 200-2000|injectors, cc/min|
|Q_p|float|90-900|pump L/h|
|need, cap|float|>0|lb/h|
|phi|float|>0, unbounded|below 1 lean; skip if W<1|
|torque factor|float|0.88-1|lowest when phi<=0.7|

41 lb/min needs 208 lb/h; six 440 cc injectors supply 214. E85 needs 300: phi 0.71, upgrade required.

### F9 Strength and wear
`U = min(2, max(Tq/Tq_r,(rpm/rpm_r)^2)*(1+0.25*S))`
`wear = 0.2 + 60*max(0,U-1)^2 + 4*k_s*S`, condition points per pull at worst rpm

|Symbol|Type|Range|Meaning|
|-|-|-|-|
|Tq, Tq_r|float|0-1500, 100-1500|torque, rating, lb-ft|
|rpm, rpm_r|float|0-11000, 5000-12000|speed, rating|
|k_s|float|0-2|knock-exposed 1, apex seals 2, others 0|
|U|float|0-2|load share|
|wear|float|0.2-84.2|safe build to U=2, S=3 seals|

Stock ratings: 13B 300, 2JZ-GTE 550, F20C 260, D16 180, B16 180, Ranger 4.0 340; forged x1.6. Drivetrain parts have their own. 13B, 261 lb-ft, 91 octane, K=1.33: S 0.3, U 0.94, seal wear 2.6.

**Soft failure, never random:**
1. Setup names the weak part and expected wear; over the limit needs "Run anyway".
2. A pull stops when a part first reaches 10, with smoke and noise.
3. Only another confirmed pull can fail it. It stays rebuildable; neighbors are unharmed.

## 7. Tuning modes

- **Simple:** pick fuel and Mild (85% of safe boost), Street (95%) or Max Safe (100%). Solver finds highest boost with S=0, phi>=1, U<=1 and names the bottleneck.
- **Expert:** boost by rpm, timing, mixture, rev limit, switch point; limits drawn on graph. Free "Return to safe tune".

Target: Expert's safe gain stays within 5%.

## 8. Dyno

Strap, connect fan and exhaust hose, check warnings, pull, compare, print.

Graph wheel/crank hp and torque, with boost, mixture, knock margin, charge temperature, fuel and turbo flow toggles. Overlay five labeled runs; pin printouts on the wall. Results repeat exactly; heat soak PLUS.

`wheel_hp = crank_hp*(1-loss)`

|Symbol|Type|Range|Meaning|
|-|-|-|-|
|crank_hp|float|0-1500|model output|
|loss|float|0.12-0.17|front drive 0.12, rear 0.15, solid axle 0.17|
|wheel_hp|float|0-1320|maximum front drive|

400 rear-drive gives 340.

## 9. Exhaust sound

`dB = clamp(95+10*log10(hp/200)+12*log10(d/2.5)-M-4*t-3*cats, 60, 125)`

|Symbol|Type|Range|Meaning|
|-|-|-|-|
|hp, d|float|50-1500, 1.5-5|crank hp, inches|
|M|float|0-18|open 0, straight 8, chambered 14, stock 18|
|t, cats|int|0-1, 0-2|turbo, cats|
|dB|float|60-107|clamped quiet to 1500 hp, 5 in, open|

400 hp, 3 in, straight, turbo, one cat: 84. Pulses per rev set pitch: four-cylinder 2, 13B 2, six 3, V8 4. Material changes brightness. Add spool, blow-off and whine layers; ported-rotary idle PLUS.

## 10. Tier gates

|Tier|Unlocks|
|-|-|
|T1|Inspection, bolt-ons, brakes, panels|
|T2|Hoist, stand, stock rebuilds, rented dyno, own-car exhaust design (made by the parts shop for a fee)|
|T3|E swaps, blank and template kits, welding, turbo and supercharger, Simple tune, 12 psi|
|T4|Own dyno, F swaps, forged parts, stainless, Expert, E85, 25 psi|
|T5|X swaps, titanium, huge turbos, no design cap|

Blank designs are never locked. Kit Lab ignores every gate.

Tier and reputation unlock; cash buys. Stock boost is never capped.

## 11. Acceptance checks

- Extensions off: within 1 hp of prototype (not yet tested).
- Stock engines on recommended fuel: S=0, phi>=1, U<=1.
- Stock exhaust: zero net loss; wider adds power.
- Bigger turbo: later boost, more peak air.
- Max Safe: 0.2 wear per pull.
- Saved kits reload with identical points and power.
