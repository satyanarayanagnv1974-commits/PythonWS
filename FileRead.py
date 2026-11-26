# with open("music.txt","r") as file:
#     lineList = []
#     for line in file:
#         lineList = file.read().split()
#         print(lineList)
from collections import Counter
try:
    with open('source.txt', 'r',encoding='utf-16') as source_file:
        items = source_file.read().split(" ")
        items_count = Counter(items)
        print(items_count)
except FileNotFoundError:
        print("I/O Exception")
# try: 
#     with open('target.txt', 'w', encoding='utf-16') as target_file:
#         for line in source_file:
#             target_file.write(line)
# except FileNotFoundError:
#     print("I/O Exception")
# except FileExistsError:
#     print("I/O Exception")