numbers=[]
for  i in range(1,11):
    numbers.append(i)
print(numbers)    
     

numbers.insert(0,0)
print(numbers)

numbers.sort()
print(numbers)

numbers.reverse()
print(numbers)

last_num=numbers.pop()
print(last_num)
print(numbers)

position=numbers.index(5)
print(position)

numbers.clear()
print(numbers)