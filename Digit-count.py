start=int(input("Enter the starting term:"))
end=int(input("Enter the last term:"))
digit=int(input("Enter the digit to count:"))
count=0
for num in range(start,end+1):
  rem=1
  copy=num
  while copy > 0:
    rem=copy%10
    copy=copy//10
    if rem==digit:
      count=count+1
print("The digit",digit,"appear",count,"times between",start,"and",end)
