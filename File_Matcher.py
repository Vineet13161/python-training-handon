p1 = {
    "age": 25,
    "hobbies": ["reading","eating out", "travelling"]
}

def build_profile():
    profile = {
    "age": 0,
    "hobbies": []
    }
    p_age = int(input("Enter age :"))

    profile["age"] = p_age
    
    while(True):
        hobby = input("Enter a hobby :")
        profile["hobbies"].append(hobby)
        more = input("Enter a y for more hobbies or n to stop")
        if more=='n':
            break
        print(profile)
    return profile

build_profile()