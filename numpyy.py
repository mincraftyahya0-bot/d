import numpy as np

print("=" * 55)
print("       INDIA vs AUSTRALIA — ODI SERIES ANALYSER")
print("=" * 55)

# ── MATCH DATA ──────────────────────────────────────────────
# 10 ODI match scores (runs scored per match)
india_scores    = np.array([287, 312, 198, 345, 267, 389, 223, 301, 278, 334])
australia_scores = np.array([265, 334, 201, 298, 289, 367, 245, 278, 301, 312])
match_labels    = [f"Match {i}" for i in range(1, 11)]

print("\n📋 RAW SCORECARD")
print(f"{'Match':<10} {'India':>8} {'Australia':>12} {'Winner':>10}")
print("-" * 42)
for i in range(len(india_scores)):
    winner = "🇮🇳 India" if india_scores[i] > australia_scores[i] else "🇦🇺 Australia"
    print(f"{match_labels[i]:<10} {india_scores[i]:>8} {australia_scores[i]:>12} {winner:>10}")

# ── INDIA STATS ──────────────────────────────────────────────
print("\n📊 INDIA — PERFORMANCE STATS")
print("-" * 35)
print(f"  Average Score    : {np.mean(india_scores):.1f}")
print(f"  Highest Score    : {np.max(india_scores)}  (Match {np.argmax(india_scores)+1})")
print(f"  Lowest Score     : {np.min(india_scores)}  (Match {np.argmin(india_scores)+1})")
print(f"  Std Deviation    : {np.std(india_scores):.1f}  (consistency measure)")
print(f"  Total Runs       : {np.sum(india_scores)}")

# Top 3 scores using sort + reverse slice
india_top3_scores = np.sort(india_scores)[::-1][:3]
india_top3_idx    = np.argsort(india_scores)[::-1][:3]
print(f"\n  🏆 Top 3 Scores  : {india_top3_scores}")
print(f"  🏆 In Matches    : {[f'Match {i+1}' for i in india_top3_idx]}")

# ── AUSTRALIA STATS ──────────────────────────────────────────
print("\n📊 AUSTRALIA — PERFORMANCE STATS")
print("-" * 35)
print(f"  Average Score    : {np.mean(australia_scores):.1f}")
print(f"  Highest Score    : {np.max(australia_scores)}  (Match {np.argmax(australia_scores)+1})")
print(f"  Lowest Score     : {np.min(australia_scores)}  (Match {np.argmin(australia_scores)+1})")
print(f"  Std Deviation    : {np.std(australia_scores):.1f}")
print(f"  Total Runs       : {np.sum(australia_scores)}")

aus_top3_scores = np.sort(australia_scores)[::-1][:3]
aus_top3_idx    = np.argsort(australia_scores)[::-1][:3]
print(f"\n  🏆 Top 3 Scores  : {aus_top3_scores}")
print(f"  🏆 In Matches    : {[f'Match {i+1}' for i in aus_top3_idx]}")

# ── HEAD TO HEAD ─────────────────────────────────────────────
print("\n🏏 HEAD-TO-HEAD RESULT")
print("-" * 35)
diff          = india_scores - australia_scores        # positive = India won
india_wins    = np.sum(diff > 0)
aus_wins      = np.sum(diff < 0)
biggest_win   = np.max(np.abs(diff))
biggest_match = np.argmax(np.abs(diff)) + 1

print(f"  India Wins       : {india_wins}")
print(f"  Australia Wins   : {aus_wins}")
print(f"  Closest Match    : Match {np.argmin(np.abs(diff))+1} (gap = {np.min(np.abs(diff))} runs)")
print(f"  Biggest Win      : Match {biggest_match} (gap = {biggest_win} runs)")

# ── BOOLEAN FILTER — HIGH SCORING MATCHES ────────────────────
threshold = 300
print(f"\n🔥 HIGH SCORING MATCHES (both teams > {threshold})")
print("-" * 35)
high_scoring = (india_scores > threshold) & (australia_scores > threshold)
for i, flag in enumerate(high_scoring):
    if flag:
        print(f"  Match {i+1}: India {india_scores[i]} vs Australia {australia_scores[i]}")

# ── SERIES WINNER ─────────────────────────────────────────────
print("\n" + "=" * 55)
if india_wins > aus_wins:
    print(f"  🏆 SERIES WINNER: INDIA ({india_wins}-{aus_wins})")
elif aus_wins > india_wins:
    print(f"  🏆 SERIES WINNER: AUSTRALIA ({aus_wins}-{india_wins})")
else:
    print(f"  🤝 SERIES DRAWN ({india_wins}-{aus_wins})")
print("=" * 55)