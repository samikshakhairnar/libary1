numbers=[]
number_of_members=int(input("enter the total no of members"))
for i in range(number_of_members):
    no_of_books=int(input(f"enter the no of books for member{i+1}:="))
    numbers.append(no_of_books)

print(numbers)
a=sum(numbers)
average=a/number_of_members
print(average)


for i in range(len(numbers)):
    count = 0
    for j in range(len(numbers)):
        if numbers[i] >= numbers[j]:
            count += 1

    if count == len(numbers):
        print("Highest =", numbers[i])


for i in range(len(numbers)):
    count = 0
    for j in range(len(numbers)):
        if numbers[i] <= numbers[j]:
            count += 1

    if count == len(numbers):
        print("Lowest =", numbers[i])                

count=0
for i in range(number_of_members):
     if numbers[i]==0:
        count=count +1

print("the no of personn we not borrow any book",count)          
          

mode=max(set(numbers),key=numbers.count)
print("the frequency is:",mode)

mode=numbers[0]
max_count=0
for i in numbers:
   count=numbers.count(i)
   if count> max_count:
       max_count=count
       mode=i 
print("the mode is",mode)