import pandas as pd
marks = {
"Mathematics": 85,
"Science": 90,
"English": 75,
"History": 65,
"Geography": 80,
"Physics": 95,
"Chemistry": 85,
"Arts": 90,
"Social Studies": 75,
"Music": 85,
"Fine Arts": 90
}
s = pd.Series(marks, name = 'Subject_Marks')
print(s)
# print(f"First Condition::: {[(s<=75) & (s>80)]}")
# print(f"Second Condition::: {[(s<=65) & (s>80)]}")
# print(f"Third Condition::: {[(s<60) & (s>100)]}")
# print(f"Fourth Condition::: {[(s<=75) & (s>100)]}")
# print(f"Five Condition::: {[(s<=75) | (s>80)]}")
# print(f"Six Condition::: {[(s<=65) | (s>80)]}")
# print(f"Seven Condition::: {[(s<60) | (s>100)]}")
# print(f"Eight Condition::: {[(s<=75) | (s>100)]}")
print(f"Unary Condition::: {s[~(s>95)]}")