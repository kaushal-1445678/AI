# n=[10,20,30,40,50,10]
# n[1]=100
# print(n)
# print(n[:3])
# print(n[-3:])
# print(n[::-1])
# print(f"length is {len(n)} and max is {max(n)} and min is {min(n)} and sum is {sum(n)} and avg is {sum(n)/len(n)}")

# print(100 in n)
# n.append(78)
# n.extend([89,18])
# n.sort()
# n.remove(30)
# n.insert(1,24)
# n.remove(89)
# n.pop()
# n.reverse()
# print(n.count(10))
# print(n.index(10))
# d=n.copy()
# del d[0]
# d+[60]
# print(d*2)
# print(n.clear())

# num=[10,20,30,40,50,10,87]

# even=[n for n in num if n%2==0]
# print(even)
# odd=[n for n in num if n%2!=0]
# print(odd)

# squares=[n*n for n in num]
# print(squares)

# odd_Even=['Even'  if n%2==0 else 'odd'for n in num ]
# print(odd_Even)

# sort=sorted(num)
# print(sort)

# num.sort()
# print(num)

# for index,value in enumerate(num):
#     print(index,value)

# matrix = [
#     [1, 2, 3],
#     [4, 5, 6],
#     [7, 8, 9]
# ]
# total=0
# flattened=[]
# for index,row in enumerate(matrix):
#     print(f"row{index+1}={sum(row)}")

#     for value in row:
#         total+=value
#         flattened.append(value)

# print(total)
# print(flattened)

numbers=[10,20,10,20,45,40]
# unique=[]
# print(numbers)
# for number in numbers:
#     if number not in unique:
#         unique.append(number)

# print(unique)
result=numbers.clear()
print(numbers)
print(result)



