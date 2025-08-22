                                                   #Multiplication table
print ("*** Welcome to the Multiplication table")
number = input ("Enter a number ")
print('\n')
if not number.isdigit():
    print("Please enter only numbers")
    exit()
print(f"The multiplication table for {number} \n")                                                  
for multiplication_table in range (1,11):
    multiplication_table_for_the_number = int(number) * multiplication_table
    print("--------------------------------------------")
    print(f"{number} x {multiplication_table} = {multiplication_table_for_the_number}")
