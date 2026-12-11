from core.intelligence import OsirisAI

ai = OsirisAI()

print(ai.introduce())

while True:
    message = input("Tú: ")

    if ai.normalize_message(message) == "salir":
        print("¡Hasta pronto!")
        break

    response = ai.respond(message)

    print(f"{ai.name}: {response}")