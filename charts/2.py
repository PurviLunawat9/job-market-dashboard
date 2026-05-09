import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
data = pd.read_csv("C:\\xampp\\htdocs\\MCA\\dataset\\job_market_india.csv")

locations = data['Location'].value_counts().head(10)

locations.plot(kind='bar',color='r')

plt.title("Jobs by Location")
plt.xlabel("Location")
plt.ylabel("Number of Jobs")

plt.xticks(rotation=90)
plt.tight_layout()

plt.savefig('location.png')
plt.show()

states = data['State'].value_counts().head(10)

states.plot(kind='bar',color='m')

plt.title("Jobs by State")
plt.xlabel("State")
plt.ylabel("Number of Jobs")

plt.xticks(rotation=90)
plt.tight_layout()

plt.savefig('state.png')
plt.show()
plt.close()
