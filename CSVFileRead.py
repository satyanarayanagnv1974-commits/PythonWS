import pandas as pd
df = pd.DataFrame(pd.read_csv("sample-employees.csv"))
print(df.iloc[1:3,:6])
print(df[["employee_id","name","department"]])
print(df.drop("manager_id",axis =1))
print(df.shape)
df["salary"] = df["salary"] + 5000
df.rename(columns = {"name":"employee_name"},inplace = True)
print(df["department"].value_counts)
print(df.isnull().sum()) 
#print(df.dropna())
df = df.replace({"location": {"Berlin": "Kolkata"}})
df = df.replace({"name": {"Sofia Khan": "Sofiya Khan"}})
df_duplicate = df[df.duplicated()]
print(f"DF Duplicae:::: {df_duplicate}")
print(df)