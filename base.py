import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

np.random.seed(42)

n = 5000

transportadoras = ['TransLog', 'FastCargo', 'MoveMais', 'BrasilExpress']
estados = ['SP', 'RJ', 'MG', 'PR', 'SC', 'RS', 'BA', 'GO']
regioes = {
    'SP':'Sudeste','RJ':'Sudeste','MG':'Sudeste',
    'PR':'Sul','SC':'Sul','RS':'Sul',
    'BA':'Nordeste','GO':'Centro-Oeste'
}

clientes = [f'Cliente_{i}' for i in range(1, 101)]

data_base = datetime(2024,1,1)

dados = []

for i in range(n):
    
    data_pedido = data_base + timedelta(days=np.random.randint(0,365))
    lead_envio = np.random.randint(1,3)
    data_envio = data_pedido + timedelta(days=lead_envio)
    
    estado_dest = random.choice(estados)
    estado_orig = 'SP'
    
    distancia = np.random.randint(100,3000)
    
    prazo = int(distancia/500) + np.random.randint(1,3)
    
    data_prevista = data_envio + timedelta(days=prazo)
    
    atraso = np.random.choice([0,1], p=[0.8,0.2])
    
    data_real = data_prevista + timedelta(days=np.random.randint(1,4) if atraso else 0)
    
    status = "Atrasado" if data_real > data_prevista else "On Time"
    
    peso = np.round(np.random.uniform(5,500),2)
    valor_frete = np.round(distancia * 0.45 + peso * 0.2 + np.random.uniform(-20,20),2)
    
    dados.append([
        i+1,
        data_pedido,
        data_envio,
        data_prevista,
        data_real,
        random.choice(transportadoras),
        estado_orig,
        estado_dest,
        regioes[estado_dest],
        peso,
        valor_frete,
        distancia,
        status,
        random.choice(clientes)
    ])

cols = [
'id_pedido',
'data_pedido',
'data_envio',
'data_entrega_prevista',
'data_entrega_real',
'transportadora',
'estado_origem',
'estado_destino',
'regiao',
'peso_kg',
'valor_frete',
'distancia_km',
'status_entrega',
'cliente'
]

df = pd.DataFrame(dados, columns=cols)

df.to_csv('entregas_fake.csv', index=False)

print("Base gerada com sucesso!")