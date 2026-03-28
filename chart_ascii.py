#!/usr/bin/env python3
"""ASCII charts — bar chart, line chart, histogram."""
import sys, json
def bar_chart(data, width=50):
    mx=max(data.values()) or 1
    for label, val in data.items():
        bar="█"*int(val/mx*width); print(f"  {label:>20} │{bar} {val}")
def histogram(values, bins=10):
    mn,mx=min(values),max(values); step=(mx-mn)/bins or 1
    counts=[0]*bins
    for v in values: counts[min(bins-1,int((v-mn)/step))]+=1
    mc=max(counts) or 1
    for i in range(bins):
        lo=mn+i*step; bar="█"*int(counts[i]/mc*30)
        print(f"  {lo:>8.1f} │{bar} {counts[i]}")
def line_chart(values, height=15, width=60):
    mn,mx=min(values),max(values); rng=mx-mn or 1
    scaled=[int((v-mn)/rng*(height-1)) for v in values]
    step=max(1,len(values)//width)
    sampled=scaled[::step][:width]
    for row in range(height-1,-1,-1):
        line=""
        for v in sampled: line+="█" if v>=row else " "
        label=f"{mn+row/max(1,height-1)*rng:.1f}"
        print(f"  {label:>8} │{line}")
def cli():
    if len(sys.argv)<2: print("Usage: chart_ascii bar|line|hist <json_data|numbers>"); sys.exit(1)
    cmd=sys.argv[1]
    if cmd=="bar": data=json.loads(sys.argv[2]); bar_chart(data)
    elif cmd=="hist": vals=[float(x) for x in sys.argv[2:]]; histogram(vals)
    elif cmd=="line": vals=[float(x) for x in sys.argv[2:]]; line_chart(vals)
if __name__=="__main__": cli()
