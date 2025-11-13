from fastapi import FastAPI
from pydantic import BaseModel
import uvicorn
import json

app = FastAPI()

list_of_letters = ["a","b","c","d","e","f","g","h","i","j","k","l","m","n","o","p","q","r","s","t","u","v","w","x","y","z"]

@app.get("/test")
def test():
    return {"msg" : "hi from test"}


@app.post("/caesar")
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
    return {"encrypted text" : encryption_message}

@app.post("/fence")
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
    return {"encrypted text" : encryption_message}


@app.get("/decrypted_caser")
def decrypt_caesar(encrypted_file):
    decryption_message = ""
    count = 0
    for i in range(len(encrypted_file)):
        for letter in range(len(list_of_letters)):
            if count >= len(list_of_letters):
                count -= 26
            if encrypted_file[i] == list_of_letters[letter]:
                decryption_message += list_of_letters[letter - 2]
                count += 1
    return {"decrypted_text" : decryption_message}

@app.get("/decrypted_fence")
def decrypt_fence(encrypted_file):
    count = 0
    decryption_message = ""
    half_index = len(encrypted_file) // 2
    first_half = encrypted_file[: half_index]
    second_half = encrypted_file[half_index:]
    for i in range(half_index):
        decryption_message += first_half[count]
        if i < len(second_half):
            decryption_message += second_half[count]
        count += 1
    if len(decryption_message) < len(encrypted_file):
        decryption_message += encrypted_file[half_index]
    return {"decrypted_text" : decryption_message}