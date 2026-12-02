# MENU DO PROGRAMA
titulo = 'CONTROLE DE DESPESAS FAMILIARES'

print('=' * len(titulo))
print(titulo)
print('=' * len(titulo))
print()
print('Bem-vindo ao sistema de controle de despesas!')
print()
print('Vamos organizar suas contas e dividir\nas despesas de maneira simples.')
print()

quantidade_participantes = int(input('Número de Participantes: '))
lista_participantes = []
print()

for p in range(quantidade_participantes):
    nome = input(f'Nome do participante {p + 1}: ')
    lista_participantes.append(nome)
print()

# EXIBIÇÃO DOS PARTICIPANTES
titulo = 'PARTICIPANTES CADASTRADOS'

print('=' * len(titulo))
print(titulo)
print('=' * len(titulo))
print()

for c in range(quantidade_participantes):
    print(f'[{c + 1}] - {lista_participantes[c]}')
print()
print(f'Total de participantes: {len(lista_participantes)}')
print()

# INFORMAÇÕES DE MÊS E ANO
mes_referente = input('Mês de referência: ')
ano_referente = int(input('Ano de referência: '))
print()

# CADASTRO DE DESPESAS
quantidade_despesas = int(input('Número de despesas: '))
lista_despesas = []
print()

for indice in range(quantidade_despesas):
    print(f'==== DESPESA {indice + 1} ====')
    descricao_despesa = input('Descrição: ')
    local_despesa = input('Local: ')
    valor_despesa = float(input('Valor: R$ '))
    
    despesa ={
        'descricao' : descricao_despesa,
        'local' : local_despesa,
        'valor' : valor_despesa
    }

    lista_despesas.append(despesa)
    print()

# EXIBIÇÃO DAS DESPESAS
print('==== EXIBINDO DESPESAS ====')
for indice in range(quantidade_despesas):
    print(f"==== DESPESA {indice + 1} ====")
    print(f"Descrição: {lista_despesas[indice]['descricao']}")
    print(f"Local: {lista_despesas[indice]['local']}")
    print(f"Valor: R$ {lista_despesas[indice]['valor']:.2f}")
    print()