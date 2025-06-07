import string
sentence =input("Enter a sentence")
print(sentence.title())
print(sentence.replace(" ","_"))
translator = str.maketrans('','',string.punctuation)
text = sentence.translate(translator)
print(text)
