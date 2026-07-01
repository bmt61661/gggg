word = input("Enter Your Word ")

char = input("Enter your charetar ")

i = 0

count = 0

while i < len(word):
    if word [i] == char:
        count = count + 1

    i = i + 1

print(count)