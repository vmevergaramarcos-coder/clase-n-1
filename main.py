meme_dict = {
            "cringe": "Algo excepcionalmente raro o embarazoso",
            "lol": "Una respuesta común a algo gracioso",
            "xd":"Yo tampoco se que es",
            "bld":"amigo,conocido,",
            "noob":"malo en jueguitos",
            }
for i in range(5):
    word = input("Escribe una palabra que no entiendas")
    word = word.lower()
    
    if word in meme_dict.keys():
        print(meme_dict[word])
        # ¿Qué debemos hacer si se encuentra la palabra?
    else:
        print("no contengo esa palabra")
        s=input("me podrias decir la palabras que acabas de ingresar?")
        meme_dict[word] = s

print(meme_dict)
        # ¿Qué hacer si no se encuentra la palabra?
