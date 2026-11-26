'''def processar_comandos(historico_original, novo_comando):
    copia_historico = historico_original.copy()
    copia_historico.pop(0)
    copia_historico.append(novo_comando)
    return copia_historico

comandos = ["git status", "git add .", "git commit -m 'init'"]

comandos_atualizados = processar_comandos(comandos, "git push origin main")
print(comandos)
print(comandos_atualizados)'''

'''def atualizar_estoque(inventario, codigo_prod, qtd_vendida):
    if codigo_prod in inventario:
        inventario[codigo_prod][2] -= qtd_vendida
        total_venda = inventario[codigo_prod][1] * qtd_vendida
        return True, total_venda
    else:
        total_venda = 0.0
        return False, total_venda

estoque = {"P01": ["Refrigerante", 6.50, 50], "P02": ["Suco Natural", 8.00, 20], "P03": ["Água Mineral", 3.00, 100]}

atualizar_estoque(estoque, 'P02', 15)

for codigo, item in estoque.items():
    print(f'Código: {codigo}, Produto: {item[0]}, Preço: R$ {item[1]:.2f}, Quantidade: {item[2]}')'''

def avaliar_candidatos(requisitos, banco_candidatos):
    

requisitos_vaga = {"Python", "SQL", "Git", "Docker"}