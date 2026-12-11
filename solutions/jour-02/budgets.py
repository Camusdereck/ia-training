budgets = ["150000", "300000", "75000", "500000", "1 000 000"]

total = 0

for budget in budgets:
    budget.replace(" ", "")
    int(budget)
    total.append(budget)

total_budgets = sum(total)

budget_moyen = total / len(budgets)

print(total_budgets)
print(budget_moyen)

