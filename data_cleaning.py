# Importar as bibliotecas
import pandas as pd
import pathlib
import os

# Definir os caminhos das pastas usando pathlib
base_dir = pathlib.Path(__file__).parent.resolve()
raw_data_dir = base_dir / 'Dados' / 'Brutos'
proces_data_dir = base_dir / 'Dados' / 'Processados'

# Encontrar arquivos CSV na pasta de Dados Brutos
# Uso do glob para pegar todos os arquivos .csv
csv_files = list(raw_data_dir.glob('*.csv'))


