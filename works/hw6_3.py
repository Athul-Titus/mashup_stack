
def count_vowels(s):
    vowels = "aeiouAEIOU"
    count = 0
    for char in s:
        if char in vowels:
            count += 1
    return count     

string = input("Enter the string")
print(f"The vowels in {string} is :",count_vowels(string))