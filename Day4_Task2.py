import matplotlib.pyplot as plt
import pandas as pd
#Bar chart
employee_data = pd.read_csv("employees.csv")
plt.plot(employee_data["salary"],employee_data["department"],label="average_salary")
plt.title("Salary")
plt.xlabel("Salary")
plt.ylabel("Department")
plt.legend(employee_data["department"])
plt.grid(True)
plt.savefig("Average_salary.png")
plt.show()
#Histogram
plt.hist(employee_data["salary"],bins=5)
#scatter plot
plt.scatter(employee_data["id"], employee_data["salary"])
plt.xlabel("ID")
plt.ylabel("SALARY")
plt.grid(True)
plt.legend(employee_data["department"])
plt.savefig("Employee_salary")
plt.show()
#monthy sales with marker as save all chart as png
month=['Jan','feb','Mar','Api','May','June']
sales=[12,15,14,18,22,25]
plt.plot(month,sales,label="Monthly sales")
plt.title("Monthy Salary")
plt.xlabel("Months")
plt.ylabel("Sales")
plt.grid(True)
plt.legend()
plt.savefig("monthly_sales.png")
plt.show()



print("Chart saved successfully")