import matplotlib.pyplot as plt
import matplotlib.ticker as tkr

print("="*55)
print("              Social Meadia Trends")
print("="*55)

days=["Mon","Tue","Wen","Thu","Fri","Sat","Sun"]
instagram=[12400, 15300, 13800, 16200, 18900, 24100, 21500]
youtube=[8900,  9200,  11400, 10800, 13200, 17600, 16100]
twitter=[6700,  7800,  6900,  8400,  9100,  7200,  6500]
tiktok=[19200, 21400, 18700, 22800, 27300, 31500, 28900]

platforms={
    "Instagram":(instagram,"#E1306C"),
    "YouTube":   (youtube,"#FF0000"),    
    "Twitter":   (twitter,   "#1DA1F2"),
    "TikTok":    (tiktok,    "#000000"),}

print("Weekly Post Counts")

print(f"{'Platform':<12} {'Mon':>6} {'Tue':>6} {'Wed':>6} {'Thu':>6} {'Fri':>6} {'Sat':>6} {'Sun':>6} {'Total':>8}")

print("-"*72)
totals={}
for name,(data,_) in platforms.items():
    total=sum(data)
    totals=[name]=total
    row=f"{name:<12}","".join(f"{v:>6,}"
    for v in data) + f" {total:>8,}"
    print(row)
