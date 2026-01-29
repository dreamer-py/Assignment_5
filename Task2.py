lis=[]
for i in range(1,11):
    lis.append(i)
print(f"Original list: {lis}")
li1=lis[:5]
print(f"Extracted first five elements: {li1}")
rev=li1[::-1]
print(f"Reversed extracted elements: {rev}")