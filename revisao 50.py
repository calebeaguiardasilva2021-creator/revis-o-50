# Leia o nome do aluno e três notas (0–10). Calcule a média aritmética e mostre:
# “Aprovado” (média ≥ 7.0), “Recuperação” (5.0–6.9) ou “Reprovado” (< 5.0).
# Exiba: Nome: <nome> | Média: X.Y | Situação: <...>.
nome = input("Digite seu nome: ")
nota1 = float(input("Digite as sua primeira nota (0-10): "))
nota2 = float(input("Digite as sua segunda nota (0-10): "))
nota3 = float(input("Digite as sua terceira nota (0-10): "))
media = (nota1 + nota2+ nota3)/3
situcao=[]
if media>= 7:
    situcao = ("Aprovado")
elif media> 5  or media<=6:
    situcao = ("Recuperação")
else:
    situcao = ("Reprovado")
print(f"Seu nome é {nome}, sua média é de {media:.2f}, e a sua siatuação final foi de {situcao}. ")
