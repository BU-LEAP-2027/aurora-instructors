def is_puppy(age):
    return age < 2


def find_puppies(dogs):
    puppies = []
    for dog in dogs:
        if is_puppy(int(dog["age"])):
            puppies.append(dog["name"])
    return puppies
