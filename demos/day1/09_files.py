# open a file that already exists and read it
with open("dog_names.txt") as file:
    text = file.read()
    print(text)
# no indent anymore -> Python closed the file for us



# create a new file and write to it
with open("best_dog_name.txt", "w") as file:    # "w" = write. Careful: erases what was in the file before!
    file.write("Zhakhangir Jr. ")



import csv      # a toolbox for reading tables
# csv (comma separated values) = a table saved as text with commas between the columns
with open("dogs.csv") as file:
    entire_table_as_dictionary = csv.DictReader(file)   # each row becomes a dictionary, the keys come from the first line
    for row in entire_table_as_dictionary:
        print(row["name"], "loves the", row["favorite_toy"])
