#1. Which of the three cleaning decisions — drop, fill, or flag — feels most ambiguous to you? What additional information would you want before making that call on real data?

    # I think fill is the most ambiguous, since with drop and flag it's obvious what action to take for each thing that meets the requirements. With fill, you have to decide what to put in that place, whether it be a 1,0 , or the mean, or something else depending on the context of the decision.

#2. Look at your comments. If someone who didn't know the dataset read your script, would they understand why you made each decision? Revise any comment that only says what you did without saying why.

    # My comments show the reason why I run each operation, to change a format error in the dataset. The comment would indicate what the problem is and show them how I solve it with code below.

#3. After running describe(), what is the most important thing you noticed about this dataset that you did not expect when you first loaded it?

    # I did not expect so many missing values, wrong datatypes for analysis was exactly what I expected to find though.

# Exercise 1
import pandas as pd
messysales = pd.read_csv('data/messy_sales.csv')
print(messysales.shape)
print(messysales.head())
print(messysales.info())
print(messysales.isnull().sum())

# Quality issues:
#1: There are a lot of missing values in order ID and date, making any transaction or time based analysis impossible.
#2: Unit price is a string, which makes calculations impossible
#3: Quantity sold has a lot of missing values, making any quantity-based analysis impossible.

# Exercise 2
messysales.columns = messysales.columns.str.lower().str.replace(' ', '_')
print(messysales.columns.tolist())

# Exercise 3
print(messysales.shape)
messysales = messysales.dropna(subset=['order_id', 'order_date']) # drop rows without essential values
messysales['quantity_sold'] = messysales['quantity_sold'].fillna(messysales['quantity_sold'].mean()) # fill with mean for missing numberic values
print(messysales.shape)

# Exercise 4
messysales['unit_price'] = messysales['unit_price'].str.replace("$", "", regex = False)
messysales['unit_price'] = messysales['unit_price'].str.replace(",", "", regex = False).astype(float) #convert price data to float without signs and commas

messysales['quantity_sold'] = messysales['quantity_sold'].astype(int) # convert quantity to integer

messysales['order_date'] = pd.to_datetime(messysales['order_date'], errors = 'coerce') # convert order_date to datetime
bad_dates = messysales['order_date'].isnull().sum()
print('bad_dates')

messysales['revenue'] = (messysales['unit_price'] * messysales['quantity_sold']).round(2) # add revenue column

print(messysales.dtypes) #check to make sure all fixes worked

# Exercise 5
print(messysales.duplicated().sum()) # count duplicate rows

messysales = messysales.drop_duplicates()
print(messysales.shape) #check new shape after removing duplicates

# Exercise 6
print(messysales.describe()) # stats after cleaning

# Suspicious stats:
#1. Max quantity_sold is 9999 which is probably a placeholder rather than an actual quantity
#2. Negative revenue. In lab instructions it suggests this indicates returns, which is a valid explanation.

messysales = messysales[messysales['quantity_sold'] != 9999]
#drop the 9999 anomaly so we can see stats

# Exercise 7
messysales.to_csv("data/clean_sales.csv", index = False) # export cleaned dataset
print(pd.read_csv("data/clean_sales.csv").info())

# with parse dates
print(pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"]).info())