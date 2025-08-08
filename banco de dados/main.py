#banco de dados
from funcoes.funcoes_dados import metodos
import cores
from time import sleep
funcoes=metodos('___________________________Banco de dados___________________________')
# nomeando o arquivo
arquivo='Banco de Dados __JSON__'
print(f'\033[7;36m {funcoes._nome}\033[m')
dados=[]
#dados do administrador
ifo={'nome':'Eccleston','idade':16,'sexo':'masculino',
     'Cidade':'maputo','nacionalidade':'mocambicano'}
dados.append(ifo.copy())
#verificando se existe o arquivo
if not funcoes.arquivo_existe(arquivo):
    funcoes.criar_arquivo(arquivo,dados)


#programa principal
while True:
    cores.ql()
    #mostrando as opcoes     
    print('\033[0;36m Opcoes:\033[m')
    funcoes.organizado('Dados Pessoais', 'Alguem em especifico','Registar','Remover Elemento','Sair')
    sleep(0.3)
    deseja=funcoes.validar_valor(5)
    #ver dados de usuario

    #ver todos os dados  
    if deseja==1:
        funcoes.ler_arquivo()
   
    # ver de alguem especifico
    elif deseja==2:
        print(f'\n\033[0;36m Opcoes: \033[m')
        #mostrando os nomes e posicoes dos usuarios
        funcoes.ler_indice()
        sleep(0.5)
        # digite a posicao##
        funcoes.ler_posicao()
    #registar um  novo usuario    
    elif deseja==3:
        a=funcoes.registar()
    ## aqui deve ser adicionado o dicionariro no arquvo json
        funcoes.adicionar_novos_Dados(arquivo,a)
      
    #remover elemento #####validar valore que >>>>>> vc sabe e verificar se o valor bate com o numero de indice
    elif deseja==4:
        funcoes.ler_indice()
        i=int(input('que elemento desejas eliminar? '))
        funcoes.apagar_dados(i)

    
     
    #sair
    elif deseja==5:
        print('Saindo do programa',end='')
        for i in range(3):
            print('.',end='',flush=True)
            sleep(0.3)
        print('\n\033[42m========================foi um prazer ajudar!========================\033[m')
        break
    #caso nao tenha 
    else:
        print(f'\033[31mErro ! nao exite opcao: <<\033[m \033[0;36m  {deseja}\033[m >> por fovor tente novamente\033[m') 
        sleep(0.5) 
    d=input('\n\033[0;32m Precione ENTER para continuar ou 999 para sair...\033[m')
    
    
    #fazendo "D" ser um breakpoit
    try:
        d=int(d)
        if d==999:
            print('Saindo do programa',end='')
            for i in range(3):
                print('.',end='',flush=True)
                sleep(0.3)
            print('\n\033[42m========================foi um prazer ajudar!========================\033[m')
            break
    except:
        pass
    else:
        continue

#A proxima versao vem com interface tkinter