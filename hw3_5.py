web_dev = ["Ravi", "Meera", "John"]
data_science = ["Asha", "Liam", "Noah"]
ui_ux = ["Maya", "Leo", "Nina"]
all_participants = [web_dev, data_science, ui_ux]
web_dev.append("Tina")

data_science.insert(1, "Arjun")

ui_ux.pop()

data_copy = data_science.copy()
data_science.clear()

print("First two from Web Dev:", web_dev[:2])

name_lengths = [len(name) for name in data_copy]
print("Length of each name in copied Data Science list:", name_lengths)

found = "Asha" in web_dev or "Asha" in data_copy or "Asha" in ui_ux
print("Is 'Asha' present?", found)

firsts = (web_dev[0], data_copy[0], ui_ux[0])
print("First participant from each:", firsts)
