# Samantha Vasquez
# CMP 131: Week 9, Lab 1
# Program 3: Future Value 
# December 6th, 2026

# Part 2: Create the Main Function
def main():
    print(f'~~~ Future Value Calculator ~~~')
# Part 3: Present Value Input
    present_value= float(input('Enter the amount currently in the account: '))
    if present_value < 0:
        print(f'ERROR: Account value is not valid, Please enter a new value.')
        present_value= float(input('Enter the amount currently in the account: '))
# Part 4: Monthly Interest Rate Input
    interest= float(input('Enter the monthly interest rate (as a percentage, not negative): '))
    interest= interest/100
    if interest < 0:
        print('ERROR: Value is not valid, Please input new value.')
        interest= float(input('Enter the monthly interest rate (as a percentage): '))
# Part 5: Number of Months
    number_months= int(input('Enter the number of months the money will remain in the account (must be more than 0): '))
    if number_months < 0: 
        print('ERROR: Value is not valid, Please input new value.')
        number_months= int(input('Enter the number of months the money will remain in the account (must be more than 0): '))
    future_value= futureValue(present_value, interest, number_months)
    print(f'The present value in the account is ${present_value:.2f}.')
    print(f'The monthly interest rate for the account is {interest}%.')
    print(f'The number of months the money will remain in the account is {number_months}.')
    print(f'The future value of the account will be ${future_value:.2f}.')

# Part 1: Create the futureValue Function        
def futureValue(P, i, t):
    F = (P * ((1 + i)** t))
    return F

main()