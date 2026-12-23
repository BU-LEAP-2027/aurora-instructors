ideas_for_dog_names = ["Rex", "Max", "Teddy", "Bella", "Zhakhangir Jr."]
bad_dog_candidate_names = ["Whiskers", "Mittens", "Tabby", "Zhakhangir Jr."]

for candidate_name in ideas_for_dog_names:  # this is called a for loop -- go over elements in list
    if candidate_name in bad_dog_candidate_names:
        print(f"do you really think that {candidate_name} is a good name?..")
    else:
        print(f"{candidate_name} is a good name!")
