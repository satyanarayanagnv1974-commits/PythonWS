names = ["One", "Four", "Five", "Six","eight","Four", "One","eight"]
names_list = list()

my_set = set()
my_set.update(names)

#print(my_set)

for name in my_set:
    if name in names:
        names_list.append(name)
        names_list.sort()
print(names_list)
    # nums = names.count(name)
    # if(nums == 1):
    #     print(name)
        
    #print(f"{name}: {nums}")