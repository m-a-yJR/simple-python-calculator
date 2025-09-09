print('Welcome to Simple Calculator.')

print("1  Addition")
print("2  Subtraction")
print("3  Multiplication")
print("4  Division")
print('5  Exponentiation')


process = input('Choose a number from 1-5: ')
process = int(process)

firstNumber = input("First Number: ")
firstNumber = float(firstNumber)

secondNumber = float(input("Second Number: "))
secondNumber = float(secondNumber)

if process == 1:
    firstNumber + secondNumber
elif process == 2:
    firstNumber - secondNumber
elif process == 3:
    firstNumber*secondNumber
elif process == 4:
    firstNumber / secondNumber
elif process == 5:
    firstNumber ** secondNumber
else:
    print('Unknown Value Chosen')

answer = firstNumber (process) 
print("Final Answer:", process)