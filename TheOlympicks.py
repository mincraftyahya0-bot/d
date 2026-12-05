import numpy as np

countries = np.array(["USA", "China", "UK", "Japan", "Australia"])
years = np.array([2012, 2016, 2020, 2024])

medals = np.array([
    [46, 46, 39, 40],
    [38, 26, 38, 40],
    [29, 27, 22, 14],
    [7, 12, 27, 20],
    [8, 8, 17, 18]
])

print("OLYMPIC MEDAL ANALYSER")
print("Countries:", countries)
print("Olympic Years:", years)
print("Gold Medal Counts:")
print(medals)

total = np.sum(medals, axis=1)
average = total / 4
maximum = np.max(medals, axis=1)
minimum = np.min(medals, axis=1)

print("\nCOUNTRY STATISTICS")

for i in range(len(countries)):
    print("\nCountry:", countries[i])
    print("Total medals:", total[i])
    print("Average medals:", round(average[i], 2))
    print("Maximum medals:", maximum[i])
    print("Minimum medals:", minimum[i])

yearly_total = np.sum(medals, axis=0)

print("\nMEDALS BY OLYMPIC YEAR")

for i in range(len(years)):
    print(years[i], ":", yearly_total[i])

ranking = sorted(range(len(countries)),
                 key=lambda i: total[i],
                 reverse=True)

print("\nCOUNTRY RANKINGS")

for i in range(len(ranking)):
    index = ranking[i]
    print(i + 1, countries[index], total[index])

growth = (medals[:, 1:] - medals[:, :-1]) / medals[:, :-1] * 100

print("\nGROWTH RATES")

for i in range(len(countries)):
    print("\nCountry:", countries[i])

    for j in range(len(years) - 1):
        print(years[j], "to", years[j + 1],
              ":", round(growth[i, j], 2), "%")

overall_growth = (medals[:, -1] - medals[:, 0]) / medals[:, 0] * 100

print("\nOVERALL GROWTH")

for i in range(len(countries)):
    print(countries[i], ":", round(overall_growth[i], 2), "%")

most_improved = np.argmax(overall_growth)

print("\nMost improved country:", countries[most_improved])
print("Growth:", round(overall_growth[most_improved], 2), "%")

weights = np.array([0.1, 0.2, 0.3, 0.4])

predictions = np.sum(medals * weights, axis=1)

print("\n2028 MEDAL PREDICTIONS")

for i in range(len(countries)):
    print(countries[i], ":", round(predictions[i], 2))

winner = np.argmax(predictions)

print("\nPredicted winning country:", countries[winner])
print("Predicted gold medals:", round(predictions[winner], 2))

print("\nANALYSIS COMPLETE")
