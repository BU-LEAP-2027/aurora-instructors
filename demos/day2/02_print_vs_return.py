def shout(name):
    print(name.upper())         # shows it on the screen, hands nothing back


def louder(name):
    return name.upper()         # hands it back, shows nothing


a = shout("Rex")
b = louder("Rex")
print(a)                        # any idea of what happens here?
print(b)
