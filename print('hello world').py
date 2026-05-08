try:
    number1 = int(input('Please enter number 1: '))
    number2 = int(input('Please enter number 2: '))
    if number1  % 2 == 1 and number2  % 2 == 1:
            print('both odd')
    elif number1  % 2 == 0 and number2  % 2 == 0:
           print('both even')
    else:
          print ('one odd, one even ')     
except ValueError:
      print('enter a integer')
