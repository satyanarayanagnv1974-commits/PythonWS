import pandas as pd
s = pd.Series([10,19,26,65,34,78])
print(s.dtype)
print(s.values)
print(s.index)
s.name = "Demo_Series"
print(s.name)
print(s[2:5])
print(s.iloc[[1,2,3]])
my_index = ["India","USA","Russia","Iraq","Iran","Brazil"]
s.index = my_index
print(s.loc[["USA","Iran"]])
print(s)
print(s.loc['Iraq':'Brazil'])