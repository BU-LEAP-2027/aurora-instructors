from page import build_page

with open("page.html", "w", encoding="utf-8") as file:
    file.write(build_page())

print("Now open page.html in your browser")
