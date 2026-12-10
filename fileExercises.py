##Q1. Read the content of history.txt line by line and display it.
def read_file():
    f = open("history.txt", "r")
    for line in f:
        print(line)
    f.close()

##Q2. Count the number of lines that do NOT start with the letter A.
def count_lines():
    f = open("story.txt", "r")
    count = 0
    for line in f:
        if not line.startswith("A"):
            count += 1
    print(count)
    f.close()

##Q3. Count and display the total number of words in a text file.
def count_words():
    f = open("history.txt", "r")
    count = 0
    for line in f:
        words = line.split()
        count += len(words)
    print(count)
    f.close()

##Q4. Display words that contain less than 4 characters.
def display_words():
    f = open("history.txt", "r")
    for line in f:
        words = line.split()
        for word in words:
            if len(word) < 4:
                print(word)
    f.close()

##Q5. Count the complete words "and" and "or".
def count_and_or():
    f = open("history.txt", "r")
    count = 0
    for line in f:
        words = line.split()
        for word in words:
            if word == "and" or word == "or":
                count += 1
    print(count)
    f.close()

##Q6. Count words ending with the letter "f".

def count_f():
    f = open("history.txt", "r")
    count = 0
    for line in f:
        words = line.split()
        for word in words:
            if word.endswith("f"):
                count += 1
    print(count)
    f.close()

##Q7. Count uppercase characters in a text file.
def count_uppercase():
    f = open("history.txt", "r")
    count = 0
    for line in f:
        for ch in line:
            if ch.isupper():
                count += 1
    print(count)
    f.close()

#Q8. Display every character separated by #.
def hash_display():
    f = open("matter.txt", "r")
    text = f.read()
    result = "#".join(text)
    print(result)
    f.close()


#################### 9 same as question 4 (##Q4. Display words that contain less than 4 characters.)########################

#Q10. Create a new file myfile.txt and write the following lines.
f = open("myfile.txt", "w")
f.write("my name is Ahmed\n")
f.write("I have a car and bicycle")
f.close()


##Q11. Write the line "ahmed hussein" to the end of this file.
f = open("myfile.txt", "a")
f.write("\nahmed hussein")
f.close()

##Q12. Read one file line by line and store it in another file line by line.
f1 = open("history.txt", "r")
f2 = open("newfile.txt", "w")
for line in f1:
    f2.write(line)
f1.close()
f2.close()
