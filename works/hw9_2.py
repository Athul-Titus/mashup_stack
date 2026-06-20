#customer feed back system

try:
    name = input("Enter your name: ").strip()
    feedback = input("Enter your feedback: ").strip()

    if not name or not feedback:
        raise ValueError("Name and feedback cannot be empty.")

    print(f"\nThank you, {name}, for your feedback!")
    print(f"Your feedback: \"{feedback}\"")

except ValueError as ve:
    print("Error:", ve)

finally:
    print("Feedback process completed.")
