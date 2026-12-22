#  Student Exam Performance Prediction using attendance and internal assessment scores (rule-based or simple classifier).

import pandas as pd
from sklearn.tree import DecisionTreeClassifier

data = {
    'Attendance': [90, 85, 70, 60, 95, 50, 80, 65],
    'Internal_Marks': [28, 25, 20, 12, 29, 10, 22, 15],
    'Result': ['Pass', 'Pass', 'Pass', 'Fail',
               'Pass', 'Fail', 'Pass', 'Fail']
}

df = pd.DataFrame(data)

X = df[['Attendance', 'Internal_Marks']]
y = df['Result']

model = DecisionTreeClassifier()
model.fit(X, y)

attendance = float(input("Enter Attendance: "))
marks = float(input("Enter Internal Marks: "))

new_student = pd.DataFrame(
    [[attendance, marks]],
    columns=['Attendance', 'Internal_Marks']
)

prediction = model.predict(new_student)

print("Predicted Student Result:", prediction[0])

