print("*********** Calulator ***********\n")
num1 = float(input("Enter your number 1:: "))
num2 = float(input("Enter your number 2:: "))

op = str(input("enter requirement (+,-,/,*):: "))
if op == "+":
  print("Result is : ", (num1 + num2))
if op == "-":
  print("Result is : ", (num1 - num2))
if op == "*":
  print("Result is : ", (num1 * num2))
if op == "/":
  print("Result is : ", (num1 / num2))
else:
  print("karna kya chahte ho bhai")

print("Thank you for using our calculator")
