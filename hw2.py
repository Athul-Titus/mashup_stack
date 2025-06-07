para = '''python is simple.it is easy to learn 
and widely used program.
This course is beginner friendly.  '''
length = len(para)
print("Length of the paragrapg is : ",length)
print("The first character of the paragraph is :",para[0])
print('The last character is :',para[-1])
preview = para[:50]
print("The priview is :",preview)
replaced_para = para.replace('python',"PYTHON")
print("The paragrah with python replaced is :",replaced_para)
print("the paragraph in lower case : \n",para.lower())
stripped_para = para.strip()
print("the white space removed paragraph is :\n",stripped_para)
word =stripped_para.split()
print("list of words is :",word)

if "course" in para:
    print("the course is found in the paragraph")
else:
    print("The course is not found in the paragraph")

word_count = len(word)
message = "the course description is {} characters long and has {} words"
print(message.format(length , word_count))        