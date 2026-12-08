# Samantha Vasquez 
# CMP 131: Week 9, Lab 1
# Program 1: Kinetic Energy
# December 6th, 2026

# Part 2: Create the Main Function
def main():
    print(f'~~~ Kinetic Energy Calculator ~~~')
    object_mass= float(input("Enter the object's mass (in kg): "))
    if object_mass < 0: 
                print(f'ERROR: Mass value is invalid. Please enter a new value.')
                object_mass= float(input("Enter the object's mass (in kg): "))
    object_velocity= float(input("Enter the object's velocity (in seconds): "))
    if object_velocity < 0: 
            print(f'ERROR: Velocity value in invalid. Please enter a new value.')    
            object_velocity= float(input("Enter the object's velocity (in seconds): "))
    calculated_kinetic_energy= kineticEnergy(object_mass, object_velocity)
    print(f"The object's mass is {object_mass:.2f} kilograms.")
    print(f"The object's velocity is {object_velocity:.2f} meters per second.")
    print(f'The calculated kinetic energy is {calculated_kinetic_energy:.2f} joules.')

# Part 1: Create the kineticEnergy Function        
def kineticEnergy(mass, velocity):
    KE= (0.5 * mass * (velocity ** 2))
    return KE

main()