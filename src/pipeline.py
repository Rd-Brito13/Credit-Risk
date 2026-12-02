# =========================================================================
# FUNÇÃO QUE CRIA O PIPELINE COMPLETO DE PRÉ-PROCESSAMENTO (E MODELO, SE INFORMADO)
# ARQUIVO GERADO PELO NOTEBOOK 02_feature_engenieering_pipeline
# =========================================================================
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

from src.config import CATEGORICAS, CODIGO_SEM_VINCULO, NUMERICAS
from src.Classes.minhas_classes import (
    FeatureEngineeringTransformer,
    MissingFlagTransformer,
    SubstituirValorPorNaN,
)


def criar_pipeline(modelo=None, numericas=NUMERICAS, categoricas=CATEGORICAS, frequencia_minima=0.01):
    """
    Cria o pipeline SEM AJUSTE, pronto para ser treinado ou usado na validação cruzada.

    modelo: estimador do scikit-learn (ou compatível) adicionado ao final. None = só pré-processamento.
    numericas / categoricas: colunas brutas que o pipeline recebe (padrão: candidatas do config).
    frequencia_minima: proporção mínima para uma categoria não ser agrupada como rara.
    """
    passos = []

    # 1. ANOMALIA: SUBSTITUI O CÓDIGO DE "SEM VÍNCULO" POR NaN (SOMENTE SE DAYS_EMPLOYED FOR UTILIZADA)
    if 'DAYS_EMPLOYED' in numericas:
        passos.append(('anomalia', SubstituirValorPorNaN(coluna='DAYS_EMPLOYED', valor=CODIGO_SEM_VINCULO)))

    # 2. FLAGS DE AUSÊNCIA, APENAS NAS NUMÉRICAS (NAS CATEGÓRICAS O AUSENTE VIRA A CATEGORIA 'Unknown')
    passos.append(('missing_flags', MissingFlagTransformer(colunas=list(numericas))))

    # 3. IMPUTAÇÃO E CODIFICAÇÃO
    pipeline_numerico = SimpleImputer(strategy='median')
    pipeline_categorico = Pipeline([
        ('imputer', SimpleImputer(strategy='constant', fill_value='Unknown')),
        ('encoder', OneHotEncoder(
            drop='if_binary',                       # REMOVE UMA COLUNA APENAS EM VARIÁVEIS BINÁRIAS
            min_frequency=frequencia_minima,        # AGRUPA CATEGORIAS RARAS
            handle_unknown='infrequent_if_exist',   # CATEGORIA NOVA VAI PARA O GRUPO DAS RARAS
            sparse_output=False,
        )),
    ])
    preprocessor = ColumnTransformer(
        transformers=[
            ('numericas', pipeline_numerico, list(numericas)),
            ('categoricas', pipeline_categorico, list(categoricas)),
        ],
        remainder='passthrough',            # MANTÉM AS COLUNAS DE FLAG CRIADAS NO PASSO 2
        verbose_feature_names_out=False,    # MANTÉM OS NOMES ORIGINAIS, SEM PREFIXOS
    ).set_output(transform='pandas')        # DEVOLVE DATAFRAME (AS CLASSES SEGUINTES DEPENDEM DOS NOMES)
    passos.append(('preprocessor', preprocessor))

    # 4. FEATURE ENGINEERING: RAZÕES E TRANSFORMAÇÃO LOGARÍTMICA
    passos.append(('feature_engineering', FeatureEngineeringTransformer()))

    # 5. ESCALONAMENTO PADRONIZADO (SAÍDA EM DATAFRAME PARA MANTER OS NOMES DAS COLUNAS)
    passos.append(('scaler', StandardScaler().set_output(transform='pandas')))

    # SAÍDA EM DATAFRAME EM TODOS OS PASSOS (AS CLASSES DEPENDEM DOS NOMES DAS COLUNAS)
    preprocessamento = Pipeline(passos)

    # 6. MODELO (OPCIONAL)
    if modelo is None:
        return preprocessamento
    return Pipeline([('preprocessamento', preprocessamento), ('modelo', modelo)])
