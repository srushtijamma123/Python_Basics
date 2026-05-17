Number = int(input("Enter any Number ="))
temp = Number
power = 0
while Number > 0:
    rem = Number % 10
    power = rem ** 3 + power
    Number = Number // 10
if temp == power:
   print("Number is Armstrong")
else:
    print("Number is not Armstrong")
    