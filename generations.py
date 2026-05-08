def user_age(year):
    if year < 1946:
        return ('maturist')
    elif year < 1961:
        return ('baby boomer')
    elif year < 1981:
        return ('Gen X')
    else:
        return('Gen Z')
    
yearBorn = int(input('Please enter year born: '))

print(user_age(yearBorn))
