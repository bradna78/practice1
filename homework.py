#1 
# word_list = ['apple', 'watch', 'apolo', 'star', 'abocado']
# result_list = []
# for i in word_list:
#     if i[0] == 'a':
#         result_list.append(i)
# print(result_list)

# result = [i for i in word_list if i[0] == 'a']
# print(result)

#2
items = ['오메가3', None, '비타민C500',None,'홍삼절편']
result_list = []
for i in items:
    if i == None:
        result_list.append('')
    else:
        result_list.append(i)
print(result_list)

result = [i if i != None else '' for i in items]  # is not  !=
print(result)

