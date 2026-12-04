# 1. Importar as bibliotecas
import pandas as pd
import pathlib
import os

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

