print("="*20)
print("PUTEIRO DO SOBREU")
print("="*20)

def anti_menor(age):
    if age >= 18:
        print("Acesso liberado!")
    else:
        print("Acesso negado!")

idade = int(input("Informe sua idade: "))
anti_menor(idade)

def contents(idade):
    if idade >= 18:
        print("=" * 20)
        print("PAINEL DE CONTEUDOS:")
        print("TOP 20 DO ONLYFANS")
        print("FAMOSAS DO TIKTOK")
        print("VAZADOS EXCLUSIVOS")
        print("=" * 20)
    else:
        pass

contents(idade)
