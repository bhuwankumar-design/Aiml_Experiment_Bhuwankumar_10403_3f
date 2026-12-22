# develop a rule based classifiction system for loan approval system and evaluate it using f1-score
from sklearn. metrics import precision_score, precision_scores,recall_score,f1_score

ac=[1,1,0,0,1]
pr=[]
md=[50000,23000,10000,12000,25000]
for i in md:
    if i>20000:
        pr.append(1)
    else:
        pr.append(0)
        
print("Actual:", ac)
print("Predicted:", pr)
        

print("Precision:", precision_score(ac, pr))
print("Recall:", recall_score(ac, pr))
print("F1-Score:", f1_score(ac, pr))