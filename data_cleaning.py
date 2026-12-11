# 1. Importar as bibliotecas
import pathlib

import pandas as pd

# 2. Definir os caminhos das pastas usando pathlib
base_dir = pathlib.Path(__file__).parent.resolve()
raw_data_dir = base_dir / 'Dados' / 'Brutos'
proces_data_dir = base_dir / 'Dados' / 'Processados'

# 3. Encontrar arquivos CSV na pasta de Dados Brutos
# Uso do glob para pegar todos os arquivos .csv
csv_files = list(raw_data_dir.glob('*.csv'))

# 4. Agrupar todos os arquivos em um mesmo Dataframe
df_list = []

for file in csv_files:
    # Lê o arquivo e converte para datetime
    df = pd.read_csv(file, parse_dates=['started_at', 'ended_at'])
    df_list.append(df)

# Agrupa todos os DataFrames em um só
cycle_raw = pd.concat(df_list, ignore_index=True)

# 5. Remover linhas com dados faltando
cycle_raw2 = cycle_raw.dropna()

# 6. Criando Atributos para a análise

# Duração das viagens
cycle_raw2['ride_length'] = (cycle_raw2['ended_at'] - cycle_raw2['started_at']).dt.total_seconds() / 60

# Dia da semana (1 = Domingo, 7 = Sábado)
cycle_raw2['day_of_week'] = (cycle_raw2['started_at'].dt.day_of_week + 1) % 7 + 1
cycle_raw2['day_name'] = cycle_raw2['started_at'].dt.day_name() # Cria a coluna com o nome (Monday, Tuesday...)

# Adicionar Mês e Ano
cycle_raw2['month'] = cycle_raw2['started_at'].dt.month
cycle_raw2['year'] = cycle_raw2['started_at'].dt.year

# Explorar a distribuição de ride_length
print(cycle_raw2['ride_length'].describe().to_string(float_format=lambda x: f"{x:.2f}"))

# Explorar a distribuição de ride_length POR TIPO DE USUÁRIO
stats = (
    cycle_raw2
    .groupby('member_casual')['ride_length']
    .agg(
        total='count',
        media='mean',
        mediana='median',
        p95=lambda s: s.quantile(0.95),
        p99=lambda s: s.quantile(0.99),
        p995=lambda s: s.quantile(0.995),
        maximo='max',
    )
)

print(stats.to_string(float_format=lambda x: f"{x:.2f}"))

# 7. Remover anomalias
clean = cycle_raw2[
    (cycle_raw2['ride_length'] > 1) &
    (cycle_raw2['ride_length'] <= 150)
].copy()

# 8. Salvar planilha limpa
output = proces_data_dir / 'clean.csv'
clean.to_csv(output, index=False)
