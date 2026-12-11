budgets = ["150000", "300000", "75000", "500000", "1 000 000"]

total = 0

for budget in budgets:
    budget = budget.replace(" ", "")
    
    total += int(budget)


budget_moyen = int(total / len(budgets))

print(f"Total du budget :  {total} FCFA")
print(f"Budget moyen : {budget_moyen} FCFA")

