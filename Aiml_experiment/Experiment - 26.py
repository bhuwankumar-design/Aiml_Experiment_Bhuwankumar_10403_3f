import pandas as pd
from sklearn.naive_bayes import GaussianNB

# Include the 'hours' and 'result' columns that the model expects
data = {
    "hours": [1, 2, 3, 4, 5, 6],
    "result": ["Fail", "Fail", "Fail", "Pass", "Pass", "Pass"]
}

df = pd.DataFrame(data)
print(df)

x = df[['hours']]
y = df['result']

model = GaussianNB()
model.fit(x, y)

h = float(input("How many hrs: "))
nh = pd.DataFrame([[h]], columns=['hours'])

pred = model.predict(nh)
print("Prediction:", pred[0])