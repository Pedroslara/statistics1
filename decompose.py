# -*- coding: utf-8 -*-
"""
Created on Mon Jul 21 14:32:15 2025

@author: pedro
"""
import pandas as pd
import matplotlib.pyplot as plt
from statsmodels.tsa.seasonal import seasonal_decompose

# --- Etapa 1: Leitura do arquivo Excel (.xlsx) ---
# Substitua pelo nome correto do seu arquivo
arquivo_excel = 'serie_vazao_decompose.xlsx'

# Leitura do arquivo (assumindo: coluna 1 = data, coluna 2 = vazão)
df = pd.read_excel(arquivo_excel, header=0, names=['data', 'vazao'], parse_dates=['data'])
df.set_index('data', inplace=True)

# --- Ajuste de frequência e interpolação ---
serie_vazao = df['vazao'].asfreq('D')
serie_vazao = serie_vazao.interpolate(method='linear')

# --- Decomposição ---
result = seasonal_decompose(serie_vazao, model='additive', period=365)

# --- Extração dos componentes ---
observado = result.observed
tendencia = result.trend
sazonalidade = result.seasonal
residuo = result.resid

# --- Consolidação em um único DataFrame ---
df_decomposicao = pd.concat([
    observado.rename('observado'),
    tendencia.rename('trend'),
    sazonalidade.rename('seasonal'),
    residuo.rename('resid')
], axis=1)

# --- Salvando como arquivo Excel único ---
df_decomposicao.to_excel('decomposicao_vazao.xlsx', index_label='data')

# --- Plotagem personalizada com linhas finas ---
fig, axs = plt.subplots(4, 1, figsize=(14, 10), sharex=True)

axs[0].plot(observado, label='Observado', color='black', linewidth=0.8)
axs[0].set_ylabel('Observado')

axs[1].plot(tendencia, label='Tendência', color='blue', linewidth=0.6)
axs[1].set_ylabel('Tendência')

axs[2].plot(sazonalidade, label='Sazonalidade', color='green', linewidth=0.6)
axs[2].set_ylabel('Sazonalidade')

axs[3].plot(residuo, label='Ruído', color='red', linewidth=0.6)
axs[3].set_ylabel('Ruído')
axs[3].set_xlabel('Data')

# --- Estética ---
for ax in axs:
    ax.legend(loc='upper right')
    ax.grid(True, linestyle='--', alpha=0.5)

plt.suptitle('Decomposição da Série de Vazão', fontsize=16)
plt.tight_layout()
plt.subplots_adjust(top=0.93)
plt.show()