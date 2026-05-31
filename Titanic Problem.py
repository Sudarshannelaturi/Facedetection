import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier

train = pd.read_csv(r"C:\Users\sudar\Downloads\titanic\train.csv")
test = pd.read_csv(r"c:\users\sudar\Downloads\titanic\test.csv")
 

women = train.loc[train.Sex == 'female']['Survived']
rate_women = sum(women)/len(women)

 
men = train.loc[train.Sex == 'male']['Survived']
rate_men = sum(men)/len(men)

print(rate_women)
print(rate_men)

y = train["Survived"]
features = ["Pclass","Sex","SibSp","Parch"]
X = pd.get_dummies(train[features])
X_test = pd.get_dummies(test[features])

model = RandomForestClassifier(n_estimators=100, max_depth=5, random_state=1)
model.fit(X, y)
predictions = model.predict(X_test)

output = pd.DataFrame({'PassengerId': test.PassengerId, 'Survived': predictions})
output.to_csv(r"c:\users\sudar\Downloads\titanic\submission.csv", index=False)
print("Your submission was successfully saved!")