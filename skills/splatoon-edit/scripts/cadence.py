"""Optional source-time audit for trace_cut.py. No media decoding or writes."""
from fractions import Fraction
from itertools import groupby

def parse_rates(items):
    rates = {}
    for item in items:
        channel, sep, value = item.partition("=")
        if not sep or channel not in ("A", "B", "C") or channel in rates:
            raise ValueError("Expected unique A=60 B=60 or similar")
        rate = Fraction(value)
        if rate <= 0:
            raise ValueError("Source FPS must be positive")
        rates[channel] = float(rate)
    return rates

def summarize(rows, channel, rate):
    # Only count intervals whose two endpoints belong to the same continuous
    # input. A shot name change, missing source or explicit cut breaks a run.
    def field(row, name):
        return (row.get(name) or "").strip()
    spans = []
    for i, (a, b) in enumerate(zip(rows, rows[1:])):
        if (a["shot"] != b["shot"] or not field(a,channel) or not field(b,channel)
            or field(a,channel+"_id") != field(b,channel+"_id")
            or field(b,channel+"_cut").lower() in ("1","true","yes")):
            continue
        left, right = float(a["seconds"]), float(b["seconds"])
        if right <= left:
            raise ValueError("Non-increasing program timestamps")
        speed = (float(b[channel])-float(a[channel]))/rate/(right-left)
        spans.append((i,left,right,speed,a["shot"]))
    if not spans:
        return None
    # Weighted median and proportions by program time, not source frames.
    total = sum(b-a for _,a,b,_,_ in spans)
    accum = 0
    for _,a,b,mid,_ in sorted(spans, key=lambda s:s[3]):
        accum += b-a
        if accum >= total/2:
            break
    def slow(x): return 0 <= x <= .6001
    slow_time = sum(b-a for _,a,b,x,_ in spans if slow(x))
    hold_time = sum(b-a for _,a,b,x,_ in spans if x==0)
    near_time = sum(b-a for _,a,b,x,_ in spans if .8999<=x<=1.1001)
    runs = []
    for _,g in groupby(enumerate(s for s in spans if slow(s[3])),lambda pair:pair[1][0]-pair[0]):
        items = [s for _,s in g]
        runs.append((items[-1][2]-items[0][1],items[0][1],items[-1][2],items[0][4]))
    return dict(seconds=total,typical=mid,slow=slow_time,held=hold_time,
                near=near_time,windows=sorted(runs,reverse=True)[:3])

def report(rows,rates):
    for channel,rate in rates.items():
        s = summarize(rows,channel,rate)
        if not s:
            print(channel, "no continuous intervals")
            continue
        print("%s %.3f fps | mapped %.2fs | weighted median %.3fx | 0..0.60x %.2fs (%.1f%%, including %.2fs held) | 0.90..1.10x %.2fs" %
              (channel,rate,s["seconds"],s["typical"],s["slow"],100*s["slow"]/s["seconds"],s["held"],s["near"]))
        for dur,a,b,name in s["windows"]:
            print("  %s %.3f -> %.3f (%.3fs)"%(name,a,b,dur))
