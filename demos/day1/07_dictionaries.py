ideas_for_dog_names = ["Rex", "Max", "Teddy", "Bella", "Zhakhangir Jr."]
bad_dog_candidate_names = ["Whiskers", "Mittens", "Tabby", "Zhakhangir Jr."]

# A special type of lists is a dictionary -- instead of using indexes, use keys that you have defined
good_or_bad_name = {
    "good names":   [],
    "bad names":    [],
    #^ a key        ^^ a value that you may change or add to (in this case, an empty list)
}

for candidate_name in ideas_for_dog_names:
    if candidate_name in bad_dog_candidate_names:
        good_or_bad_name["bad names"].append(candidate_name)
    else:
        good_or_bad_name["good names"].append(candidate_name)

print(good_or_bad_name)
