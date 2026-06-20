dict = {"frontend" : 4,
        "backend": 2 }
for course , students in dict.items():
    print(f"course : {course} , Students : {students}")

new_dict ={**dict,"fullstack": dict["frontend"]+ dict["backend"]}
print(new_dict)