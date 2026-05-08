def check_odd_even(a,b):
    if a % 2 == 1 and b  % 2 == 1:
           return 'both odd'
    elif a  % 2 == 0 and b  % 2 == 0:
           return'both even'
    else:
         return 'one odd, one even' 
    
number1 = int(input('Please enter number 1: '))
number2 = int(input('Please enter number 2: '))

print(check_odd_even(number1, number2))