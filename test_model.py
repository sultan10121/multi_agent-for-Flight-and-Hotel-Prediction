import pandas as pd
from sklearn.linear_model import LinearRegression

data = pd.DataFrame({"days": [1, 2, 3, 4, 5], "price": [100, 200, 300, 400, 500]})
X = data[["days"]]
y = data["price"]
model = LinearRegression()
model.fit(X, y)
print(model.predict([[3]]))
