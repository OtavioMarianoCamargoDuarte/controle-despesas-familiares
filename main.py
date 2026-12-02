# MENU DO PROGRAMA
titulo = 'CONTROLE DE DESPESAS FAMILIARES'

print('=' * len(titulo))
print(titulo)
print('=' * len(titulo))
print()
print('Bem-vindo ao sistema de controle de despesas!')
print()
print('Vamos organizar suas contas e dividir\nas despesas de maneira simples.')

quantidade_participantes = int(input('Número de Participantes: '))
lista_participantes = []

for p in range(quantidade_participantes):
    nome = input(f'Nome do participante {p + 1}: ')
    lista_participantes.append(nome)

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
descricao_despesa = input('Despesa: ')
local_despesa = input('Local: ')
valor_despesa = float(input('Valor: R$ '))

despesa ={
    'descricao' : descricao_despesa,
    'local' : local_despesa,
    'valor' : valor_despesa
}

