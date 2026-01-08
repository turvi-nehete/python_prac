message = 'hello worldd'
print(len(message))
print(message[2:7])
print(message[2:])
print(message.lower())
print(message.upper())
print(message.count('l'))
print(message.find('worl'))
message.replace('world','universe')
message=message.replace('world','universe')

name= 'babli'
# nm = message+ ','+ name +"welcome!"
nm = '{}, {}. Welcome!'.format(message, name)
print(nm)

#f strings
nmm= f'{message},{name.upper()}.Welcome!'

print(dir(name))
print(help(str))
#gives u info of all methods and attributes available 