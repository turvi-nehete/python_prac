# Write a Python program that prints a famous quote, ensuring the quote and the author's name 
# are properly formatted with the use of quotation marks and escape characters. 
# Albert Einstein once said, "Imagination is more important than knowledge." 
# 1. Use proper use of quotes and escape sequences (\"). 
# 2. Use string variables to store the quote and author separately. 

quote = input("enter the quote")
author = input("enter the name of the author")

nm = '{} once said, "{}."'.format(author, quote)
# nm=author + "once said, \"" + quote +".\""
print(nm)

#with escape seq
quote = "Imagination is more important than knowledge"
author = "Albert Einstein"

statement = author + " once said, \"" + quote + ".\""
print(statement)
