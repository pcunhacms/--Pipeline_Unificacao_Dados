
from processamento_dados import Dados


path_json = 'data_raw/dados_empresaA.json'
path_csv = 'data_raw/dados_empresaB.csv'
#extract
dadosEmpresaA = Dados(path_json, 'json')
dadosEmpresaB = Dados(path_csv, 'csv')


#transform 

key_mapping = {'Nome do Item': 'Nome do Produto',
                'Classificação do Produto': 'Categoria do Produto',
                'Valor em Reais (R$)': 'Preço do Produto (R$)',
                'Quantidade em Estoque': 'Quantidade em Estoque',
                'Nome da Loja': 'Filial',
                'Data da Venda': 'Data da Venda'}

dadosEmpresaB.renameColuns(key_mapping)

dadosFusao = Dados.join(dadosEmpresaA, dadosEmpresaB)




#load 
path_dados_combinado = 'data_processed/dados_combinados.csv'
dadosFusao.saveData(path_dados_combinado)
