#jogodaforca
print("********************************")
print("Bem vindo ao jogo da forca")
print("********************************")

palvrasecreta = "forte"
letrasacertadas = ["_" , "_" , "_" , "_" , "_"]

enforco = False
acertou = False

while(not enforco and not acertou):
chute = input("Qual letra? ")
chute = chute.strip()

index = 0
for letra in palvrasecreta:
    if(chute.upper() == letra.upper()):
        print("Encontrei a letra {} na posição {}".format(letra, index))
        index = index + 1

        print("jogando")

        print("Fim do jogo")