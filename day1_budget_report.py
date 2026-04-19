client_name = ("John", "Rob", "Arya", "Sansa")
monthly_budget = (2285, 1234, 3600, 990)
current_spend = (1234, 2854, 3456, 5284)
remaining_budget = [monthly_budget[i] - current_spend[i] for i in range(len(monthly_budget))]
print(remaining_budget)

for i in range(len(client_name)):
  if remaining_budget[i]<0:
    print(f"Hey {client_name[i]}! you have exceeded {abs(remaining_budget[i])} of your budget" )
