'''def calcular_frete(valor_compra, categoria_cliente):
    if categoria_cliente == 'VIP':
        if valor_compra > 500:
            frete = 0
        elif valor_compra > 200 and valor_compra <= 500:
            frete = 15
        else:
            frete = 20
    elif categoria_cliente == 'Comum':
            if valor_compra > 500:
                frete = 10
            elif valor_compra > 200 and valor_compra <= 500:
                frete = 25
            else:
                frete = 35
    else:
        return 'tipo inválido.'
    return frete'''

'''leitura_valida = 0
valor_sentinela = -999
pressoes = []

while True:
    pressao = float(input('Digite uma pressão (-999 para sair): '))
    
    if pressao == valor_sentinela:
        break
    elif 1 <= pressao <= 100:
        leitura_valida += 1
        pressoes.append(pressao)
    else:
        print('Erro: A pressão deve estar entre 1.0 e 100.0 atm.')

if leitura_valida > 0:
    pressao_media =  sum(pressoes) / len(pressoes)
    print(f"Leituras válidas: {leitura_valida} | Pressão média: {pressao_media:.2f} atm")
else:
    print("Nenhuma leitura válida foi registrada.")'''

'''def atualizar_estoque(inventario, codigo_prod, qtd_vendida):
    if codigo_prod in inventario and inventario[codigo_prod][2] >= qtd_vendida:
        total_venda = inventario[codigo_prod][1] * qtd_vendida
        inventario[codigo_prod][2] -= qtd_vendida
        return True, total_venda
    else:
        return False, 0.0

estoque = { 
    "P01": ["Refrigerante", 6.50, 50], 
    "P02": ["Suco Natural", 8.00, 20], 
    "P03": ["Água Mineral", 3.00, 100] 
    }

while True:
    print('[1]Realizar Venda')
    print('[2]Consultar Estoque')
    print('[3]Sair')
    opc = input(':')

    if opc == '1':
        codigo = input('Digite o codigo do produto: ')
        qtd_vendida = int(input('Digite a quantidade: '))
        sucesso, total = atualizar_estoque(estoque, codigo, qtd_vendida)
        if sucesso:
            print(f'A venda foi realizada com sucesso! Total a pagar: R$ {total:.2f}')
        else:
            print('Falha na venda: Produto não encontrado ou estoque insuficiente.')
    elif opc == '2':
        for chave, valor in estoque.items():
            print(f"Código: {chave} | Produto: {valor[0]} | Valor Unit: {valor[1]:.2f} | Quantidade: {valor[2]}")
    elif opc == '3':
        break
    else:
        print('Digite uma opção valida. ')'''

'''def filtrar_candidatos_qualificados(requisitos, candidatos):
    filtrado = [(candidato, len(candidatos[candidato])) for candidato in candidatos if requisitos.issubset(candidatos[candidato])]
    return filtrado

def registrar_historico(historico_original, novo_registro):
    lista_copia = historico_original.copy()
    lista_copia.append(novo_registro)
    if len(lista_copia) > 3:
        lista_copia.pop(0)
    return lista_copia

requisitos_vaga = {"Python", "SQL", "Git", "Docker"}

banco_candidatos = { 
    "Lucas": {"Python", "SQL", "Git", "Docker", "Linux"}, 
    "Mariana": {"Python", "SQL", "HTML"}, 
    "Pedro": {"Python", "SQL", "Git", "Docker"} 
    }

historico_atual = [nome for nome in banco_candidatos]'''

'''def calcular_media_setores(matriz):
    media_setores = [sum(linha) / len(linha) for linha in matriz]
    return media_setores

def gerar_relatorio_critico(lista_medias, limite_termico):
    relatorio = {f"Setor {lista_medias.index(media)}": "CRÍTICO" if media >= limite_termico else "NORMAL" for media in lista_medias}
    return relatorio

mapa_calor = [
    [22.5, 23.1, 25.0, 24.2],
    [21.0, 26.5, 27.3, 25.8],
    [20.5, 22.0, 28.1, 26.4],
    [19.8, 20.2, 21.5, 22.9]
]

while True:
    print('[1]Calcular média de setores')
    print('[2]Gerar relatorio critico')
    print('[3]Sair')
    opc = input(': ')
    if opc == '1':
        media_setores = calcular_media_setores(mapa_calor)
        for media in media_setores:
            print(f'Setor {media_setores.index(media)}: {media}')
    elif opc == '2':
        limite_termico = float(input('Digite o limite: '))
        media_setores = calcular_media_setores(mapa_calor)
        relatorio = gerar_relatorio_critico(media_setores, limite_termico)
        for chave, valor in relatorio.items():
            print(chave, valor)
    elif opc == '3':
        break
    else:
        print('Digite uma opção valida. ')'''