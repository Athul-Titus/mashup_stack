#Library system

def is_valid_title(title):
    return title.replace(" ", "").isalpha()

def is_valid_year(year):
    return year.isdigit() and len(year) == 4 and (year.startswith("19") or year.startswith("20"))


try:
        
        title = input("Enter the  book title: ")
        if not is_valid_title(title):
            raise ValueError("Error: Book title must contain only alphabets and spaces.")
        
        
        year = input("Enter the  publication year : ")
        if not is_valid_year(year):
            raise ValueError("Error: Year must be a 4-digit number starting with '19' or '20'.")
        
        
        print(f"\n Book '{title}' (Published in {year}) has been added to the library.")
    
except ValueError as e:
        print(e)
    
finally:
        print("\nThank you for using the Mini Library System.")

