import json
class metodos:
    """
    Uma classe com os seguintes:
    ________________________________________________________________________________________________________________
    |_________Metodo:___________|___________________________________Funcao:_________________________________________|
    | 1-Oganizado:              | enumera todos os itens nela presentes                                             |
    |___________________________|___________________________________________________________________________________|
    | 2-arquivo_existe          | Verifica se tem um arquivo Json                                                   |
    |___________________________|___________________________________________________________________________________|
    | 3-criar_arquivo           | Cria um arquivo Json organizado em dicionarios dentro deum lista                  |
    |___________________________|___________________________________________________________________________________|
    | 4-ler_arquivo             | Lê e organiza todos os itens do arquivo Json em uma Tabela                        |
    |___________________________|___________________________________________________________________________________|
    | 5-ler_indice              | Lê e organiza todos os itens  do arquivo Json em uma lista de nomes e indices     |
    |___________________________|___________________________________________________________________________________|
    | 6-adicionar_novos_Dados   | Adiciona novos dados ao arquivo Json                                              |
    |___________________________|___________________________________________________________________________________|
    | 7- apagar_dados           | Abre o arquivo Json e apaga todos os dados de um determinado atravez do indice    |
    |___________________________|___________________________________________________________________________________|
    | 8-validar_valor           | Pega um valor e so valida se estiver entre zero e o tal valor                     |
    |___________________________|___________________________________________________________________________________|
    | 9-registar                | Coleta todos dados para que possam ser adicionadas no arquivo Json                |
    |___________________________|___________________________________________________________________________________|
    | 10-ler_posicao            | Recebe um indice e abre o arquivo Json e exibe todos os dados com base no indice  |
    |___________________________|___________________________________________________________________________________|


                                Esta doclist foi criado por Eccleston Macuiane
                                           + informacoes: 
                                    Email: Eclestonmacuiane@gamil.com
                                    instagram: Eccleston Macuiane
                                    X  : Eccleston Macuiane
 
    """
    def __init__(self,nome):
        self._nome=nome
    def organizado(self,*opcoes):
        """
        Este metodo de o objetivo de:
        1-Receber varias Strings
        2-tranformar la em uma lista
        3-Organizar em uma lista enumerada
            Com os seguintes elementos:
            1-*opcoes: todas as strings
            2-key: as chaves ou a localizao na lista
            3-value: Os valores na lista 
        """
        
        for key,value in enumerate(opcoes):
            print(f'\t\033[0;32m{key+1}\033[m- \033[34m{value}\033[m')
    #verificando se existe um arquivo 
    def arquivo_existe(self,nome):
        """
        Este metodo de o objetivo de:
        1-Recber um arquivo Json 
        2-Verificar se o arquvo existe
          Com os seguintes elementos:
          1-nome: Nome do arquivo Json

        """
        try:
            with open(nome,'r') as arquivo:
                json.load(arquivo)
        except:
            return False
        else:
            return True


    #criando pela primeira vez arquivo json
    def criar_arquivo(self,arqu,dados=None):
        """
        Este metodo de o objetivo de:
        1-Receber nome de um arquivo e dados
        2-Criar um Arquivo Json e adicionar os dados 
          Com os seguintes elementos:
          1-arqu: nome para o arquivo que sera criado
          2-dados: dicionario de dados que serao adicionados no arquivo Json
        """
        try:
            with open (arqu,'wt+') as arquivo:
                json.dump(dados,arquivo,indent=4)
        except:
            print('Erro desconhecido')

    #ler o arquivo  
    def ler_arquivo(self):
        """
        Este metodo de o objetivo de:
        1-Abrir e ler o arquivo Json
        2-Organizar todo o conteudo do arquvo em uma tabela 
          Com os seguintes elementos:
          1-dado: Todo o conteudo dentro do arquivo Json
          2-p: Os indices ou posicoes dos conteudos
        """
        print(f'\n\033[7;36m  {'__________________________ DADOS PESSOAIS __________________________ ':^34}\033[m')
        try:
            with open('Banco de Dados __JSON__','r') as arquivo:
                dado=json.load(arquivo)
                print(f'\033[7;40m{'nome':<14}',end='')
                print(f'{'idade':<1}',end='')
                print(f'{'sexo':>10}',end='')
                print(f'{'nacinalidade':>20}',end='')
                print(f'{'Cidade':>22}\033[m')
                
                for p in range(0,len(dado)):
                    
                    print(f'{dado[p]['nome']:<14}',end='')
                    print(f' {dado[p]['idade']:<1}',end='')
                    print(f'{dado[p]['sexo']:>17}',end='')
                    print(f'{dado[p]['nacionalidade']:>14}',end='')
                    print(f'{dado[p]['Cidade']:>22}')

            print('-='*35)
        except:
            print('Erro')
    #ler o nome e o indice
    def ler_indice(self):
        """
        Este metodo de o objetivo de:
        1-Abrir e ler o arquivo Json
        2-Exibir os valores do arquivo formatado em uma lista com o nome e o indice 
          Com os seguintes elementos:
          1-dado: Conteudo do arquivo Json
          2-p: O indice ou posicao do conteudo[nome]
        """
        print()
        print('-='*34)
        print(f'Nome:',end='')
        print(f'{'Posicao:':>28}')
        print()
        try:
            with open('Banco de Dados __JSON__','r') as arquivo:
                dado=json.load(arquivo)
            for p in range(0,len(dado)):
                
                print(f'{dado[p]['nome']:<14}',end='')
                print(f'\t{p:>14}')
            print('-='*34)
            print()
        except:
            print('Erro')
    #adicionando novos dados
    def adicionar_novos_Dados(self,dado,novo_elemento):
        """
        Este metodo de o objetivo de:
          Adicionar novos dados ao arquivo Json
        """
        try:
            with open(dado,'rt',encoding='utf-8') as arquivo:
                dados=json.load(arquivo)
            #adicionar um novo elemento
            dados.append(novo_elemento)
            #salvar novamente no json
            with open('Banco de Dados __JSON__','wt+',encoding='utf-8') as arquivo:
                json.dump(dados,arquivo,indent=4,ensure_ascii=False)
        except:
            print('Erro')

    # apagando dados  use try e nao aceite valores menore ou maiores que o numero de indices

    def apagar_dados(self, indice=0):
        """
        Este metodo de o objetivo de:
          apagar dados do arquivo json com base no indice
        """
        try:
            with open('Banco de Dados __JSON__', 'r') as arquivo:
                dados = json.load(arquivo)

            if indice < 0 or indice >= len(dados):
                print(f"\033[31mErro:\033[m Índice {indice} fora do intervalo.")
                return

            item_removido = dados.pop(indice)

            with open('Banco de Dados __JSON__', 'w') as arquivo:
                json.dump(dados, arquivo, indent=4)

            print(f'Os dados \033[31m{item_removido['nome']}\033[m foram eliminados com sucesso.')
            print('-=' * 36)

        except FileNotFoundError:
            print("\033[31mErro:\033[m Arquivo 'banco_de_dados.json' não encontrado.")
        except json.JSONDecodeError:
            print("\033[31mErro:\033[m O conteúdo do arquivo JSON está mal formatado.")
        except Exception as e:
            print(f"\033[31mErro inesperado:\033[m {e}")


    #validando os valores
    def validar_valor(self,valor):
        """
        Este metodo de o objetivo de:
          validar a opcao se a opcao estiver entre zero e o valor
        """
        while True:
            from time import sleep
            try:
                while True:
                    deseja=int(input('Digte A Opcao Desejada:'))
                    if  deseja>valor<=deseja:
                        print('\033[31mvalor incorreto por favor digite novamente\033[m')
                        sleep(0.5)
                    else:
                        break
            except ValueError:
                print('\033[31merro de valor! por favor digite numeros\033[m')
            except:
                print('\033[31mocorreu um erro por favor digite novamente\033[m')
            else:
                return deseja
    # registar dados
    def registar(self):
        """
        Este metodo de o objetivo de:
          Recolher todos os novos dados e retonar um dicionario 
        """
        from time import sleep
        ifo={}
        ifo.clear()
        n=input('nome: ').title()
        ifo['nome']=n
        while True:
            try:
                id=int(input('idade: '))
                ifo['idade']=id
                break
            except:
                print('por favor digite a idade correta (numero inteiro)')
            
                
        while True:
            sexo=input('sexo: [M / F] ').lower()
            if sexo  in 'mM' or sexo  in 'Ff':
                if sexo in 'Mm':
                    sexo='Masculino'
                else:
                    sexo='Femenino'
                ifo['sexo']=sexo
                break
            else:
                print('por favor digite o sexo masculino ou femenino')

        nat=input('Cidade: ').title()
        ifo['Cidade']=nat
        nac=input('nacionalidade: ').title()
        ifo['nacionalidade']=nac
        print('A regitrar',end='')
        for i in range(0,3):
            print('.',end='',flush=True)
            sleep(0.5)
        print()
        print(f'O sr(a) "{ifo['nome']}" foi registrado com sucesso!')
        print()
        print('-='*36)
        return ifo
        
    #lendo um determinado elemento
    def ler_posicao(self):
        """
        Este metodo de o objetivo de:
          Ler dados de um determido elemento com base no indice
        """
        with open('Banco de Dados __JSON__','rt') as arquvo:
            dados=json.load(arquvo)
            numero_indice=len(dados)-1
        
        while True:
            try:
                while True:
                    indice=int(input(' Digite a Posicao Do Elemento em particular desejado: '))
                    if  indice>numero_indice\
                        or indice<0:
                        print('\n\033[31mOcorreu um erro de posicao!\033[m')
                        print(f'\033[31mPor Favor Digite Uma Posicao Que Esteja Entre:\033[m 0 \033[31me\033[m {numero_indice} ')
                    else:
                        break

            except:
                print('Erro')
            
            else:
                print(f'\n\033[7;36m  {'___________________________ DADO PESSOAL ___________________________ ':^34}\033[m')
                print(f'\n\033[7;40m{'nome':<14}',end='')
                print(f'{'idade':<1}',end='')
                print(f'{'sexo':>10}',end='')
                print(f'{'nacinalidade':>20}',end='')
                print(f'{'Cidade':>22}\033[m')
                print(f'{dados[indice]['nome']:<14}',end='')
                print(f' {dados[indice]['idade']:<1}',end='')
                print(f'{dados[indice]['sexo']:>17}',end='')
                print(f'{dados[indice]['nacionalidade']:>14}',end='')
                print(f'{dados[indice]['Cidade']:>22}')
                print()
                print('-='*36)
                
                
                break


#Foi um prazer criar te querido codigo...