# ## DESAFIO 4   
# Cifra de César
# Crie uma função que "criptografa" uma string usando a Cifra de César, com um deslocamento fixo de 3 posições. (A -> D, B -> E, ..., Z -> C).
#  - deve receber como parametro uma string
#  - deve devolver a string criptografada
#     Input: "ABC"
#     Output: "DEF"
#     Input: "XYZ"
#     Output: "ABC"

def cifra_cesar(texto):

    resultado = ""

    for letra in texto:

        if letra.isalpha():

            codigo = ord(letra)

            codigo += 3

            if codigo > ord('Z'):
                codigo -= 26

            resultado += chr(codigo)

        else:
            resultado += letra

    return resultado


print(cifra_cesar("ABC"))
print(cifra_cesar("XYZ"))