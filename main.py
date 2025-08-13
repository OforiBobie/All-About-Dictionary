student_data=[
    {"id":1,"name":"Alice","subject":"Maths"},
    {"id":2,"name":"Ofori","subject":"Science"},
    {"id":3,"name":"Obenewa","subject":"Creative Arts"},
    {"id":4,"name":"Domfe","subject":"Computing"},
    {"id":5,"name":"Peter","subject":"Maths"},
    {"id":6,"name":"Peter","subject":"Maths"},
]
#remove duplicates
unique_students=[]
seen=set()
for student in student_data:
    #convert the dictionary into a tuple
    student_tuple=tuple(student.items())
if student_tuple not in seen:
    seen.add(student_tuple)
    #add the values into the dictionary
    unique_students.append(student)
    print(student)
for s in unique_students:
    print(s)