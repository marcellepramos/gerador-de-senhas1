import secrets
import string

def gerar_senha(tamanho=15, usar_numeros=True, usar_simbolos=True):
    caracteres = string.ascii_letters

    if usar_numeros:
        caracteres += string.digits
    if usar_simbolos:
        caracteres += string.punctuation

    senha = ''.join(secrets.choice(caracteres) for _ in range(tamanho))
    return senha

print("--- Gerador de Senhas ---") 
tamanho = int(input("Digite o tamanho da senha:")) 
numeros = input("Incluir números? (s/n): ").strip().lower() == 's'
simbolos = input("Incluir símbolos? (s/n): ").strip().lower() == 's'

senha_gerada = gerar_senha(tamanho, numeros, simbolos)
print(f"\nSua nova senha é: {senha_gerada}")