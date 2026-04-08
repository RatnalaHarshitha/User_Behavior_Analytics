import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('user_data.csv')

print("\n--- USER ANALYSIS ---")

bounce = df['Bounce'].value_counts()
time_spent = df.groupby('Page')['Time_Spent'].mean()
features = df['Feature_Used'].value_counts()

plt.figure(figsize=(10,8))

plt.subplot(2,2,1)
bounce.plot(kind='pie', autopct='%1.1f%%')
plt.title('Bounce Rate')

plt.subplot(2,2,2)
time_spent.plot(kind='bar')
plt.title('Time Spent')

plt.subplot(2,2,3)
features.plot(kind='bar')
plt.title('Feature Usage')

plt.tight_layout()
plt.savefig('dashboard.png')

print("Dashboard created!")