from typing import TypedDict
class list_dict(TypedDict):
          name: str
          age: int
          salary: int
          spend: int
          
client_name: list[list_dict]=[
          {"name": "Rob", "age":25, "salary":350000, "spend": 200000},
          {"name": "John", "age":24, "salary":50000, "spend": 30000},
          {"name": "Sansa", "age":20, "salary":550000, "spend": 560000}]

client_name.append({"name": "Brandon", "age":18, "salary":350000, "spend": 100000})

client_name[2]["spend"] += 5500

for i in client_name:
          remaining_salary = i["salary"]- i["spend"]
          status = "OVER BUDGET" if remaining_salary < 0 else "OK"
          print(f"{i['name']}, remaining:${remaining_salary},  {status}")
                    

     
