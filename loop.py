word=input("Please enter some text:")
vowels="aeiouy0123456789 ?"
for letter in word.lower():
    if letter not in vowels:
        print(letter)