student={'name':'tobu', 'age':25 , 'courses':['math','comp']}
print(student.get('phone','not found'))#not found set as default value

student['phone']='47586029858'
student['name']='gobo'# values updated

student.update({'name':'gittu','age':'44'})
print(student)
del student['age'] # or
phone= student.pop('name')

print(len(student))
print(student.keys())
print(student.values())
print(student.items())

for key in student:
    print(key)

for key,value in student.items():
    print(key,value)


#if else
#object identity: is - they have ssame id or same object in memory
a=[1,2,3]
b=[1,2,3]
print(a is b)
print(a==b)
print(id(a))
print(id(b))

# false value:(otherwise all true)
# False
# None
# Zero of any numertic type ie zero and not nay other number it is true
# any empty sequence.Eg- '',(),[]
# any empty mapping.Eg-{}

condition=0

if condition:
    print('evaluated to true')
else:
    print('evaluated false')