## DESAFIO 2
# Verificador de Palíndromo
# Crie uma função que verifica se uma string é um palíndromo (lê-se igual de trás para frente), deve ignorar letras maiúsculas/espaços/caracteresEspeciais(opcional).
#     Compare a string original (limpa) com a string invertida.
#     Input: "Arara"
#     Output: "É palindromo"
#     Input: "Banana"
#     Output: "Não é palindromo"

def verificar_palindromo(texto):
    
    # Deixa tudo minúsculo
    texto = texto.lower()
    
    # Remove espaços
    texto = texto.replace(" ", "")
    
    # Inverte o texto
    texto_invertido = texto[::-1]
    
    # Verifica se o texto original é igual ao invertido
    if texto == texto_invertido:
        return "É palíndromo"
    else:
        return "Não é palíndromo"


print(verificar_palindromo("Ovo"))
print(verificar_palindromo("Banana"))