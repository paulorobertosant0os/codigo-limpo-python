# CALCULDORA BÁSCIA
# INTUITO = ESTUDO DE IF/ELIF/ELSE, TRY/EXCEPT
# FLAGS = NONE

# Laço de repetição while True

while True:
    # Solicitação dos números para o usuário
    # e a operação

    numero_1 = input('Digite um número: ')
    numero_2 = input('Digite outro número: ')
    opr = input('Qual operação deseja fazer? (+-*/) ')
    numeros_validos = None # None significa ausência de valor
    numero_float_1 = 0 
    numero_float_2 = 0

    # Verficação se os números digitados são válidos
    # através de try/except

    try:
        numero_float_1 = float(numero_1)
        numero_float_2 = float(numero_2)
        numeros_validos = True # Aqui garante que os números digitados
        # pelo usuário são realmente válidos
    except:
        numeros_validos = None # Caso não seja válido, permanece "Falso", vazio.

    if numeros_validos is None: # Se os números não forem válidos
        print('Você digitou um ou ambos os números inválidos')
        continue # Aqui pula qualquer bloco de código abaixo e reinicia o laço de repetição

    operacoes = '+-*/'
    if opr not in operacoes: # Caso a operação digitada não esteja entre as operações
        print('Você digitou uma operação inválida')
        continue 
    if len(opr) > 1: # Aqui garantiremos que o usuário efetuará apenas uma operação
        print('Você só pode realizar uma operação por vez')
        continue

    # Declarando constantes
    ADICAO = opr == '+'
    SUBTRACAO = opr == '-'
    MULTIPLICAO = opr == '*'
    DIVISAO = opr == '/'

    ADICAO_OPR = numero_float_1 + numero_float_2
    SUBTRACAO_OPR = numero_float_1 - numero_float_2
    MULTIPLICACAO_OPR = numero_float_1 * numero_float_2
    DIVISAO_OPR = numero_float_1 / numero_float_2
    
    if ADICAO:
        print(f'A soma entre {numero_float_1} + {numero_float_2} = {ADICAO_OPR}')
    elif SUBTRACAO:
        print(f'A subtração entre {numero_float_1} - {numero_float_2} = {SUBTRACAO_OPR}')
    elif MULTIPLICAO:
        print(f'A multiplicação entre {numero_float_1} * {numero_float_2} = {MULTIPLICACAO_OPR}')
    elif DIVISAO:
        print(f'A divisão entre {numero_float_1} / {numero_float_2} = {DIVISAO_OPR}')
    else:
        print('Esse erro não deveria ter ocorrido') # Já havia feito todas as verificações necessárias

    # Usuário deseja sair do programa
    # Utilizaremos .lower() para garantir que o usuário escreva em minúsculo
    # e .startswith(), que verifica se começa com um prefixo específico
    # Retorna True ou False (Booleano)

    sair = input('Deseja sair? [S]im: ').lower().startswith('s')
    if sair is True:
        break
print('Encerrando...')