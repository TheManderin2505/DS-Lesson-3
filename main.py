import pandas as pd 

d = pd.DataFrame({
    "Name":["Sana","Sindhuja","jack","Teddy","A","B","C"],
    "Age":[15,26,12,23,45,12,21],
    "City":["x","Y","Z","Q","R","I","O"]
})

print(d.head()) #prints top 5 rows by default
print(d.head(7))

print(d.info()) #data type and null values
print(d.describe()) #num data
print(d.shape)  #num of rows and columes
print(d["Name"])
print(d[["Name","Age"]])
print(d["Age"].max())
print(d["Age"].mean())

#

data = pd.read_csv("titanic.csv")
print(data.head())
print(data.info())
print(data.describe())
print(data.shape)
print(data["Survived"])

adult = data[data["Age"] > 18]
print(adult.head())
print(adult.shape)

# combining multile conditions

cl2n3 = data[data["Pclass"].isin([2,3])]
print(cl2n3[["Name","Pclass"]].head(50))
print(cl2n3.shape)

cls2_3 = data[(data["Pclass"] == 2) | (data["Pclass"] == 3)]
print(cls2_3[["Name","Pclass"]].head())
print(cls2_3.shape)

#~-~-

m1 = data[(data["Sex"] == "male") & (data["Pclass"] == 1)]
print(m1.head())
print(m1["Fare"].mean()) 

#_-_-_-_
