dogs = ["Rex", "Max", "Teddy"]

items = ""
for dog in dogs:
    items = items + f"<li>{dog}</li>"

page = f"""<h1>Good dogs: {len(dogs)}</h1>
<ul>{items}</ul>"""                     # three quotes = text over many lines

with open("dogs.html", "w") as file:
    file.write(page)
