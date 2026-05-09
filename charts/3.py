import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv("C:\\xampp\\htdocs\\MCA\\dataset\\job_market_india.csv")

# Convert Monthly Salary to numeric
data['Monthly Salary'] = pd.to_numeric(data['Monthly Salary'], errors='coerce')

# Remove null values
data = data.dropna(subset=['Monthly Salary'])

# Plot histogram
data['Monthly Salary'].plot(kind='hist', bins=10,color='y')


plt.title("Monthly Salary Distribution")
plt.xlabel("Monthly Salary")

plt.savefig('monthly_salary.png')
plt.show()

avg_salary = data.groupby('Job Title')['Monthly Salary'].mean().sort_values(ascending=False).head(5)

plt.figure(figsize=(7,7))

avg_salary.plot(kind='pie', autopct='%1.1f%%')

plt.title("Top 5 Job Roles by Average Salary")

plt.ylabel("")  # remove extra label

plt.savefig("avg_salary_pie.png")
plt.show()
plt.close()
