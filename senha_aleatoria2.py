import random
import string

def gerar_senha(tamanho):
    if tamanho < 3:
        print("A senha deve ter pelo menos 3 dígitos.")
        return None

    
    tipos = {
        'minusculas': list(string.ascii_lowercase),
        'maiusculas': list(string.ascii_uppercase),
        'numeros': list(string.digits),
        'simbolos': list('!@#$%¨&()[]{}')
    }

    
    senha = [
        random.choice(tipos['minusculas']),
        random.choice(tipos['maiusculas']),
        random.choice(tipos['numeros'])
    ]

    
    todos = tipos['minusculas'] + tipos['maiusculas'] + tipos['numeros'] + tipos['simbolos']

    
    for _ in range(tamanho - 3):
        senha.append(random.choice(todos))


    random.shuffle(senha)

    return ''.join(senha)


try:
    tamanho = int(input("Digite o tamanho da senha: "))
    senha_gerada = gerar_senha(tamanho)
    if senha_gerada:
        print("Senha gerada:", senha_gerada)
except ValueError:
    print("Por favor, digite um número inteiro válido.")
