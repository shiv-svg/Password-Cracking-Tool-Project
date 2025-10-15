import hashlib

password = "*take any password from wordlist*"
hash_object = hashlib.md5(password.encode())
print("MD5 Hash:", hash_object.hexdigest())