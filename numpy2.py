import numpy as np

print("=" * 55)
print("INDIA vs AUSTRALIA — ODI SERIES ANALYSER")
print("=" * 55)

india_scores=np.array([287, 312, 198, 345, 267, 389, 223, 301, 278, 334])
australia_scores=np.array([265, 334, 201, 298, 289, 367, 245, 278, 301, 312])
match_labels=[f"Match {i}" for i in range(1, 11)]

print("\n Raw Scoreboard")
print(f"{'Match':<10} {'India':>8} {'Australia':>12} {'Winner':>10}")
print("-"*42)

for i in range(len(india_scores)):
    winner = "🇮🇳 India" if india_scores[i] > australia_scores[i] else "🇦🇺 Australia"
    print(f"{match_labels[i]:<10} {india_scores[i]:>8} {australia_scores[i]:>12} {winner:>10}")

print("\n India Stats: ")
print("-"*35)
print(f"Average Score:{np.mean(india_scores):.1f}")
print(f"Highest Score:{np.max(india_scores)}(Match {np.argmax(india_scores)+1})")
print(f"Lowest Score:{np.min(india_scores)}(Match {np.argmin(india_scores)+1})")
print(f"Std Deviation:{np.std(india_scores):.1f}  (consistency measure)")
print(f"Total Runs:{np.sum(india_scores)}")
