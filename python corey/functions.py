def hello(greeting, name='you'):
    return'{},{}'.format(greeting,name)
#so if u dont pass the value of name then it will take the default value that is you

print(hello('hi'))
print(hello('hi', name='tibby'))

def student_info(*args, **kwargs):
    print(args)#tuples
    print(kwargs)#dictionary

student_info('math','art',name='john', age=222)

courses=['math','art','science']
info={'name':'Johnny', 'age':'222'}

student_info(courses, info)
student_info(*courses, **info)


