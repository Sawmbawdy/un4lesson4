Number = int(input("Enter the temp you want to check \n"))
sum = 0
temp = Number

while temp > 0:
    digit = temp % 10
    sum += digit ** 3
    temp //= 10

if sum == Number:
    print(Number,"Is an Armstrong temp")
else:
    print(Number,"Isnt' an Armstrong temp")
