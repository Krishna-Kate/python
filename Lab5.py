# String operations: length, finding substring, find character, 
# string compare, string reverse string concatenate etc.

str1=input("Enter First string:")
str2=input("Enter Second String:")
Substring=input("Enter the substring to Find:")
char = input("Enter charcater to Find:")

# find Len of String
print("Len of String 1:",len(str1))
print("Len of String 2:",len(str2))
print("Len of Substring 1:",len(Substring))
print("Len of char:",len(char))

# Find Substring in String

print("Substring in Str1 :",str1.find(Substring))
print("Substring in Str2 :",str2.find(Substring))

# Search for a character
print("Character in string:",str1.find(char))
print("Character in string:",str2.find(char))

# reverse a string
print("Reverse a str1 :",str1[::-1])
print("Reverse a str2 :",str2[::-1])

str1_reverse = "".join(reversed(str1))
str2_reverse = "".join(reversed(str2))
print("Reverse a str1 using build in function :",str1_reverse)
print("Reverse a str2 using build in function :",str2_reverse)

# concatenate two string 
print("concatenate two string str1 and str2  :",str1 + str2)
print("concatenate two string str2 and str1 :",str2 + str1)