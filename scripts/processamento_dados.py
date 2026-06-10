import json
import csv


class Dados:

    def __init__(self, path, tipo_dados):
        self.path = path
        self.tipo_dados = tipo_dados
        self.dados = self.leitura_dados()
        self.nomesColunas = self.getColumns()
        self.qtd_linhas = self.size_data()


    def leitura_json(self):
        dados_json = []
        with open(self.path, 'r') as file:
            dados_json = json.load(file)
        return dados_json
            
    def leitura_csv(self):
        dados_csv = []
        with open(self.path, 'r') as file:
            spamreader = csv.DictReader(file, delimiter=',')

            for row in spamreader:
                dados_csv.append(row)


        return dados_csv

    def leitura_dados(self):

        dados = []

        if (self.tipo_dados == 'csv'):
            dados = self.leitura_csv()
        elif (self.tipo_dados == 'json'):
            dados = self.leitura_json()
        elif self.tipo_dados == 'list':
            dados = self.path
            self.path = 'lista em memoria'
    
        return dados
    

    def getColumns(self):

        return list(self.dados[-1].keys())
    
    def renameColuns(self, key_mapping):
        new_dados= []

        for old_dict in self.dados:
            dict_temp = {}
            for old_key, value in old_dict.items():
                dict_temp[key_mapping[old_key]] = value
            
            new_dados.append(dict_temp)

        self.dados = new_dados
        self.nomesColunas = self.getColumns()

    
    def size_data (self):
        return len(self.dados)
    
    def join(dadosA, dadosB):
        combined_list = []
        combined_list.extend(dadosA.dados)
        combined_list.extend(dadosB.dados)

        return Dados(combined_list, 'list')
    
    def transformDateTable(self):
        dados_combinado_tabela = [self.nomesColunas]

        for row in self.dados:
            linha = []
            for coluna in self.nomesColunas:
                linha.append(row.get(coluna, 'Indisponível'))
            dados_combinado_tabela.append(linha)

        return dados_combinado_tabela
    

    def saveData(self, path):

        dados_combinados_tabela = self.transformDateTable()

        with open(path, 'w') as file:
            writer = csv.writer(file)
            writer.writerows(dados_combinados_tabela)






