import pandas as pd
import numpy as np

ds = pd.read_csv("Crop and fertilizer dataset.csv")

ds1 = ds.copy()

District_Namelist1 = list(ds1['District_Name'].unique())
Soil_colorlist2 = list(ds1['Soil_color'].unique()) 
Croplist2 = list(ds1['Crop'].unique())

#3 prepare the data
  # label encoding
from sklearn.preprocessing import LabelEncoder

Le = LabelEncoder()
ds['District_Name'] = Le.fit_transform(ds['District_Name'])
ds['Soil_color'] = Le.fit_transform(ds['Soil_color'])
ds['Crop']  =Le.fit_transform(ds['Crop'])
print(ds.columns)
ds.drop('Link', axis = 1 , inplace = True)        

print(ds)
X = ds.iloc[: , :-1]
Y = ds.iloc[: , -1]

from sklearn.model_selection  import train_test_split

X_train , X_test , Y_train , Y_test = train_test_split(X , Y , test_size = 0.2 , random_state = 0)




from sklearn.tree import DecisionTreeClassifier


model4 = DecisionTreeClassifier(criterion = 'entropy',max_depth= 23 , random_state = 42)
model4.fit(X_train , Y_train)
Predict = model4.predict(X_test)

from sklearn.metrics import accuracy_score

acc = accuracy_score(Y_test , Predict)
print(acc)




def process_input( val1,val2,val3 ,val4 ,val5 ,val6 ,val7 ,val8 ,val9):
    # Example operation: multiply by 10
    try:
       vals = [float(val1), float(val2), float(val3), float(val4), float(val5),
                float(val6), float(val7), float(val8), float(val9)]
       pred = model4.predict([vals])
       return str(pred[0])
    except (TypeError, ValueError):
        return None