#!/usr/bin/env python3
# PROTOTYPE - NOT FOR PRODUCTION
"""Dream Garage economy simulator. Standard library only, fixed seeds, same output every run.
Every number in the TUNING block is an invented tuning start. Durations are guesses, not playtests.
Run: python3 economy_sim.py   (exit code 1 if a check fails)"""
import math, random, statistics as st, sys

# ---------------------------------------------------------------- TUNING
START_CASH = 500
TIERS = {2: (6, 1_500), 3: (15, 5_000), 4: (28, 22_000), 5: (42, 75_000)}  # level, cost
TARGET_H = {2: 2, 3: 8, 4: 20, 5: 40}
# id: (name, level, tier, tool, tool cost, minutes, base pay, xp per minute)
JOBS = {
 1: ("Service, bulbs, filters",    1, 1, "Loaner kit",               0,  5,    240, 10),
 2: ("Brakes and suspension",       3, 1, "Hand tools + jack",      600,  8,    460, 12),
 3: ("Simple diagnosis, small bench", 4, 1, "Basic scanner + folding bench", 350, 9, 560, 12),
 4: ("Advanced diagnosis, rebuilds", 6, 2, "Pro scanner + bench", 1_000, 10,    800, 14),
 5: ("Engine rebuild",             12, 2, "Hoist + engine stand", 3_000, 14,  1_450, 16),
 6: ("Lift work and swaps",        15, 3, "Two-post lift",        6_000, 20,  3_000, 19),
 7: ("Turbo and exhaust piping",   19, 3, "Welder + pipe bench", 12_000, 16,  2_900, 22),
 8: ("Dyno tune",                  28, 4, "Own dyno",            20_000, 24,  6_600, 26),
 9: ("Full performance build",     35, 4, "Engine machine shop", 35_000, 32, 11_000, 30),
 10: ("Showroom restoration",      42, 5, "Paint booth",         65_000, 40, 18_000, 34),
}
# name, level, tier, buy, parts, expected sale, minutes, xp per minute
FLIPS = [
 ("Runabout",       4, 1,    700,    300,   2_000, 18, 10),
 ("Used daily",    10, 2,  2_500,  1_000,   6_400, 28, 12),
 ("Barn find",     17, 3,  9_000,  4_500,  20_000, 38, 15),
 ("Sports car",    28, 4, 28_000, 13_000,  56_500, 50, 20),
 ("Collector car", 38, 4, 65_000, 28_000, 118_500, 62, 24),
]
FLIP_LOW, FLIP_HIGH = 0.90, 1.10   # sale roll around expected
# name, build cost, level the shell appears (order from design/master-plan/README.md)
HERO = [("RX-7", 26_000, 6), ("Supra", 60_000, 17), ("Civic", 28_000, 22), ("S2000", 46_000, 30), ("Ranger", 34_000, 36)]
# milestone gates: own-car stages (of 24 per car) finished before the tier can be bought
MILESTONE = {3: 6, 4: 10, 5: 14}   # First Start; My Pipes, My Power; Dyno Night (any hero car)
SPEED = 0.0    # job time saved at level 50 by gear, skills and shortcuts (cap .25), growing with level
HERO_CHUNKS, HERO_MIN, HERO_XP = 24, 8, 0.9   # purchases per car, minutes each, share of job XP rate
LOOKS_MIN, LOOKS_ITEMS, CATALOG, LOOKS_XP = 12, 4, 240, 0.7  # XP only for first copy of an item
def xp_next(L):  return round(170 + 10 * L + 1.05 * L * L)
def pay_growth(L, need): return 1 + 0.02 * min(10, L - need)
def quality_pay(q): return 0.5 + 0.5 * q            # a botched job still pays half
def style_bonus(spent): return min(0.18, 0.05 * math.log10(1 + spent / 200))

# ---------------------------------------------------------------- PLAYERS
# time: share of play on jobs/flips/own car/looks. money: progress/own car/looks.
STYLES = {
 "typical":     dict(time=(.45, .12, .23, .20), money=(.62, .24, .14), q=(.75, 1.0), slow=1.0),
 "job grinder": dict(time=(.80, .00, .12, .08), money=(.75, .18, .07), q=(.80, 1.0), slow=1.0),
 "car flipper": dict(time=(.15, .60, .15, .10), money=(.72, .20, .08), q=(.75, 1.0), slow=1.0),
 "decorator":   dict(time=(.45, .08, .15, .32), money=(.50, .08, .42), q=(.75, 1.0), slow=1.0),
}
STRESS = {
 "speedrunner": dict(time=(1., .00, .00, .00), money=(1., .00, .00), q=(1.0, 1.0), slow=1.0),
 "flips only":  dict(time=(.00, 1., .00, .00), money=(1., .00, .00), q=(1.0, 1.0), slow=1.0),
 "clumsy slow": dict(time=(.45, .12, .23, .20), money=(.62, .24, .14), q=(.10, .60), slow=1.3),
 # spends every dollar on looks for 10 hours, then plays like "typical"
 "spree then ok": dict(time=(.45, .12, .23, .20), money=(.62, .24, .14), q=(.75, 1.0), slow=1.0, spree_h=10),
}

def open_jobs(L, tier, tools):
    return [j for j, d in JOBS.items() if L >= d[1] and tier >= d[2] and j in tools]

def run(style, seed=1, limit_h=200, hero=HERO, speed=None, gates=True):
    speed = SPEED if speed is None else speed
    rnd = random.Random(seed)
    shares, split = style["time"], style["money"]
    fund = [START_CASH, 0.0, 0.0]           # progress, own car, looks; cash = sum
    L, xp, tier, minutes = 1, 0.0, 1, 0.0
    tools, spent_time = {1}, [0.0] * 4
    looks = 0.0; placed = 0; chunks = 0; tools_cost = tier_cost = 0
    income = [0.0, 0.0]; reach = {}; levels = {1: 0.0}; car_done = []; min_cash = START_CASH
    snaps = {}; waits = {"level": 0.0, "cash": 0.0, "gate": 0.0}
    def earn(net):
        if net < 0:                         # a loss comes out of whatever funds exist
            for i in (0, 1, 2):
                take = min(fund[i], -net); fund[i] -= take; net += take
            return
        for i in range(3): fund[i] += net * split[i]
    gate = lambda: tier < 5 and gates and chunks < MILESTONE.get(tier + 1, 0)
    while (tier < 5 or L < 50) and minutes < limit_h * 60:
        if minutes < style.get("spree_h", 0) * 60:
            looks += sum(fund); fund = [0.0, 0.0, 0.0]
        # --- buy: job tools first, then the tier
        while True:
            want = [j for j, d in JOBS.items() if j not in tools and L >= d[1] and tier >= d[2]]
            if want:
                j = min(want)
                if fund[0] < JOBS[j][4]: break
                fund[0] -= JOBS[j][4]; tools_cost += JOBS[j][4]; tools.add(j); continue
            if tier < 5 and L >= TIERS[tier + 1][0] and fund[0] >= TIERS[tier + 1][1] and not gate():
                tier += 1; fund[0] -= TIERS[tier][1]; tier_cost += TIERS[tier][1]
                reach[tier] = minutes / 60
                snaps[tier] = dict(L=L, cash=sum(fund), income=sum(income), looks=looks,
                                   tools=tools_cost, cars=chunks / HERO_CHUNKS)
                continue
            break
        # progress money beyond the next need spills to fun
        need = TIERS[tier + 1][1] if tier < 5 else 150_000
        need += sum(d[4] for j, d in JOBS.items() if j not in tools and tier >= d[2])
        if fund[0] > need:
            extra = fund[0] - need; fund[0] = need
            w = split[1] + split[2]
            a = split[1] / w if w else 0.5
            fund[1] += extra * a; fund[2] += extra * (1 - a)
        # --- choose an activity: the one furthest behind its share that is possible
        jobs = open_jobs(L, tier, tools)
        assert jobs, "STUCK: no job open"
        cash = sum(fund)
        flips = [f for f in FLIPS if L >= f[1] and tier >= f[2] and 2 in tools and cash >= f[3] + f[4]]
        car_i = chunks // HERO_CHUNKS
        chunk_cost = hero[car_i][1] / HERO_CHUNKS if car_i < len(hero) and L >= hero[car_i][2] else None
        possible = [True, bool(flips), bool(chunk_cost and tier >= 2 and fund[1] >= chunk_cost),
                    fund[2] >= 60]
        focus = gate() and L >= TIERS[tier + 1][0] - 2 and chunk_cost and tier >= 2
        if focus and fund[1] < chunk_cost <= cash:   # near a gate, any money may go to the car
            for i in (2, 0):
                take = min(fund[i], chunk_cost - fund[1]); fund[i] -= take; fund[1] += take
            possible[2] = fund[1] >= chunk_cost - 1e-9
        order = sorted(range(4), key=lambda i: spent_time[i] - shares[i] * minutes)
        act = 2 if focus and possible[2] else next((i for i in order if possible[i] and shares[i] > 0), 0)
        rate = max(JOBS[j][7] for j in jobs)
        bonus = 1 + style_bonus(looks)
        if act == 0:
            best = sorted(jobs, key=lambda j: -JOBS[j][6] / JOBS[j][5])[:3]
            d = JOBS[best[0] if rnd.random() < .65 else rnd.choice(best)]
            q = rnd.uniform(*style["q"]); t = d[5] * style["slow"] * (1 - speed * L / 50)
            net = d[6] * pay_growth(L, d[1]) * quality_pay(q) * bonus
            earn(net); income[0] += net; gain = d[5] * d[7] * quality_pay(q)
        elif act == 1:
            f = flips[-1]; q = rnd.uniform(*style["q"]); t = f[6] * style["slow"]
            sale = f[5] * rnd.uniform(FLIP_LOW, FLIP_HIGH) * (0.85 + 0.15 * q) * (1 + (bonus - 1) / 3)
            sale = max(sale, f[3] + f[4])   # a finished flip never sells below what it cost
            net = sale - f[3] - f[4]
            earn(net); income[1] += net; gain = f[6] * f[7] * quality_pay(q)
        elif act == 2:
            t = HERO_MIN * style["slow"]; fund[1] -= chunk_cost; chunks += 1
            if chunks % HERO_CHUNKS == 0: car_done.append((minutes + t) / 60)
            gain = HERO_MIN * rate * HERO_XP
        else:
            t = LOOKS_MIN; spend = min(fund[2], max(60, fund[2] * .5)); fund[2] -= spend; looks += spend
            new = min(LOOKS_ITEMS, CATALOG - placed); placed += new
            gain = LOOKS_MIN * rate * LOOKS_XP * new / LOOKS_ITEMS
        if tier < 5:
            waits["gate" if L >= TIERS[tier + 1][0] and gate() else "cash" if L >= TIERS[tier + 1][0] else "level"] += t / 60
        minutes += t; spent_time[act] += t; xp += gain
        while L < 50 and xp >= xp_next(L):
            xp -= xp_next(L); L += 1; levels[L] = minutes / 60
        min_cash = min(min_cash, sum(fund))
        assert sum(fund) > -1e-6, "negative cash"
    return dict(reach=reach, levels=levels, min_cash=min_cash, income=income, snaps=snaps, waits=waits,
                hours=minutes / 60, car_done=car_done)

# ---------------------------------------------------------------- REPORT
def main():
    ok = True; seeds = range(1, 41); mid = {}
    def check(name, good):
        nonlocal ok
        ok &= good; print(("PASS " if good else "FAIL ") + name)
    print("== Hours to reach each tier: median of 40 seeds (min-max)")
    for name, s in {**STYLES, **STRESS}.items():
        rs = [run(s, k) for k in seeds]
        if any(5 not in r["reach"] for r in rs):
            print(f"{name:13} NEVER REACHED T5"); ok = False; continue
        mid[name] = {t: st.median(r["reach"][t] for r in rs) for t in range(2, 6)}
        cells = " | ".join(f"T{t} {mid[name][t]:5.1f} ({min(r['reach'][t] for r in rs):.1f}-"
                           f"{max(r['reach'][t] for r in rs):.1f})" for t in range(2, 6))
        fifty = [r["levels"].get(50) for r in rs]
        print(f"{name:13} {cells} | L50 " + (f"{st.median(fifty):.1f}" if all(fifty) else "not all by 200 h"))
    print("\n== State on reaching each tier (median)")
    for name, s in STYLES.items():
        rs = [run(s, k) for k in seeds]
        for t in range(2, 6):
            m = lambda k: st.median(r["snaps"][t][k] for r in rs)
            print(f"{name:12} T{t} level {m('L'):4.0f} | earned ${m('income'):>9,.0f} | tools ${m('tools'):>8,.0f}"
                  f" | looks ${m('looks'):>8,.0f} | hero cars {m('cars'):.1f}")
        print(f"{name:12} hours below next tier's level {st.median(r['waits']['level'] for r in rs):.1f},"
              f" at level but short of cash {st.median(r['waits']['cash'] for r in rs):.1f},"
              f" held by a milestone {st.median(r['waits']['gate'] for r in rs):.1f}")
    print("\n== Hours when the typical player finishes hero cars, (median)")
    rs = [run(STYLES["typical"], k) for k in seeds]
    print(", ".join(f"{HERO[i][0]} {st.median(r['car_done'][i] for r in rs if len(r['car_done']) > i):.1f}"
          for i in range(5) if any(len(r["car_done"]) > i for r in rs)))
    print("\n== T5 hours with speed bonuses and milestones on/off (median)")
    for sp in (0, .25):
        for g in (True, False):
            print(f"speed {sp:.2f} gates {g}: " + ", ".join(f"{n} {st.median(run(s, k, speed=sp, gates=g)['reach'].get(5, 999) for k in range(1, 21)):.1f}" for n, s in STYLES.items()))
    print("\n== $/hour and XP/hour at unlock (perfect work, no bonus)")
    for j, d in JOBS.items():
        print(f"job {j} {d[0]:28} ${d[6]/d[5]*60:>7,.0f}/h {d[7]*60:>5} XP/h  L{d[1]} T{d[2]}")
    for f in FLIPS:
        p = f[5] - f[3] - f[4]
        print(f"flip {f[0]:14} profit ${p:>7,} ${p/f[6]*60:>7,.0f}/h {f[7]*60:>5} XP/h  L{f[1]} T{f[2]}"
              f"  worst roll before floor {f[5]*FLIP_LOW*.85-f[3]-f[4]:+,.0f}")
    print("\n== XP needed: total to reach level")
    print(", ".join(f"L{n} {sum(xp_next(i) for i in range(1, n)):,}" for n in (2, 6, 15, 28, 42, 50)))
    print("\n== Zero-cash recovery: $0, hours of jobs to earn the next unowned job tool")
    worst = 0
    entry = {1: 1, 2: 6, 3: 15, 4: 28, 5: 42}
    for t, L in entry.items():
        for label, tools in (("tools kept", {j for j, d in JOBS.items() if d[1] < L or j == 1}),
                             ("loaner only", {1})):
            jobs = open_jobs(L, t, tools)
            rate = max(JOBS[j][6] * pay_growth(L, JOBS[j][1]) / JOBS[j][5] for j in jobs) * .75 * 60
            nxt = min(j for j in JOBS if j not in tools); h = JOBS[nxt][4] / rate
            if label == "tools kept": worst = max(worst, h)
            print(f"T{t} L{L:<2} {label:11} ${rate:>6,.0f}/h -> {JOBS[nxt][3]} in {h:.1f} h")
    print("\n== Checks")
    for t, h in TARGET_H.items():
        check(f"typical T{t} {mid['typical'][t]:.1f} h within 15% of {h} h", abs(mid["typical"][t] / h - 1) <= .15)
    main3 = [mid[n][5] for n in STYLES]
    ratio = max(main3) / min(main3); check(f"slowest/fastest style at T5 = {ratio:.2f} (<= 1.5)", ratio <= 1.5)
    for t in (2, 3, 4):
        v = [mid[n][t] for n in STYLES]; check(f"slowest/fastest style at T{t} = {max(v)/min(v):.2f} (<= 1.5)", max(v)/min(v) <= 1.5)
    # every level x tier x tool subset: a free job is always open and pays even at zero quality
    good = all(1 in open_jobs(L, t, {1} | {j for j in range(2, 11) if m >> (j - 2) & 1})
               for L in range(1, 51) for t in range(1, 6) for m in range(512))
    check("a $0-entry job is open in all 128,000 level/tier/tool states and pays "
          f"${JOBS[1][6] * quality_pay(0):.0f}+ even if botched", good and quality_pay(0) > 0)
    check(f"next tool after $0 takes at most {worst:.1f} h with tools kept (<= 6)", worst <= 6)
    sys.exit(0 if ok else 1)
if __name__ == "__main__": main()
