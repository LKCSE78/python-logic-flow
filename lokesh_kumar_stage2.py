n,m,k=int(input()),int(input()),input()
if(k=='+'):
    result = n+m
    print("Result:", result)
elif(k=='-'):
    result = n-m
    print("Result:", result)
elif(k=='*'):
    result = n*m
    print("Result:", result)
elif(k=='/'):
    result = n/m
    print("Result:", result)
if(result>0):
    print("Positive")
elif(result<0):
    print("Negative")
else:
    print("Zero")