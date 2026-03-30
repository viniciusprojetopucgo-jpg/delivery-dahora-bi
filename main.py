import pandas as pd
import random
from datetime import datetime, timedelta
from sqlalchemy import create_engine
from faker import Faker

# Configurações iniciais
fake = Faker('pt_BR')
# URL do seu Railway (mantenha a que você já usa)
DATABASE_URL = "postgresql://postgres:BzSVNWtfesRfbhSebuHfnjKEbGRylpUX@crossover.proxy.rlwy.net:57149/railway?client_encoding=utf8"
engine = create_engine(DATABASE_URL)

# Dados do Delivery daHora
bairros = ['Vila Americana', 'Aterrado', 'Vila', 'Santo Agostinho', 'Niteroi']
produtos_base = {
    'Pão de alho - bacon': 17.00,
    'Pão de alho - churrascon': 27.00,
    'Pão de alho - contra filé': 35.00,
    'Pão de alho - Picanha': 45.00,
    'Pão de alho - 3 queijos': 15.00,
    'Pão de alho - coração': 45.00,
    'Batata maluca': 50.00,
    'Fritas com contra filé e calabresa': 23.00
}
bebidas = {'COCA COLA': 12.00, 'GUARANA': 8.00}
pagamentos = ['Pix', 'Cartão de Crédito', 'Cartão de Débito', 'Dinheiro']

# Criar lista de 200 clientes fixos com IDs e Bairros fixos
clientes_db = []
for i in range(1, 201):
    clientes_db.append({
        'id_cliente': f'CLI-{i:03d}',
        'nome': fake.name(),
        'bairro_fixo': random.choice(bairros)
    })

vendas = []

# Gerar 600 vendas distribuídas em 3 meses (Jan, Fev, Mar de 2026)
data_inicio = datetime(2026, 1, 1, 18, 0) # Começa 18h (horário de delivery)

for i in range(600):
    # Seleciona um cliente aleatório da nossa base fixa
    cliente_info = random.choice(clientes_db)
    
    # Lógica de Produto e Combo
    tipo_venda = random.choice(['Avulso', 'Combo Coca', 'Combo Guarana'])
    produto_nome = random.choice(list(produtos_base.keys()))
    preco_prod = produtos_base[produto_nome]
    
    if tipo_venda == 'Combo Coca':
        nome_final = f"{produto_nome} + COCA"
        valor_final = (preco_prod - 1.0) + (bebidas['COCA COLA'] - 2.0)
    elif tipo_venda == 'Combo Guarana':
        nome_final = f"{produto_nome} + GUARANA"
        valor_final = preco_prod + (bebidas['GUARANA'] - 2.0)
    else:
        nome_final = produto_nome
        valor_final = preco_prod

    # Gerar data e hora realista
    dias_aleatorios = random.randint(0, 89)
    minutos_aleatorios = random.randint(0, 240) # Vendas entre 18h e 22h
    data_venda = data_inicio + timedelta(days=dias_aleatorios, minutes=minutos_aleatorios)

    vendas.append({
        'id_venda': i + 1,
        'id_cliente': cliente_info['id_cliente'],
        'cliente': cliente_info['nome'],
        'bairro': cliente_info['bairro_fixo'], # O bairro agora é fixo do cliente
        'produto': nome_final,
        'valor': valor_final,
        'pagamento': random.choice(pagamentos),
        'data_venda': data_venda
    })

# Converter e subir para o Postgres
df = pd.DataFrame(vendas)
df.to_sql('vendas_delivery_dahora', engine, if_exists='replace', index=False)

print(f"🚀 Sucesso! Tabela 'vendas_delivery_dahora' criada com 600 registros realistas.")