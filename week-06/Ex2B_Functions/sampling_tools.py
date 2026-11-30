products = ['Laptop', 'Monitor', 'Keyboard', 'Mouse', 'Webcam',
'Headset', 'Docking Station', 'USB Hub', 'Desk Lamp', 'Surge',
'Protector']

import random
products = ['Laptop', 'Monitor', 'Keyboard', 'Mouse', 'Webcam',
'Headset', 'Docking Station', 'USB Hub', 'Desk Lamp', 'Surge',
'Protector']

product_of_the_day = random.choice(products)
print("Product of the Day", product_of_the_day)

survey_products = random.sample(products, 3)
print("Usability Survey Products:", survey_products)

random.shuffle(products)
print("Shuffled Products:", products)

daily_transactions = random.randint(50, 300)
print("Simulated Daily Transaction Count: daily_transactions")