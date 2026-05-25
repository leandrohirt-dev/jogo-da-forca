import random


DESENHOS = [
    """
       +---+
       |   |
           |
           |
           |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
           |
           |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
       |   |
           |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
      /|   |
           |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
      /|\  |
           |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
      /|\  |
      /    |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
      /|\  |
      / \  |
           |
    =========
    """,
]

PALAVRAS = ["python", "codigo", "terminal", "jogo", "forca"]


def escolher_palavra():
    return random.choice(PALAVRAS)


def montar_palavra(palavra_secreta, letras_corretas):
    palavra_mostrada = ""

    for letra in palavra_secreta:
        if letra in letras_corretas:
            palavra_mostrada += letra
        else:
            palavra_mostrada += "_"

    return palavra_mostrada


def jogar():
    palavra_secreta = escolher_palavra()
    letras_corretas = []
    letras_usadas = []
    tentativas = 6

    while tentativas > 0:
        erros = 6 - tentativas
        print(DESENHOS[erros])

        palavra_mostrada = montar_palavra(palavra_secreta, letras_corretas)
        print("Palavra:", " ".join(palavra_mostrada))
        print("Letras usadas:", ", ".join(letras_usadas) if letras_usadas else "nenhuma")
        print("Tentativas restantes:", tentativas)

        if palavra_mostrada == palavra_secreta:
            print("Voc\u00ea venceu!")
            return

        chute = input("Digite uma letra: ").lower().strip()

        if len(chute) != 1 or not chute.isalpha():
            print("Digite apenas uma letra.")
            continue

        if chute in letras_usadas:
            print("Voc\u00ea j\u00e1 tentou essa letra.")
            continue

        letras_usadas.append(chute)

        if chute in palavra_secreta:
            letras_corretas.append(chute)
            print("Boa! Essa letra existe.")
        else:
            tentativas -= 1
            print("Essa letra n\u00e3o existe.")

    print(DESENHOS[6])
    print("Voc\u00ea perdeu! A palavra era:", palavra_secreta)


if __name__ == "__main__":
    jogar()
