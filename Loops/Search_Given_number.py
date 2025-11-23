num = [1,2,5,6,9,8,76,54,43]

x = 54
i=0
while i<len(num):
    if(num[i]==x):
        print("Found atindex ", i)
        break
    else:
        print("Finding...")
        i=i+1