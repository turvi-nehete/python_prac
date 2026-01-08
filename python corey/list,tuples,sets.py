#lists
courses=['history','math','physics','comps']
courses2=['art','home sci']
print(courses)
print(len(courses))
print(courses[-2])
print(courses[0:2])# from 0 to 1 , 2 not included
print(courses[:3])
print(courses[2:])

#courses.append(0,'art')#art will inserted in the begining
courses.append( courses2)
print(courses)
print(courses[0])#courses2 is the first index

courses2.extend(courses2)
print(courses[0])
courses.remove('math')
popped =courses.pop()#removes last vlaue from the list
courses.reverse()


#sorting list
courses.reverse()
courses.sort()
courses.sort(reverse=True)
sorted_courses =sorted(courses)#doesnt alter the original list 

nums=[9,4,7,3,8,2]
nums.sort()
nums.sort(reverse=True)
print(min(nums))
print(max(nums))
print(sum(nums))
print(courses)
print(courses.index('history'))
print('art' in courses)

for course in courses:
    print(course)
print('-----------------------')
for index, course in enumerate(courses, start=1):
    print(index,course)

courses_str=','.join(courses)#creates list to string
new_list= courses_str.split(' - ')#converts string back to list
print(courses_str)
print(new_list)

#tuples- list of values you know arent going to change then we use tupple

tuple1=(1,2,3,4,5,6,7)
tuple2=tuple1
print(tuple1)
print(tuple2)

#tuple1[0]='art'   GIVES YOU ERROR, not the case in list , if u change then alllowed bith get changed as they both have same object

#sets
coursess={'history','math','physics','comps','math'}
cour={'history','math','arts','design'}
print(coursess)#order chnages with each execution, removes duplicates
print('math' in coursess)
print(coursess.intersection(cour))
print(coursess.difference(cour))#which are in coursess but not in cour
print(coursess.union(cour))

#empty lists
emp_list=[]
emp_list=list()

#empty tuples
empty_tuple=()
empty_tuple=tuple()

#empty sets
empty_set={}#THIS IS A DICTIONARY
empty_set=set()
