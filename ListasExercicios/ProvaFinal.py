'''agenda_contatos = {}
telefones_unicos = set()

def adicionar_contato(nome, telefone, email):
    if telefone in telefones_unicos:
        res = 'Numero já existe'
    else:
        telefones_unicos.add(telefone)
        agenda_contatos[nome] = (telefone, email)
        res = True
    return res

adicionar_contato('Pedro', '11-9999999', 'pedro@gmail.com')
adicionar_contato('Pesdfo', '11-9993453', 'pedaa@gmail.com')

print(agenda_contatos)
print(telefones_unicos)'''