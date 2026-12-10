# Samantha Vasquez
# CMP 131: Week 9, Lab 1
# Program 2: Celsius Temperature Table
# December 6th, 2026

# Part 1: Create the celsius Function  
def celsius(F):
    C = (5/9 * (F - 32))
    return C

# Part 2: Create the Main Function 
def main():
    print(f'~~~ Temperature Converter ~~~')
    print(f'\nFahrenheit\tCelsius')
    print(f'-----------------------')
    
# Part 3: Loop Requirements
    for temp in range(0, 21):
        celsius(temp)
        returned_celsius= celsius(temp)
        for row in range(1):
            for col in range(1):
                print(f'{temp}\t\t{returned_celsius:.2f}')
        
main()
 