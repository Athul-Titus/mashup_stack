#dictionary

dict = {
    "python": 3,
    "java": 5,
    "ds": 8 } 


for course, students in dict.items():
    print(f"course: {course} , Students : {students}")

expected_growth ={course : students*2 for course , students in dict.items()}   
print(expected_growth)  