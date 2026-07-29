import secrets

def otp_code(length):
    otp = ''.join(str(secrets.randbelow(10)) for _ in range(length))
    return f"==== 🆗voici le code otp : {otp} de taille {length} ====\n"


while True :
    length = int(input("=========  veillez entrer votre taille de mot de passe OTP ==========\n"))
    print(otp_code(length))