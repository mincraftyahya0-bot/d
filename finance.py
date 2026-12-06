import matplotlib.pyplot as plt

months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]

income = [5000, 5500, 5200, 6000, 5800, 6500]
expenses = [3500, 3800, 3600, 4000, 3900, 4200]

savings = [i - e for i, e in zip(income, expenses)]

categories = ["Rent", "Food", "Travel", "Other"]

jan_expenses = [1800, 800, 500, 400]
feb_expenses = [1800, 900, 600, 500]

cumulative_savings = []
total = 0

for amount in savings:
    total += amount
    cumulative_savings.append(total)

fig, ax = plt.subplots(2, 2, figsize=(12, 8))

fig.suptitle("Personal Finance Visualiser",
             fontsize=20, fontweight="bold")

ax[0, 0].plot(months, income, marker="o",
              color="blue", label="Income")

ax[0, 0].plot(months, expenses, marker="o",
              color="red", label="Expenses")

ax[0, 0].set_title("Monthly Income vs Expenses")
ax[0, 0].set_xlabel("Month")
ax[0, 0].set_ylabel("Amount")
ax[0, 0].legend()
ax[0, 0].grid(alpha=0.3)

ax[0, 1].bar(months, savings, color="green")

ax[0, 1].set_title("Monthly Savings")
ax[0, 1].set_xlabel("Month")
ax[0, 1].set_ylabel("Savings")
ax[0, 1].grid(axis="y", alpha=0.3)

x = range(len(categories))
width = 0.35

ax[1, 0].bar(
    [i - width / 2 for i in x],
    jan_expenses,
    width,
    label="January",
    color="steelblue"
)

ax[1, 0].bar(
    [i + width / 2 for i in x],
    feb_expenses,
    width,
    label="February",
    color="orange"
)

ax[1, 0].set_title("Expense Category Breakdown")
ax[1, 0].set_xticks(list(x))
ax[1, 0].set_xticklabels(categories)
ax[1, 0].set_xlabel("Category")
ax[1, 0].set_ylabel("Expenses")
ax[1, 0].legend()

ax[1, 1].fill_between(
    months,
    cumulative_savings,
    color="purple",
    alpha=0.3
)

ax[1, 1].plot(
    months,
    cumulative_savings,
    color="purple",
    marker="o"
)

ax[1, 1].set_title("Cumulative Savings")
ax[1, 1].set_xlabel("Month")
ax[1, 1].set_ylabel("Total Savings")
ax[1, 1].grid(alpha=0.3)

plt.tight_layout()
plt.savefig("personal_finance.png", dpi=300)
plt.show()