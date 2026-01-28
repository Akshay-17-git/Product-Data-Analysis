import pandas as pd
import numpy as np
from datetime import datetime, timedelta

def generate_product_data(num_users=500, seed=42):
    """
    Generate mock product data for analysis.
    
    Args:
        num_users: Number of users to generate
        seed: Random seed for reproducibility
    
    Returns:
        DataFrame with user engagement data
    """
    np.random.seed(seed)
    
    # Generate dates for the past year
    start_date = datetime.now() - timedelta(days=365)
    dates = [start_date + timedelta(days=np.random.randint(0, 365)) for _ in range(num_users)]
    
    data = {
        'UserID': range(1, num_users + 1),
        'SignUpDate': dates,
        'Age': np.random.randint(18, 70, num_users),
        'Gender': np.random.choice(['Male', 'Female', 'Other'], num_users),
        'Subscription_Type': np.random.choice(['Basic', 'Premium', 'Pro'], num_users, p=[0.5, 0.3, 0.2]),
        'Monthly_Spend': np.round(np.random.uniform(9.99, 199.99, num_users), 2),
        'Days_Since_Last_Login': np.random.randint(0, 90, num_users),
        'Total_Sessions': np.random.randint(1, 200, num_users),
        'Avg_Session_Duration_Min': np.round(np.random.uniform(2, 45, num_users), 2),
        'Feature_Usage_Score': np.random.randint(0, 100, num_users),
        'Support_Tickets': np.random.randint(0, 10, num_users),
        'NPS_Score': np.random.randint(0, 10, num_users)
    }
    
    df = pd.DataFrame(data)
    
    # Add derived features
    df['Is_Active'] = df['Days_Since_Last_Login'] <= 30
    df['Is_Churned'] = df['Days_Since_Last_Login'] > 60
    df['High_Value_User'] = df['Monthly_Spend'] > 100
    df['Engagement_Level'] = pd.cut(
        df['Total_Sessions'], 
        bins=[0, 20, 60, 150], 
        labels=['Low', 'Medium', 'High']
    )
    
    return df

def save_data(df, filename='product_data.csv'):
    """Save the generated data to a CSV file."""
    df.to_csv(filename, index=False)
    print(f"Data saved to {filename}")
    return df

if __name__ == "__main__":
    # Generate and save mock data
    df = generate_product_data(500)
    save_data(df)
    print(f"Generated {len(df)} user records")
    print(df.head())

