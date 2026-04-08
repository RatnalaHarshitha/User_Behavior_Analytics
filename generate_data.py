import pandas as pd
import random

pages = ['Home', 'Product', 'Cart', 'Checkout', 'Profile']
features = ['Search', 'Filter', 'Add to Cart', 'Wishlist', 'None']

data = []

for i in range(1, 201):
    data.append({
        'User_ID': i,
        'Page': random.choice(pages),
        'Time_Spent': random.randint(5, 300),
        'Clicks': random.randint(1, 15),
        'Feature_Used': random.choice(features),
        'Bounce': 'Yes' if random.random() < 0.3 else 'No'
    })

df = pd.DataFrame(data)
df.to_csv('user_data.csv', index=False)

print("Dataset created!")