import pandas as pd
import os
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

os.chdir(os.path.dirname(os.path.abspath(__file__)))

df = pd.read_csv("Walmart.csv")

df['Date'] = pd.to_datetime(df['Date'], dayfirst = True)
df['Month'] = df['Date'].dt.month

Average_Earnings = df.groupby('Store')['Weekly_Sales'].mean()
df['Average_Earning'] = df['Store'].map(Average_Earnings)

train_end = pd.Timestamp('2012-06-15')

train = df[df['Date'] <= train_end]
test = df[df['Date'] > train_end]

features = ['Month', 'Holiday_Flag', 'Temperature','Fuel_Price', 'CPI', 'Unemployment', 'Average_Earning']
x_train = train[features]
y_train = train['Weekly_Sales']

x_test = test[features]
y_test = test['Weekly_Sales']

model = LinearRegression()
model.fit(x_train, y_train)

y_pred = model.predict(x_test)

rmse = np.sqrt(mean_squared_error(y_test, y_pred))
total_error_sum = np.sum(np.abs(y_test - y_pred))
total_error_percent = np.mean(np.abs(y_test - y_pred) / y_test) * 100

print(f"Total error: ${total_error_sum:,.2f}")
print(f"Average error per week: ${rmse:,.2f}")
print(f"Average error per week in percents: {total_error_percent:.2f}%")

corr = df[features].corr()
sns.heatmap(corr, annot = True, fmt ='.2f')
plt.title('Correlation Of Used Parameters')
plt.tight_layout()
plt.show()