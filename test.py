from passlib.hash import bcrypt

pwd = input("Enter password")
encypted_pwd = bcrypt.hash(pwd)
decrypted_pwd = bcrypt.verify(pwd, encypted_pwd)
print(f'Encrypted Password: {encypted_pwd}')
print(f'Descrypted Password: {decrypted_pwd}')
