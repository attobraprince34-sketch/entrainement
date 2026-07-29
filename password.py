from getpass import getpass

correct_password = "prince@123"

password = getpass("Entre ton mot de passe: ")
if password == correct_password:
    print("Accès autorisé")
else :
    print("Accès refusé")