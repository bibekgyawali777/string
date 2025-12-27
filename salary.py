
n=int(input("enter num of employee : "))
d1={}
for i in range(n):
    name=input(f"enter name {i+1} of employee : ")
    salary=int(input(f"enter salary {i+1} of employee : "))
    d1[name]=salary
print("orginal salary", d1)
for i in d1: 
    if d1[i] < 30000:
        d1[i]= int(d1[i] * 1.10)
print("salary inc by 10%")
print(d1)
