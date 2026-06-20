#set
frontend = {"Athul","Olivia","Amala"}
backend = {"Arjun","Athul","Arya"}
backend.add("Akshay")
print(backend)
frontend.remove("Amala")
print(frontend)
print("Students common in both the courses : " ,frontend & backend)
print("Students enrolled only in backend : " ,backend -  frontend)
print("Total nb of unique students:" , len(frontend ^ backend))


