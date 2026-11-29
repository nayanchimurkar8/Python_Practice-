#4. Read a file, split its content into words, and store them in a list.
#i. Print the total number of words.
#ii.print all unique words.
with open("Python_Assignment.py/sample.txt", "r") as file:
    content = file.read()
words = content.split()
print("Total number of words:", len(words))
unique_words = set(words)
print("Unique words:", unique_words)