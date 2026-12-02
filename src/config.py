
# =========================================================================
# CONFIGURAÇÃO CENTRAL DO PROJETO
# ARQUIVO GERADO PELO NOTEBOOK 02_feature_engenieering_pipeline
# IMPORTADO PELOS NOTEBOOKS, PELO PIPELINE E PELA APLICAÇÃO DE DEMONSTRAÇÃO
# =========================================================================

from pathlib import Path

# -------------------------------------------------------------------------
# CAMINHOS: CALCULADOS A PARTIR DA LOCALIZAÇÃO DESTE ARQUIVO (src/config.py),
# FUNCIONANDO DE QUALQUER PASTA QUE O IMPORTE
# -------------------------------------------------------------------------
RAIZ_PROJETO = Path(__file__).resolve().parents[1]
DADOS_BRUTOS = RAIZ_PROJETO / 'data' / 'raw' / 'application_train.csv'
DADOS_PROCESSADOS = RAIZ_PROJETO / 'data' / 'processed'
MODELOS = RAIZ_PROJETO / 'models'

# -------------------------------------------------------------------------
# VARIÁVEL ALVO
# -------------------------------------------------------------------------
TARGET = 'TARGET'

# -------------------------------------------------------------------------
# VARIÁVEIS CANDIDATAS PREENCHIDAS PELO USUÁRIO (DEFINIDAS NO ESCOPO DA EDA)
# -------------------------------------------------------------------------
USUARIO_NUMERICAS = [
    'AMT_INCOME_TOTAL', 'AMT_CREDIT', 'AMT_ANNUITY', 'AMT_GOODS_PRICE',
    'DAYS_BIRTH', 'CNT_FAM_MEMBERS', 'CNT_CHILDREN',
    'DAYS_EMPLOYED', 'DAYS_ID_PUBLISH', 'DAYS_LAST_PHONE_CHANGE',
]
USUARIO_CATEGORICAS = [
    'NAME_CONTRACT_TYPE', 'NAME_FAMILY_STATUS', 'NAME_EDUCATION_TYPE',
    'NAME_INCOME_TYPE', 'OCCUPATION_TYPE', 'ORGANIZATION_TYPE',
    'FLAG_OWN_CAR', 'FLAG_OWN_REALTY', 'NAME_HOUSING_TYPE',
]

# -------------------------------------------------------------------------
# VARIÁVEIS DE BUREAU (SIMULADAS NA APLICAÇÃO POR PERFIS)
# -------------------------------------------------------------------------
BUREAU = ['EXT_SOURCE_1', 'EXT_SOURCE_2', 'EXT_SOURCE_3']

# -------------------------------------------------------------------------
# AGRUPAMENTOS UTILIZADOS PELO PIPELINE
# -------------------------------------------------------------------------
NUMERICAS = USUARIO_NUMERICAS + BUREAU
CATEGORICAS = USUARIO_CATEGORICAS
CANDIDATAS = NUMERICAS + CATEGORICAS

# VARIÁVEIS OBRIGATÓRIAS: UTILIZADAS NA CRIAÇÃO DAS RAZÕES (FEATURE ENGINEERING)
OBRIGATORIAS = ['AMT_INCOME_TOTAL', 'AMT_CREDIT', 'AMT_ANNUITY', 'AMT_GOODS_PRICE', 'CNT_FAM_MEMBERS']

# CÓDIGO UTILIZADO NA BASE PARA CLIENTES SEM VÍNCULO EMPREGATÍCIO (PENSIONISTAS E DESEMPREGADOS)
CODIGO_SEM_VINCULO = 365243

# -------------------------------------------------------------------------
# PARÂMETROS DA SEPARAÇÃO ENTRE TREINO E TESTE
# -------------------------------------------------------------------------
TEST_SIZE = 0.2
RANDOM_STATE = 0

# -------------------------------------------------------------------------
# CONVERSÕES DO FORMULÁRIO: O USUÁRIO INFORMA EM FORMATO HUMANO E A APLICAÇÃO
# CONVERTE PARA O FORMATO DA BASE ANTES DE ENVIAR AO PIPELINE
# -------------------------------------------------------------------------
CONVERSOES_FORMULARIO = {
    'DAYS_BIRTH': 'Idade em anos -> -(anos * 365.25)',
    'DAYS_EMPLOYED': 'Anos no emprego atual -> -(anos * 365.25); opção "sem vínculo" -> CODIGO_SEM_VINCULO',
    'DAYS_ID_PUBLISH': 'Anos desde a emissão do documento -> -(anos * 365.25)',
    'DAYS_LAST_PHONE_CHANGE': 'Meses desde a troca de telefone -> -(meses * 30.44)',
    'EXT_SOURCE_1/2/3': 'Perfil de bureau (bom, médio, ruim, sem histórico) -> percentis do treino; sem histórico -> NaN',
}
