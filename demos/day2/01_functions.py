# def = teach Python a new word. Nothing happens until somebody calls it
def dog_years(age):
    return age * 7


print(dog_years(3))
print(dog_years(5))

rex = dog_years(3)              # return hands the answer back, so we can keep it
print(rex + 1)
