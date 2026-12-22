#   Accuracy Calculation using Confusion matrix

TP = 80
TN = 50
FP = 10
FN = 10
accurancy = (TP + TN) / (TP + TN + FP + FN)
print("Accuracy =", accurancy * 100, "%")