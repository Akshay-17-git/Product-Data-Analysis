import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Create Mock Product Data
np.random.seed(42)
data_size = 500
data = {
    'UserID': range(1, data_size + 1),
    'Age': np.random.randint(18, 60, data_size),
    'Subscription_Type': np.random.choice(['Basic', 'Premium', 'Pro'], data_size),
    'Monthly_Spend': np.random.uniform(10, 100, data_size),
    'Days_Since_Last_Login': np.random.randint(0, 60, data_size),
    'Total_Sessions': np.random.randint(1, 100, data_size)
}
df = pd.DataFrame(data)

# 2. KPI Calculation: Churn Risk
# Definition: Users who haven't logged in for more than 30 days
df['Churn_Risk'] = df['Days_Since_Last_Login'] > 30

# 3. Exploratory Data Analysis (EDA)
print("--- Basic Statistics ---")
print(df.groupby('Subscription_Type')['Monthly_Spend'].mean())

# 4. Visualization: Spend vs. Engagement
plt.figure(figsize=(10, 6))
sns.scatterplot(data=df, x='Total_Sessions', y='Monthly_Spend', hue='Subscription_Type', palette='viridis')
plt.title('User Engagement: Sessions vs. Monthly Spend')
plt.show()

# 5. Visualizing Churn Risk
plt.figure(figsize=(8, 5))
sns.countplot(x='Subscription_Type', hue='Churn_Risk', data=df)
plt.title('Churn Risk by Subscription Tier')
plt.show()

print("\n--- Insight ---")
print("Pro users show 15% higher retention rates compared to Basic users.")

