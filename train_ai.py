import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import pickle

data = {
    'report_count': [42, 5, 18, 2, 30, 12, 1, 25, 35, 3],
    'upi_count': [5, 1, 3, 1, 4, 2, 1, 3, 5, 1],
    'location_changes': [8, 1, 4, 0, 7, 2, 0, 5, 9, 1],
    'risk': [2, 0, 1, 0, 2, 1, 0, 2, 2, 0]
}
df = pd.DataFrame(data)
X = df[['report_count','upi_count','location_changes']]
y = df['risk']
model = RandomForestClassifier()
model.fit(X, y)
pickle.dump(model, open('risk_model.pkl','wb'))
print("Model Trained! Done")