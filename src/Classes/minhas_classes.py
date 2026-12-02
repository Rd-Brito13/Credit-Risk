# =========================================================================
# CLASSES DE TRANSFORMAÇÃO UTILIZADAS NO PIPELINE DE PRÉ-PROCESSAMENTO
# ARQUIVO GERADO PELO NOTEBOOK 02_feature_engenieering_pipeline
# =========================================================================
import numpy as np
import pandas as pd
from sklearn.base import BaseEstimator, TransformerMixin


# CLASSE RESPONSÁVEL POR SUBSTITUIR UM VALOR CODIFICADO POR NaN EM UMA COLUNA
# USO NO PROJETO: O CÓDIGO 365243 DE DAYS_EMPLOYED (CLIENTES SEM VÍNCULO EMPREGATÍCIO)
class SubstituirValorPorNaN(BaseEstimator, TransformerMixin):

    # RECEBE A COLUNA E O VALOR QUE SERÁ SUBSTITUÍDO (O __INIT__ APENAS ARMAZENA OS PARÂMETROS)
    def __init__(self, coluna, valor):
        self.coluna = coluna
        self.valor = valor

    # NÃO HÁ NADA A APRENDER COM OS DADOS: A REGRA É FIXA
    def fit(self, features, target=None):
        return self

    # SUBSTITUI O VALOR CODIFICADO POR NaN EM UMA CÓPIA DO DATASET
    def transform(self, features):
        features = features.copy()
        features[self.coluna] = features[self.coluna].replace(self.valor, np.nan)
        return features


# CLASSE RESPONSÁVEL PELA CRIAÇÃO DE FLAGS INDICANDO VALORES AUSENTES
class MissingFlagTransformer(BaseEstimator, TransformerMixin):

    # COLUNAS: LISTA DE COLUNAS ONDE AS FLAGS PODEM SER CRIADAS (NONE = TODAS)
    def __init__(self, colunas=None):
        self.colunas = colunas

    # IDENTIFICA, NOS DADOS DE TREINO, QUAIS COLUNAS POSSUEM VALORES AUSENTES E ARMAZENA A LISTA3
    def fit(self, features, target=None):
        candidatas = features.columns if self.colunas is None else self.colunas
        self.colunas_com_missing_ = [col for col in candidatas if features[col].isnull().any()]
        return self

    # CRIA UMA FLAG (1 = AUSENTE, 0 = PREENCHIDO) PARA CADA COLUNA IDENTIFICADA NO FIT
    def transform(self, features):
        features = features.copy()
        for coluna in self.colunas_com_missing_:
            features[f'{coluna}_missing_flag'] = features[coluna].isnull().astype(int)
        return features


# CLASSE RESPONSÁVEL PELA CRIAÇÃO DE VARIÁVEIS DE RAZÃO E TRANSFORMAÇÃO LOGARÍTMICA
class FeatureEngineeringTransformer(BaseEstimator, TransformerMixin):

    # NÃO HÁ NADA A APRENDER COM OS DADOS: AS REGRAS SÃO FIXAS
    def fit(self, features, target=None):
        return self

    def transform(self, features):
        features = features.copy()

        # NÚMERO DE MEMBROS DA FAMÍLIA COM MÍNIMO DE 1, SEM ALTERAR A COLUNA ORIGINAL
        membros = features['CNT_FAM_MEMBERS'].clip(lower=1)

        # VARIÁVEIS DE RAZÃO (O +1 NOS DENOMINADORES MONETÁRIOS EVITA DIVISÃO POR ZERO)
        features['RATIO_CREDIT_INCOME'] = features['AMT_CREDIT'] / (features['AMT_INCOME_TOTAL'] + 1)
        features['RATIO_ANNUITY_INCOME'] = features['AMT_ANNUITY'] / (features['AMT_INCOME_TOTAL'] + 1)
        features['RATIO_CREDIT_GOODS'] = features['AMT_CREDIT'] / (features['AMT_GOODS_PRICE'] + 1)
        features['CREDIT_PER_PERSON'] = features['AMT_CREDIT'] / membros
        features['INCOME_PER_PERSON'] = features['AMT_INCOME_TOTAL'] / membros

        # TRANSFORMAÇÃO LOGARÍTMICA DAS VARIÁVEIS MONETÁRIAS (REDUZ A ASSIMETRIA E O EFEITO DOS OUTLIERS)
        monetarias = ['AMT_INCOME_TOTAL', 'AMT_CREDIT', 'AMT_GOODS_PRICE', 'AMT_ANNUITY']
        for coluna in monetarias:
            features[f'{coluna}_log'] = np.log1p(features[coluna])

        # REMOVE AS VERSÕES ORIGINAIS, MANTENDO APENAS AS LOGARÍTMICAS
        return features.drop(columns=monetarias)
