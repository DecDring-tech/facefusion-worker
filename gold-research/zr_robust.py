"""Robustness check for the session-start zone-recovery candidate: neighbouring zones/targets/leg caps and
start times, on all minute data available, split into three time periods (TRAIN/CHECK/FINAL by date)."""
import os, sys
os.environ.setdefault("STARTS", "07:00,13:30")
import zone_recovery_test as z
rows = z.load()
n = len(rows); cuts = [0, n // 2, 3 * n // 4, n]
starts_sets = {"07:00+13:30": [(7, 0), (13, 30)], "07:00 only": [(7, 0)], "13:30 only": [(13, 30)],
               "08:00+14:30": [(8, 0), (14, 30)], "every hour 07-16": [(h, 0) for h in range(7, 17)]}
from datetime import datetime, timezone
def d(t): return datetime.fromtimestamp(t, timezone.utc).date()
print("periods:", [f"{d(rows[cuts[i]][0])}..{d(rows[cuts[i+1]-1][0])}" for i in range(3)])
print(f"{'starts':16} {'zone':>4} {'TP':>4} {'legs':>4} | period returns %  (blow-ups)            | all")
for sname, st in starts_sets.items():
    z.STARTS[:] = st
    for zone in (15, 18, 20, 22, 25, 30):
        for tpm in (1.0,):
            for ml in (6, 7, 8):
                parts = []
                for i in range(3):
                    r = z.run(rows[cuts[i]:cuts[i + 1]], zone, zone * tpm, ml)
                    parts.append((r["eq"] / z.START_EQUITY - 1) * 100); parts.append(r["blowups"])
                allr = z.run(rows, zone, zone * tpm, ml)
                ok = all(parts[k] > 0 for k in (0, 2, 4))
                print(f"{sname:16} {zone:4} {zone*tpm:4.0f} {ml:4} | {parts[0]:+6.1f} ({parts[1]})  {parts[2]:+6.1f} ({parts[3]})  {parts[4]:+6.1f} ({parts[5]}) "
                      f"| {(allr['eq']/z.START_EQUITY-1)*100:+6.1f}% DD {allr['mdd']*100:.0f}% {'ALL3+' if ok else ''}")
