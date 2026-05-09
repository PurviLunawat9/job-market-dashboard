import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
data = pd.read_csv("C:\\xampp\\htdocs\\MCA\\dataset\\job_market_india.csv")

# Top Job Roles
top_jobs = data['Job Title'].value_counts().head(10)

top_jobs.plot(kind='bar')

plt.title("Top Job Roles in India")
plt.xlabel("Job Title")
plt.ylabel("Count")

plt.xticks(rotation=90)
plt.tight_layout()

plt.savefig('job_roles.png')
plt.show()

top_salary = data[['Job Title','Monthly Salary']].sort_values(by='Monthly Salary', ascending=False).head(5)

top_salary.to_csv("top_jobs.csv", index=False)
