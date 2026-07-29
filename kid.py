import requests

while True:
    name = input("Entrer un nom: ")
    url = f"https://api.dicebear.com/7.X/adventurer/png?seed={name}"
    img = requests.get(url).content
    open("avatar.png","wb").write(img)
    print("Avatar crée")