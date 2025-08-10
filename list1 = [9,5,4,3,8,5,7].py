list1 = [9,5,4,3,8,5,7]  
list1.remove(5)
print("Modified list after removing first 5:", list1)  

# Convert each number to string and join them
joined_number1 = int(''.join(map(str, list1)))  # Fixed: removed comma inside quotes
print("First joined number:", joined_number1)

# Insert 5 back at position 1
list1.insert(1, 5)  # Fixed: changed 'list' to 'list1'
print("List after reinserting 5:", list1)

# Remove the element at index 5
list1.pop(5)  # This removes the second 5 (now at index 5)
print("List after pop(5):", list1)

joined_number2 = int(''.join(map(str, list1)))  # Fixed: removed comma inside quotes
print("Second joined number:", joined_number2)

if (joined_number1 > joined_number2):
     print(joined_number1, "joined_number1 is greater") 
else:
    print(joined_number2, "joined_number2 is greater")  


#task list function 

def sorting(n):
     list1 = [9,5,4,3,8,5,2] 
     list1.pop(n) 
     return list1

number1 = sorting(1)
num1=int("".join(map(str, number1)))

number2 = sorting(5)
num2=int("".join(map(str, number2)))

if num1 > num2:
    print(num1,"is greater than",num2)
else:
     print(num2,"is greater than",num1)


x= "Prem nawale"

dict ={}
for i in x:
     if i not in dict:
          dict[i]=1
     else:
          dict[i]+=1
          print(dict)


