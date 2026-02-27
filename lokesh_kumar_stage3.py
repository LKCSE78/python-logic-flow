name,m1,m2,m3=input(),int(input()),int(input()),int(input())
total=m1+m2+m3
print("Name:",name) 
print("Total Marks:",total,"/300")
print("Percentage:",(total/300)*100)
if(total/300)*100 >= 75:
    print("Grade: A")
elif(total/300)*100 >= 60:
    print("Grade: B")
elif(total/300)*100 >= 40:
    print("Grade: C")
else:
    print("Grade: F")
