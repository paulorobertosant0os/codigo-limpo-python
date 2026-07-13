'''
CONSTANTE = 'VARIÁVEIS' QUE NÃO VÃO MUDAR
EM PYTHON USA NOME DE VARIÁVEL EM MAIÚSCULO
MUITAS CONDICOES NO MESMO IF (RUIM)
    CONTAGEM DE COMPLEXIDADE (RUIM)
'''
velocidade = 61 # Velocidade atual do carro
local_carro = 100 # Local em o carro está na estrada


RADAR_1 = 60 # Velocidade máxima do radar 1
LOCAL_1 = 100 # Local onde o radar 1 está
RADAR_RANGE = 1 # A distância onde o radar pega

# Deixando o código mais limpo colocando expressões em variáveis

local_range99 = LOCAL_1 - RADAR_RANGE # Local exato em 99km
local_range101 = LOCAL_1 + RADAR_RANGE # Local exato em 101km
vel_carro_pass_radar1 =  velocidade > RADAR_1
carro_passou_radar_1 = local_carro >= local_range99 and local_carro <= local_range101
carro_multado_radar_1 = carro_passou_radar_1 and vel_carro_pass_radar1

# Estrutura condicional

if vel_carro_pass_radar1:
    print('Velocidade carro passou do radar 1')
if carro_passou_radar_1:
    print('Carro passou do radar 1')
if carro_multado_radar_1:
    print('Carro multado, passou do radar 1')

    