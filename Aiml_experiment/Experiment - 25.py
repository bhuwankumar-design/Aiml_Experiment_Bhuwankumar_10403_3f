from sklearn.naive_bayes import GaussianNB
import pandas as pd
import numpy as np

data = {'hours':[2,3,4,5,6],
        'result':['fail','fail','pass','pass','pass']}
df=pd.DataFrame(data)
print(df)

x=df[['hours']]
y=df[['result']]

model=GaussianNB()
model.fit(x,y)

h=float(input("how many hrs"))

nh=pd.DataFrame([[h]], columns=['hours'])

pred = model.predict(nh)
4
prob = model.predict_proba(nh)

print("predicted value",pred[0])
print("prob",np.round(prob*100,2))