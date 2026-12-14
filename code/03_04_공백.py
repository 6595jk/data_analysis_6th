# 대문자

word = "rEAdy"

print(word.upper())  # READY
print(word.lower())  # ready
print(word.title())  # Ready

word1 = "Fault"
word2 = "FAULT"

print(word1 == word2)  # False
print(word1.lower() == word2.lower())  # True

word3 = "ABC"
word4 = "abc"
word5 = "Abc"

print(word3.isupper())  # True
print(word4.isupper())  # False
print(word5.isupper())  # False

print(word3.islower())  # False
print(word4.islower())  # True
print(word5.islower())  # False

ready = ["2025", "01", "15"]
joined_ready = "-".join(ready)
print("-로 합치기:", joined_ready)

my_list = "2025/01/15"
splited_list = my_list.split("/")
joined_list = "-".join(splited_list)
print(joined_list)

code = "1, NORMAL ,25.3"
splited_code = code.split(",")

stripped_code = splited_code[1].strip().lower()
print(stripped_code)
