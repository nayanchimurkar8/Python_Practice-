# arr=[10,20,30,40,50]
# num=int(input("Enter a no:"))

# found=False
# for i in range(len(arr)):
#     if arr[i]== num:
#         print("found the no in:",i)
#         found = True
#         break
# if found==False:
#         print("The no. is not present")



students=["Nayan","om","parth","sam"]
name=input("Enter name:")
found =False
for i in range(len(students)):
     if students[i]==name:
          print("find the name:",i)
          found=True
          break
if found==False:
    print("Name is not present")