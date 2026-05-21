# Gerenciador de Lista de Espera
# Crie uma função que simula uma fila de espera (um array). A função deve receber a fila atual e o nome de uma pessoa.
#     deve adicionar o novo nome ao final da fila.
#     deve Remover a primeira pessoa da fila (o atendimento).
#     deve Retornar uma string formatada: "Atendido: [pessoa_removida]. Próximo: [nova_primeira_pessoa]."
#     Input: fila = ["Maria", "João", "Ana"], nome = "Pedro"
#     Output: "Atendido: Maria. Próximo: João."
#     (E a fila, após a função, deve ter se tornado ["João", "Ana", "Pedro"])

def gerenciar_lista():
    fila = input("Digite os nomes separados por virgula: ").split(",")
    fila = [nome.strip() for nome in fila]
    
    novo_nome = input("Digite o segundo nome: ").strip()
    
    fila.append(novo_nome)
    atendido = fila.pop(0)
    
    print(f"Atendido {atendido}. Próximo: {fila[0]}")
    print("Fila atual:", fila )

gerenciar_lista()    