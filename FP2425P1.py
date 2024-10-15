# This is the Python script for your project

# Autor: Guilherme Esteves 
# Nº IST: 114298

#2.1

#função que devolve True ou False consoante é um tabuleiro válido ou não
def eh_tabuleiro(tab):
    if isinstance(tab, tuple):
        if not 2 <= len(tab) <= 100: 
            return False
        for linha in tab:
            if not isinstance(linha, tuple):
                return False
            if not 2 <= len(linha) <= 100: 
                return False
            if len(linha) != len(tab[0]):
                    return False
            for elem in linha:
                if not isinstance(elem, int):
                    return False
                if elem != 0 and elem != -1 and elem != 1:
                    return False
    else:
        return False

    return True

#função que devolve True ou False consoante o int corresponde a uma posição num tabuleiro
def eh_posicao(pos):
    if isinstance(pos, int) and 1 <= pos <= 100*100:
        return True
    return False

#recebe um tabuleiro e devolve um tuplo formado pelo numero de linhas m e colunas n do tabuleiro
def obtem_dimensao(tab):
    m = len(tab)
    n = len(tab[0])
    dimensao = (m, n)
    return dimensao

#recebe um tabuleiro e uma posição neste, e devolve o valor contido nessa posição
def obtem_valor(tab, pos):
    n = 1
    for linha in tab:
            for elem in linha:
                if n == pos:
                    return elem
                else:
                    n += 1

#recebe um tabuleiro e uma posição deste, e devolve um tuplo com todas as posições que formam a coluna 
#em que esta contida esta posição (ordenadas crescentemente)
def obtem_coluna(tab, pos):
    num_colunas = len(tab[0]) 
    coluna = ()
    coluna_index = (pos - 1) % num_colunas 

    for i in range(len(tab)):
        coluna = coluna + (coluna_index + 1,)
        coluna_index += len(tab[0])

    return coluna

#recebe um tabuleiro e uma posição deste, e devolve um tuplo com todas as posições que formam a linha 
#em que esta contida esta posição (ordenadas crescentemente)
def obtem_linha(tab, pos):
    num_colunas = len(tab[0])
    index_linha = (pos - 1) // num_colunas
    linha_elem = tab[index_linha]
    linha = ()
    for i in range(num_colunas):
        posicao = (index_linha * num_colunas) + i + 1
        linha = linha + (posicao,)
    return linha

#Recebe um tabuleiro e uma posiçcão do tabuleiro,
# e devolve o tuplo formado por dois tuplos
# correspondentes à diagonal e antidiagonal que passam pela posição, respetivamente
def obtem_diagonais(tab, pos):
    #aqui guardamos nestas variaveis o num de linhas e colunas total do tabuleiro
    num_linhas = len(tab)
    num_colunas = len(tab[0])
    
    #aqui guardamos os index da linha e coluna da posição que nos foi fornecida
    linha_index = (pos - 1) // num_colunas
    coluna_index = (pos - 1) % num_colunas

    diagonal = ()
    antidiagonal = ()

    #copiamos os index para variaveis que possamos 'gastar' para encontrar as posições da diagonal
    # e vamos fazendo isto cada vez que queremos formar uma nova parte da diagonal/antidiagonal
    m, n = linha_index, coluna_index

    #formamos a parte esquerda da diagonal
    while m >= 0 and n >= 0:
        diagonal = ((m * num_colunas + n + 1),) + diagonal
        m -= 1
        n -= 1

    #formamos a parte direita da diagonal 
    m, n = linha_index + 1, coluna_index + 1
    while m < num_linhas and n < num_colunas:
        diagonal =  diagonal + ((m * num_colunas + n + 1),)
        m += 1
        n += 1
    
    #formamos a parte esquerda da antidiagonal
    m, n = linha_index, coluna_index
    while m < num_linhas and n >= 0:
        antidiagonal = ((m * num_colunas + n + 1),) + antidiagonal
        m += 1
        n -= 1
    
    #formamos a parte direita da antidiagonal
    m, n = linha_index - 1, coluna_index + 1
    while m >= 0 and n < num_colunas:
        antidiagonal += ((m * num_colunas + n + 1),)
        m -= 1
        n += 1

    return (diagonal, antidiagonal)

#Recebe um tabuleiro em forma de tuplo e converte-o para string
# de forma a que esta fique em formato de tabuleiro quando leva print 
def tabuleiro_para_str(tab):
    num_colunas = len(tab[0])
    string_linhas = ''

    #Vamos linha a linha colocar o separador entre linhas
    for i, linha in enumerate(tab):
        if i > 0: 
            string_linhas += '\n|' + ((num_colunas-2) * '   |') + '   |\n'
        
        #Vamos, dentro de cada linha, colocar o separador entre as posições
        # e colocamos o símbolo que identifica o estado da posição
        for j, elem in enumerate(linha):
            if j > 0: 
                string_linhas += '---'
            if elem == 1:
                string_linhas += 'X'
            elif elem == -1:
                string_linhas += 'O'
            elif elem == 0:
                string_linhas += '+'

    return string_linhas


#2.2

#Recebe um tabuleiro e uma posição; e devolve True se a posição corresponde a uma posição do tabuleiro,
# e False caso contrário. Erro para argumentos inválidos.
def eh_posicao_valida(tab, pos):
    if not eh_tabuleiro(tab) or not eh_posicao(pos):
        raise ValueError('eh_posicao_valida: argumentos invalidos')
    
    num_linhas = len(tab)
    num_colunas = len(tab[0]) 
    if not 1 <= pos <= (num_linhas * num_colunas):
        return False
    return True

#Recebe um tabuleiro e uma posição do tabuleiro,
# e devolve True se a posição corresponde a uma posição livre, e False caso contrário. Erro para argumentos inválidos
def eh_posicao_livre(tab, pos):
    if not eh_tabuleiro(tab) or not eh_posicao(pos) or not eh_posicao_valida(tab, pos):
        raise ValueError('eh_posicao_livre: argumentos invalidos')
    
    return obtem_valor(tab, pos) == 0

#Recebe um tabuleiro e devolve o tuplo com todas as posições livres do tabuleiro, ordenadas crescentemente
#Erro para argumentos inválidos
def obtem_posicoes_livres(tab):
    if eh_tabuleiro(tab) is False:
        raise ValueError("obtem_posicoes_livres: argumento invalido")
    
    num_colunas = len(tab[0])
    pos_livres = ()
    for i, linha in enumerate(tab):
        for j, elem in enumerate(linha):
            if elem == 0:
                pos_livres += (i * num_colunas + j + 1,)

    return pos_livres

#Recebe um tabuleiro e um inteiro identificando um jogador 
#  1 -> pedras pretas; -1 -> pedras brancas
#e devolve o tuplo com todas as posições do tabuleiro ocupadas por pedras do jogador, ordenadas crescenemente.
def obtem_posicoes_jogador(tab, jog):
    if not eh_tabuleiro(tab):
        raise ValueError('obtem_posicoes_jogador: argumentos invalidos')
    if jog != 1 and jog != -1:
        raise ValueError('obtem_posicoes_jogador: argumentos invalidos')

    num_colunas = len(tab[0])
    pos_jogador= ()
    for i, linha in enumerate(tab):
        for j, elem in enumerate(linha):
            if elem == jog:
                pos_jogador += (i * num_colunas + j + 1,)

    return pos_jogador

def obtem_posicoes_adjacentes(tab, pos):
    if not eh_tabuleiro(tab) or not eh_posicao(pos) or not eh_posicao_valida(tab, pos):
        raise ValueError('obtem_posicoes_adjacentes: argumentos invalidos')
    
    pos_adjacentes = ()

    num_linhas = len(tab)
    num_colunas = len(tab[0])

    linha_index = (pos - 1) // num_colunas
    coluna_index = (pos - 1) % num_colunas

    #Aqui vamos percorrer apenas as linhas adjacentes (ou a propria linha) à linha da posicao pedida
    for i in range(max(0, linha_index - 1), min(num_linhas, linha_index + 2)):
        #Dentro de cada uma das linhas adjacentes vamos percorrer apenas as que estão em colunas adjacentes 
        # (ou na propria coluna) à posicao pedida
        for j in range(max(0, coluna_index - 1), min(num_colunas, coluna_index + 2)):   
            if i == linha_index and j == coluna_index:
                continue  #Aqui evitamos adicionar o pos ao tuplo das pos_adjacentes
            adj_pos = i * num_colunas + j + 1 #determinamos a posição em questão e concatenamos
            pos_adjacentes += (adj_pos,)

    return pos_adjacentes

#Função que converte uma posição do tabuleiro em coordenadas, utilizando os indexs da linha e coluna
def converte_posicao(tab, pos):
    num_colunas = len(tab[0])
    linha_index = (pos - 1) // num_colunas
    coluna_index = (pos - 1) % num_colunas
    return linha_index, coluna_index

#Função que calcula a distância de uma posição ao centro
# utilizando os indexs da linha e coluna de uma posição 
def calcula_distancia(linha1, coluna1, linha2, coluna2):
         return max(abs(linha2 - linha1), abs(coluna2 - coluna1))

#Ordena as posições fornecidas com base nos critérios: distância ao centro e nº posiçao, respetivamente
def ordena_posicoes_tabuleiro(tab, tup):
    if not eh_tabuleiro(tab):
        raise ValueError('ordena_posicoes_tabuleiro: argumentos invalidos')
    if not isinstance(tup, tuple):
        raise ValueError('ordena_posicoes_tabuleiro: argumentos invalidos')
    if tup:
        for pos in tup:    
            if not eh_posicao(pos) or not eh_posicao_valida(tab, pos):
                raise ValueError('ordena_posicoes_tabuleiro: argumentos invalidos')
    
    num_linhas = len(tab)
    num_colunas = len(tab[0])

    #Calculamos a posição central do tabuleiro com base nos critérios do enunciado
    #Quando o num de linhas/colunas é par, ou seja, tem duas posiçoes centrais, escolhemos a de maiores coordenadas
    linha_central = (num_linhas)// 2
    coluna_central = (num_colunas) // 2 

    #Vamos colocar numa lista os pares, posição e distância ao elemento central de cada uma das
    # posições fornecidas no tuplo
    lista_posicoes = []

    for pos in tup:
        linha_pos, coluna_pos = converte_posicao(tab, pos)
        distancia = calcula_distancia(linha_pos, coluna_pos, linha_central, coluna_central)
        lista_posicoes.append((pos, distancia))
    
    #Encontra o index do menor par da lista que criamos anteriormente
    for i in range(len(lista_posicoes)):
        min_index = i
        
        #Verifica se a posição j tem uma distância menor ou, em caso de empate, uma posição menor
        for j in range(i+1, len(lista_posicoes)):
            if (lista_posicoes[j][1] < lista_posicoes[min_index][1]) or \
               (lista_posicoes[j][1] == lista_posicoes[min_index][1] and \
                lista_posicoes[j][0] < lista_posicoes[min_index][0]):
                min_index = j

        #Faz a troca entre o elemento na posição com o de menor distância/valor
        lista_posicoes[i], lista_posicoes[min_index] = lista_posicoes[min_index], lista_posicoes[i]

    #Retira apenas as posiçoes da lista (já ordenada) de pares para um tuplo
    posicoes_ordenadas = tuple(pos for pos, _ in lista_posicoes)
    
    return posicoes_ordenadas

#Marca a posição fornecida com a peca do jogador em questão
def marca_posicao(tab, pos, jog):
    if not eh_tabuleiro(tab) or not eh_posicao(pos):
        raise ValueError('marca_posicao: argumentos invalidos')
    if not eh_posicao_valida(tab, pos) or not eh_posicao_livre(tab, pos):
        raise ValueError('marca_posicao: argumentos invalidos')
    if jog != 1 and jog != -1:
        raise ValueError('marca_posicao: argumentos invalidos')
    
    num_colunas = len(tab[0])

    linha_index = (pos - 1) // num_colunas
    coluna_index = (pos - 1) % num_colunas
    tab = list(tab)
    row = list(tab[linha_index])
    row[coluna_index] = jog
    tab[linha_index] = tuple(row)
    tab = tuple(tab)

    return tab

#Converte um tuplo com posições de um tab para um tuplo 
    # com os respetivos elementos que ocupam as posições
def pos_para_elem(tab, tpl):
        num_colunas = len(tab[0]) 
        tuplo_elementos = ()
        for pos in tpl:
            linha_index = (pos - 1) // num_colunas
            coluna_index = (pos - 1) % num_colunas
            
            tuplo_elementos = tuplo_elementos + (tab[linha_index][coluna_index],)

        return tuplo_elementos

#Verifica se exitem pelo menos k elementos seguidos de num jog num tuplo
def cont_elem_seguidos(tab, tpl, jog, k):
        cont = 0
        for elem in pos_para_elem(tab, tpl):
            if elem == jog:
                cont += 1
                if cont >= k:
                    return True
            else:
                cont = 0

        return False

#Verifica se existem k valores seguidos do jog nas linhas, colunas e diagonais em a pos fornecida se encontra
def verifica_k_linhas(tab, pos, jog, k):
    if not eh_tabuleiro(tab) or not eh_posicao(pos):
        raise ValueError('verifica_k_linhas: argumentos invalidos')
    if not eh_posicao_valida(tab, pos):
        raise ValueError('verifica_k_linhas: argumentos invalidos')
    
    num_linhas = len(tab)
    num_colunas = len(tab[0]) 

    if jog != 1 and jog != -1:
        raise ValueError('verifica_k_linhas: argumentos invalidos')
    if not isinstance(k, int) or not 1 <= k <= num_linhas * num_colunas:
        raise ValueError("verifica_k_linhas: argumentos invalidos")
    
    if obtem_valor(tab, pos) != jog:
        return False

    #Verificar para a linha, coluna e diagonais que passam em pos, se existem k elementos seguidos
    linha = obtem_linha(tab, pos)
    if cont_elem_seguidos(tab, linha, jog, k):
        return True
    
    coluna = obtem_coluna(tab, pos)
    if cont_elem_seguidos(tab, coluna, jog, k):
        return True
    
    diagonal, antidiagonal = obtem_diagonais(tab, pos)
    if cont_elem_seguidos(tab, diagonal, jog, k):
        return True
    
    if cont_elem_seguidos(tab, antidiagonal, jog, k):
        return True
    
    return False

#2.3

#Verifica se o jogo de um tab já terminou
# ou seja, se um jogador ja colocou k peças seguidas ou se já não há posições livres
def eh_fim_jogo(tab, k):
    if not eh_tabuleiro(tab):
        raise ValueError('eh_fim_jogo: argumentos invalidos')
    if not isinstance(k, int) or not 0 <= k <= 100*100:
        raise ValueError('eh_fim_jogo: argumentos invalidos')
    
    if  len(obtem_posicoes_livres(tab)) == 0:
        return True
    
    num_colunas = len(tab)

    for linha in tab:
        for elem in linha:
            pos = tab.index(linha) * num_colunas + linha.index(elem) + 1
            if verifica_k_linhas(tab, pos, -1, k) or verifica_k_linhas(tab, pos, 1, k):
                return True
            
    return False

#Pede ao utilizador para introduzir uma posição livre até ele o fazer
def escolhe_posicao_manual(tab):
    if not eh_tabuleiro(tab):
        raise ValueError('escolhe_posicao_manual: argumento invalido')
    
    while True:
        pos_escolhida = input('Turno do jogador. Escolha uma posicao livre: ')
        if pos_escolhida.isdigit():
            pos_manual = int(pos_escolhida)
            if eh_posicao_valida(tab, pos_manual) and eh_posicao_livre(tab, pos_manual):
                return pos_manual

#Função auxiliar que recebe um jog e um tab finalizado e retorna True se o jog venceu e False caso contrário
def jog_eh_vencedor(tab, jog, k):
    if not eh_fim_jogo(tab, k):
        raise ValueError('obtem_vencedor: argumento inválido')
    num_posicoes = len(tab) * len(tab[0])
    
    for posicao in range(1, num_posicoes + 1):
        if verifica_k_linhas(tab, posicao, jog, k):
            return True
        
    return False

#Funcao auxiliar que devolve True se um tab é vazio
def eh_tab_vazio(tab):
    num_posicoes = len(tab) * len(tab[0])

    if len(obtem_posicoes_livres(tab)) == num_posicoes:
        return True

def nivel_facil(tab, jog, k):
            
        pos_livres = obtem_posicoes_livres(tab)
        pos_c_adjacente_desordenadas = ()

        for p1 in pos_livres:
            for p2 in obtem_posicoes_adjacentes(tab, p1):
                if obtem_valor(tab, p2) == jog:
                    pos_c_adjacente_desordenadas += (p1,)

        pos_adjacentes_ordenadas = ordena_posicoes_tabuleiro(tab, pos_c_adjacente_desordenadas)
        pos_livres_ordenadas = ordena_posicoes_tabuleiro(tab, pos_livres)             
        opcoes_jogada_ordenadas = pos_adjacentes_ordenadas + pos_livres_ordenadas
        
        return opcoes_jogada_ordenadas[0]

def nivel_normal(tab, jog, k):

        pos_livres = obtem_posicoes_livres(tab)
        jogadas = ()
        l = k
        
        while l > 0:
            
            jogadas_ofensivas_equalitativas = ()
            for p1 in pos_livres:
                if verifica_k_linhas(marca_posicao(tab, p1, jog), p1, jog, l):
                    jogadas_ofensivas_equalitativas += (p1,)

                jogadas_ofensivas_equalitativas_ordenadas = ordena_posicoes_tabuleiro(tab, jogadas_ofensivas_equalitativas)
            

            jogadas_defensivas_equalitativas = ()
            for p2 in pos_livres:    
                if verifica_k_linhas(marca_posicao(tab, p2, -jog), p2, -jog, l):
                    jogadas_defensivas_equalitativas += (p2,)

                jogadas_defensivas_equalitativas_ordenadas = ordena_posicoes_tabuleiro(tab, jogadas_defensivas_equalitativas)
                
            jogadas = jogadas + jogadas_ofensivas_equalitativas_ordenadas + jogadas_defensivas_equalitativas_ordenadas
            
            l -= 1

        return jogadas[0]

def nivel_dificil(tab, jog, k):
        pos_livres = obtem_posicoes_livres(tab)

        if eh_tab_vazio(tab):
            return 1
        
        for p in pos_livres:
            if verifica_k_linhas(marca_posicao(tab, p, jog), p, jog, k):
                return p   

        for p in pos_livres:
                if verifica_k_linhas(marca_posicao(tab, p, -jog), p, -jog, k):
                    return p
                
      

        posicoes_vitoria = ()
        posicoes_empate = ()
        

        for p in pos_livres:
            posicao = p
            tab_simulacao = marca_posicao(tab, posicao, jog)
            jog_atual = jog
            
            while not eh_fim_jogo(tab_simulacao,k):
                jog_atual = jog_atual * (-1)
                posicao = escolhe_posicao_auto(tab_simulacao, jog_atual, k, 'normal')
                tab_simulacao = marca_posicao(tab_simulacao, posicao, jog_atual) 
                if eh_fim_jogo(tab_simulacao,k):
                    break

                jog_atual = jog_atual * (-1)
                posicao = escolhe_posicao_auto(tab_simulacao, jog_atual, k, 'normal')
                tab_simulacao = marca_posicao(tab_simulacao, posicao, jog_atual)
            

            if jog_eh_vencedor(tab_simulacao, jog_atual, k):
               posicoes_vitoria += (p,) 
               
            elif len(obtem_posicoes_livres(tab_simulacao)) == 0 and not jog_eh_vencedor(tab_simulacao, -jog_atual, k):
                posicoes_empate += (p,)

        if posicoes_vitoria:
            return ordena_posicoes_tabuleiro(tab, posicoes_vitoria)[0]
        elif posicoes_empate:
            return ordena_posicoes_tabuleiro(tab, posicoes_empate)[0]
        else:
            return ordena_posicoes_tabuleiro(tab, pos_livres)[0]

#Recebe um tab, um jog, um k e um nivel de dificuldade, e escolhe uma posicao vazia do tab automaticamento.
#O seu modo de escolha depende do nível de dificuldade escolhido
def escolhe_posicao_auto(tab, jog, k, lvl):
    if not eh_tabuleiro(tab):
        raise ValueError('escolhe_posicao_auto: argumentos invalidos')
    if eh_fim_jogo(tab, k):
        raise ValueError('escolhe_posicao_auto: argumentos invalidos')
    if jog != 1 and jog != -1:
        raise ValueError('escolhe_posicao_auto: argumentos invalidos')
    if not 1 <= k <= 100:
        raise ValueError('escolhe_posicao_auto: argumentos invalidos')
    if lvl != 'facil' and lvl != 'normal' and lvl != 'dificil':
        raise ValueError('escolhe_posicao_auto: argumentos invalidos')

    if lvl == 'facil':
        return nivel_facil(tab, jog, k)
             
    if lvl == 'normal':
        return nivel_normal(tab, jog, k)

    if lvl == 'dificil':
        return nivel_dificil(tab, jog, k)

#Funcao final que executa o jogo, usando as funcoes anteriores
def jogo_mnk(cfg, jog, lvl):

    m = cfg[0]
    n = cfg[1]
    k = cfg[2]
    tab = ()
    for i in range(1, m+1):
        linha = []
        for j in range(1, n+1):
            linha.append(0)
        tab = tab + (tuple(linha),)
    

    print('Bem-vindo ao JOGO MNK.')
    if jog == 1:
        print("O jogador joga com 'X'.")
    if jog == -1:
        print("O jogador joga com 'O'.")

    print(tabuleiro_para_str(tab))

    while not eh_fim_jogo(tab, k):
        #Caso o jogador seja as peças pretas (1), comeca ele a jogar
        if jog == 1:
            tab = marca_posicao(tab, escolhe_posicao_manual(tab), jog)
            print(tabuleiro_para_str(tab))
        #Caso contrario comeca o bot
        else:
            print (f'Turno do computador ({lvl}):')
            tab = marca_posicao(tab, escolhe_posicao_auto(tab, -jog, k, lvl), -jog)
            print(tabuleiro_para_str(tab))
        
        #se o jogo acabar a meio do loop, sair do mesmo
        if eh_fim_jogo(tab, k):
            break
        
        #jogada seguinte, consoante quem jogou antes
        if jog == 1:
            print (f'Turno do computador ({lvl}):')
            tab = marca_posicao(tab, escolhe_posicao_auto(tab, -jog, k, lvl), -jog)
            print(tabuleiro_para_str(tab))   
        else:
            tab = marca_posicao(tab, escolhe_posicao_manual(tab), jog)
            print(tabuleiro_para_str(tab))
            
    #Dizer o desfecho do jogo para o jogador manual e retorna o jog vencedor
    if jog_eh_vencedor(tab, jog, k):
        print('VITORIA')
        return jog
    elif jog_eh_vencedor(tab, -jog, k):
        print('DERROTA')
        return -jog
    else:
        print('EMPATE')
        return 0


