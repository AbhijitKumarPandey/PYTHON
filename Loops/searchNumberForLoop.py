nums =[1,4,9,16,25,36,49,64,81,100]
x=49
idx = 0
for val in nums:
    if(val==x):
        print("Number found at idx ", idx)
        break
    idx=idx+1