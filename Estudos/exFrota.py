# Funções
def calcular_autonomia_maxima(dados_veiculo):
    autonomia_maxima = dados_veiculo[1] * dados_veiculo[2]
    return autonomia_maxima

def filtrar_veiculos_economicos(frota_dict, consumo_minimo):
    veiculos_economicos = [(placa, frota_dict[placa][0], calcular_autonomia_maxima(frota_dict[placa])) for placa in frota_dict if frota_dict[placa][1] < consumo_minimo]
    return veiculos_economicos

def validar_leitura_consumo():
    consumo_minimo = float(input('Digite o consumo minimo: '))
    while consumo_minimo <= 0:
        print('Digite um valor maior que 0. ')
    if consumo_minimo > 0:
        return consumo_minimo

# Carga do exercicio
frota = { 
    "ABC-1234": ["Caminhão Leve", 8.5, 120.0], 
    "DEF-5678": ["Carreta Heavy", 3.2, 500.0], 
    "GHI-9012": ["Caminhão Médio", 5.8, 250.0], 
    "JKL-3456": ["VUC Urbano", 11.0, 80.0] 
    }


# Menu principal

while True:
    print('''[1]Consultar autonomia de um veiculo
[2]Filtrar veiculos economicos
[3]Sair''')
    opc = input(': ')
    if opc == '1':
        placa = input('Digite a placa do veiculo: ')
        if placa in frota:
            print(calcular_autonomia_maxima(frota[placa]))
        else:
            print('Essa placa não existe. ')
    elif opc == '2':
        consumo_minimo = validar_leitura_consumo()
        print(filtrar_veiculos_economicos(frota, consumo_minimo))
    elif opc == '3':
        break
    else:
        print('Digite uma opção valida. ')