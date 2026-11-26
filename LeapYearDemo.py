leap_year_list = list()
non_leap_year_list = list()
for input_year in range(1992, 2101):
    if(input_year % 4 == 0 and input_year % 100!= 0 or input_year % 400 == 0):
        leap_year_list.append(input_year)
    elif((input_year % 4 == 0) and (input_year % 400!= 0)):
        non_leap_year_list.append(input_year)
    else:
        non_leap_year_list.append(input_year)
print(f"Leap Years:::: {leap_year_list}")
print(f"Non Leap Years:::: {non_leap_year_list}")