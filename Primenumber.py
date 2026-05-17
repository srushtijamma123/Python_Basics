Number =  int(input("Enter any number ="))
for i in range(2,Number):
  if Number % i == 0:
    print("Number is not Prime",Number)
    break
else:
    print("Number is Prime")


