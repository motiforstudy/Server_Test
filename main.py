from fastapi import FastAPI
import uvicorn
import json

app = FastAPI()

list_of_letters = ["a","b","c","d","e","f","g","h","i","j","k","l","m","n","o","p","q","r","s","t","u","v","w","x","y","z"]


# @app.POST("/")
def make_the_caesar_encryption(user_message):
    encryption_message = ""
    count = 0
    for i in range(len(user_message)):
        for letter in range(len(list_of_letters)):
            if count >= len(list_of_letters):
                count -= 26
            if user_message[i] == list_of_letters[letter]:
                encryption_message += list_of_letters[letter + 2]
                count += 1
    return encryption_message

# @app.POST("/")
def make_the_fence_encryption(user_message):
    encryption_message = ""
    remove_all_spaces = ""
    temp_even_index = ""
    temp_not_even = ""
    for item in user_message:
        if item in list_of_letters:
            remove_all_spaces += item
    for i in range(len(remove_all_spaces)):
        if i % 2 == 0:
            temp_even_index += remove_all_spaces[i]
        else:
            temp_not_even += remove_all_spaces[i]
    encryption_message += temp_even_index
    encryption_message += temp_not_even
    return encryption_message


# @app.Get("/")
def decrypt_caesar(encrypted_file):
    encryption_message = ""
    count = 0
    for i in range(len(encrypted_file)):
        for letter in range(len(list_of_letters)):
            if count >= len(list_of_letters):
                count -= 26
            if encrypted_file[i] == list_of_letters[letter]:
                encryption_message += list_of_letters[letter - 2]
                count += 1
    return encryption_message

#@app.GET("/")
def decrypt_fence(encrypted_file):
    encryption_message = ""
    temp_even_index = ""
    temp_not_even = ""
    for i in range(len(encrypted_file)):
        encryption_message += encrypted_file[i]



    # count = 0
    # encryption_message = ""
    # half_index = len(encrypted_file) // 2
    # for i in range(half_index):
    #     encryption_message += encrypted_file[count]
    #     encryption_message += encrypted_file[half_index + count]
    #     count += 1
    return encryption_message

h = make_the_caesar_encryption("hello")
print(h)
x = decrypt_caesar(h)
print(x)
y = make_the_fence_encryption("world")
print(y)
z = decrypt_fence(y)
print(z)