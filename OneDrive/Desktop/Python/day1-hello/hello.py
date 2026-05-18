# Day 1 - Getting to know Python again

# Two things happening here:
# input("What is your name? ") — prints that question on the screen and waits for the user to type something and press Enter. Whatever they type comes back as text.
# name = — that text gets stored in a variable called name. Think of a variable like a labeled box:
name = input("What is your name? ")

# Same idea — user types their age, it gets stored in a variable called age. One important thing: input() always gives you text, even if the user types a number. So age is currently the text "25", not the number 25. This matters in the next line.
age = input("How old are you? ")

# The f before the quote makes it an f-string — a smart string that lets you drop variables directly inside {}. So if name = "Arif" and age = "21", this prints:
# Without the f it would literally print Hey {name}! You are {age} years old. — just the raw text with curly braces. The f is what makes it dynamic.
print(f"Hey {name}! You are {age} years old.")

# This is the most interesting line. Remember how age is text, not a number? You can't do math on text. Try adding "21" + 10 and Python will throw an error.
# So int(age) converts the text "21" into the actual number 21. Then + 10 adds 10 to it. The whole thing int(age) + 10 happens inside the {} and the result gets dropped into the string.
print(f"In 10 years you will be {int(age) + 10} years old.")

# 
# Day 1 - Getting to know Python again

name = input("What is your name? ")
age = input("How old are you? ")

print(f"Hey {name}! You are {age} years old.")
print(f"In 10 years you will be {int(age) *2} years old.")