# 2.1.1 TAD posicao
def cria_posicao(col, lin):
    """
    Cria uma posição válida representada por uma coluna e linha.

    Parâmetros:
    col (str): Coluna representada por uma letra de 'a' a 'j'.
    lin (int): Linha representada por um número entre 1 e 10.

    Retorna:
    tuple: A posição criada como um par (col, lin).

    Levanta:
    ValueError: os parametros tiverem errados.
    """
    col_possiveis= ('a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j')
    if col not in col_possiveis or len(col)!=1:
        raise ValueError ('cria_posicao: argumentos invalidos')
    if not type(lin)==int or not (1<= lin<=10):
        raise ValueError ('cria_posicao: argumentos invalidos')
    return (col, lin)

def obtem_pos_col(p):
    """
    Retorna a coluna de uma posição.

    Parâmetros:
        p (tuple): Posição como um par (col, lin).

    Retorna:
        str: Coluna da posição.
    """
    return p[0]

def obtem_pos_lin(p):
    """
    Verifica se um argumento é uma posição válida.

    Parâmetros:
        arg: Argumento a ser verificado.

    Retorna:
        bool: True se o argumento é uma posição válida, False caso contrário.
    """
    return p[1]

def eh_posicao(arg):
    """
    Verifica se duas posições são iguais.

    Parâmetros:
        p1, p2 (tuple): As posições a serem comparadas.

    Retorna:
        bool: True se as posições são iguais, False caso contrário.
    """
    col_possiveis= ('a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j')
    if isinstance(arg, tuple) and (len(arg)==2 or len(arg)==3) and obtem_pos_col(arg) in col_possiveis and type(obtem_pos_lin(arg))==int and 0< obtem_pos_lin(arg)<=10:
        return True
    return False 

def posicoes_iguais(p1, p2):
    """
    Verifica se duas posições são iguais.

    Parâmetros:
        p1, p2 (tuple): As posições a serem comparadas.

    Retorna:
        bool: True se as posições são iguais, False caso contrário.
    """
    if eh_posicao(p1) and eh_posicao(p2):
        return p1==p2
    return False

def posicao_para_str(p):
    """
    Converte uma posição para uma representação em string.

    Parâmetros:
        p (tuple): Posição como um par (col, lin).

    Retorna:
        str: Representação da posição em formato string.
    """

    posicao_str= obtem_pos_col(p)+ str(obtem_pos_lin(p))
    return posicao_str

def str_para_posicao(s):
    """
    Converte uma string para uma posição válida.

    Parâmetros:
        s (str): String representando uma posição.

    Retorna:
        tuple: Posição representada pela string.

    Levanta:
        ValueError: Se a string `s` não representa uma posição válida.
    """

    col= obtem_pos_col(s)
    lin= int(obtem_pos_lin(s))
    return cria_posicao(col, lin)

#2.1.1 alto nivel
def eh_posicao_valida(p, n):
    """
    Verifica se uma posição é válida no tabuleiro de tamanho 2*n.

    Parâmetros:
        p (tuple): Posição como um par (col, lin).
        n (int): Número de orbits (2 <= n <= 5).

    Retorna:
        bool: True se a posição é válida, False caso contrário.
    """

    col_possiveis = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j']
    lin_possivel = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

    if not (len(p)==2 or len(p)==3) and not isinstance(p, tuple) and not type(obtem_pos_lin(p))==int:
        return False
    if obtem_pos_lin(p) not in lin_possivel[:2*n]:
        return False
    
    if obtem_pos_col(p) not in col_possiveis[:2*n]:
        return False
    
    return True 

def obtem_posicoes_adjacentes(p, n, d):

    """
    Obtém as posições adjacentes de uma posição no tabuleiro de tamanho 2*n.

    Parâmetros:
        p (tuple): Posição como um par (col, lin).
        n (int): Número de orbits (2 <= n <= 5).
        d (bool): Direção da adjacência (True para adjacentes ortogonais e diagonais, False para adjacentes ortogonais apenas).

    Retorna:
        tuple: Tupla com as posições adjacentes válidas.
    """

    col_possiveis = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j']
    lin_possivel = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

    col = obtem_pos_col(p)  
    lin = obtem_pos_lin(p)  

    adjacentes= []

    adjacentes_possiveis = [(col, lin - 1), (chr(ord(col) + 1), lin - 1), (chr(ord(col) + 1), lin),
                        (chr(ord(col) + 1), lin + 1), (col, lin + 1), (chr(ord(col) - 1), lin + 1),
                        (chr(ord(col) - 1), lin), (chr(ord(col) - 1), lin - 1)]

    if not d:
        for i in range(0, len(adjacentes_possiveis), 2):
            c, l = adjacentes_possiveis[i]
            if c in col_possiveis and l in lin_possivel:
                pos=cria_posicao(c,l)
                if eh_posicao_valida(pos, n):#abestracao????
                    adjacentes.append(pos)

    if d:
        for c, l in adjacentes_possiveis:
            if c in col_possiveis and l in lin_possivel:
                pos=cria_posicao(c,l)
                if eh_posicao_valida(pos, n):
                    adjacentes.append(pos)

    return tuple(adjacentes)

def distancia_ao_centro(p, n):

    """
    Calcula a distância de uma posição ao centro do tabuleiro.

    Parâmetros:
        p (tuple): Posição como um par (col, lin).
        n (int): Número de orbits (2 <= n <= 5).

    Retorna:
        float: Distância da posição ao centro do tabuleiro.
    """
    col_possiveis = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j']
    lin_possivel = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    
    col = obtem_pos_col(p)  
    lin = obtem_pos_lin(p)  

    if col in col_possiveis and lin in lin_possivel:
        pos= cria_posicao(col,lin)

    centro = n + 0.5 
    return max(abs(ord(obtem_pos_col(pos))-(ord('a')-1) - centro), abs(obtem_pos_lin(pos) - centro))

def ordena_posicoes(t, n):

    """
    Ordena uma tupla de posições com base na distância ao centro do tabuleiro, linha e coluna.

    Parâmetros:
        t (tuple): Tupla de posições a serem ordenadas.
        n (int): Número de orbits (2 <= n <= 5).

    Retorna:
        tuple: Tupla de posições ordenadas.
    """

    col_possiveis = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j']
    lin_possivel = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    
    lista_distancia = []
    for c, l in t:
        if c in col_possiveis and l in lin_possivel:
            pos = cria_posicao(c,l)
            distancia = (distancia_ao_centro(pos, n), pos)
            lista_distancia.append(distancia)
    # Ordenar primeiro pela distância ao centro, depois pela linha e finalmente pela coluna (ordem alfabética)
    lista_distancia.sort(key= lambda x: (x[0], x[1][1], x[1][0])) 

    posicoes_ordenadas = [d[1] for d in lista_distancia]
    
    return tuple(posicoes_ordenadas)


#2.1.2 TAD pedra
def cria_pedra_branca():
    """
    Cria e retorna uma pedra branca.

    Retorna:
        str: Representação da pedra branca.
    """
    return 'O'

def cria_pedra_preta():
    """
    Cria e retorna uma pedra preta.

    Retorna:
        str: Representação da pedra preta.
    """
    return 'X'

def cria_pedra_neutra():
    """
    Cria e retorna uma pedra neutra.

    Retorna:
        str: Representação da pedra neutra.
    """
    return ' '

def eh_pedra(arg):
    """
    Verifica se um argumento é uma pedra válida (branca, preta ou neutra).

    Parâmetros:
        arg: Argumento a ser verificado.

    Retorna:
        bool: True se o argumento é uma pedra válida, False caso contrário.
    """

    if arg in [cria_pedra_branca(),cria_pedra_preta(),cria_pedra_neutra()]:
        return True
    return False

def eh_pedra_branca(p):
    """
    Verifica se uma pedra é branca.

    Parâmetros:
        p: Pedra a ser verificada.

    Retorna:
        bool: True se a pedra é branca, False caso contrário.
    """
    if p== cria_pedra_branca():
        return True
    return False

def eh_pedra_preta(p):
    """
    Verifica se uma pedra é preta.

    Parâmetros:
        p: Pedra a ser verificada.

    Retorna:
        bool: True se a pedra é preta, False caso contrário.
    """
    if p == cria_pedra_preta():
        return True
    return False

def eh_pedra_neutra(p):
    """
    Verifica se uma pedra é neutra.

    Parâmetros:
        p: Pedra a ser verificada.

    Retorna:
        bool: True se a pedra é neutra, False caso contrário.
    """
    if p == cria_pedra_neutra():
        return True
    return False

def pedras_iguais(p1, p2):
    """
    Verifica se duas pedras são iguais.

    Parâmetros:
        p1, p2: Pedras a serem comparadas.

    Retorna:
        bool: True se as pedras são iguais, False caso contrário.
    """

    if p1==p2:
        return True
    return False

def pedra_para_str(p):
    """
    Converte uma pedra para sua representação em string.

    Parâmetros:
        p: Pedra a ser convertida.

    Retorna:
        str: Representação em string da pedra.
    """

    if p== cria_pedra_branca():
        return cria_pedra_branca()
    if p== cria_pedra_preta():
        return cria_pedra_preta()
    if p== cria_pedra_neutra():
        return cria_pedra_neutra()
    
    #2.1.2 alto nível

def eh_pedra_jogador(p):
    """
    Verifica se uma pedra é uma pedra do jogador (preta ou branca).

    Parâmetros:
        p: Pedra a ser verificada.

    Retorna:
        bool: True se a pedra é do jogador, False caso contrário.
    """
    if eh_pedra_preta(p) or eh_pedra_branca(p):
        return True
    return False

def pedra_para_int(p):

    """
    Converte uma pedra para um valor inteiro correspondente.

    Parâmetros:
        p: Pedra a ser convertida.

    Retorna:
        int: 1 se a pedra é preta, -1 se é branca e 0 se é neutra.
    """

    if eh_pedra_preta(p):
        return 1
    elif eh_pedra_branca(p):
        return -1
    elif p == cria_pedra_neutra():
        return 0
    

#2.1.3 TAD tabuleiro
def cria_tabuleiro_vazio(n):
    """
    Cria um tabuleiro vazio com dimensões 2*n x 2*n.

    Parâmetros:
        n (int): O número de órbitas do tabuleiro. Deve estar entre 2 e 5.

    Retorna:
        dict: Dicionário representando o tabuleiro vazio, com posições como chaves e pedras neutras como valores.

    Levanta:
        ValueError: Se n não for válido.
    """

    if not isinstance(n, int) or 2>n or n>5 :
        raise ValueError('cria_tabuleiro_vazio: argumento invalido')
    
    tabuleiro= {}

    for lin in range(1, 2 * n + 1):
        for col in range(ord('a'), ord('a') + 2 * n):
            pos = (cria_posicao(chr(col), lin))
            tabuleiro[pos] = cria_pedra_neutra()
    
    return tabuleiro
    
def cria_tabuleiro(n ,tp, tb):
    """
    Cria um tabuleiro com pedras pretas e brancas em posições especificadas.

    Parâmetros:
        n (int): Número de órbitas (2 <= n <= 5).
        tp (tuple): Posições das pedras pretas.
        tb (tuple): Posições das pedras brancas.

    Retorna:
        dict: Tabuleiro com pedras pretas e brancas nas posições especificadas.

    Levanta:
        ValueError: Se n ou qualquer posição em tp ou tb não for válida.
    """

    if not isinstance(n, int) or n < 2 or n > 5 or not isinstance(tp,tuple) or not isinstance(tb,tuple):
        raise ValueError('cria_tabuleiro: argumentos invalidos')

    tabuleiro = cria_tabuleiro_vazio(n)

    for pos in tp:
        if not eh_posicao_valida(pos, n) or pos not in tabuleiro:
            raise ValueError('cria_tabuleiro: argumentos invalidos')
        tabuleiro[pos] = cria_pedra_preta()

    for pos in tb:
        if not eh_posicao_valida(pos, n) or pos not in tabuleiro:
            raise ValueError('cria_tabuleiro: argumentos invalidos')
        tabuleiro[pos] = cria_pedra_branca()

    return tabuleiro

def cria_copia_tabuleiro(t):
    """
    Cria uma cópia profunda do tabuleiro fornecido.

    Parâmetros:
        t (dict): Tabuleiro a ser copiado.

    Retorna:
        dict: Cópia do tabuleiro.
    """

    copia_t = {}
    for pos, j in t.items():
        copia_t[pos] = j # Copia cada elemento do tabuleiro e o respetivo valor j
    return copia_t

def obtem_numero_orbitas(t):
    """
    Calcula o número de órbitas em um tabuleiro.

    Parâmetros:
        t (dict): Tabuleiro.

    Retorna:
        int: Número de órbitas.
    """

    size = int(len(t) ** 0.5)  
    return size // 2

def obtem_pedra(t, p):
    """
    Obtém a pedra em uma posição específica do tabuleiro.

    Parâmetros:
        t (dict): Tabuleiro.
        p (tuple): Posição no tabuleiro.

    Retorna:
        str: Pedra na posição especificada.
    """
    if t[p] == cria_pedra_neutra():
        return cria_pedra_neutra()
    elif eh_pedra_preta(t[p]):
        return cria_pedra_preta()
    elif eh_pedra_branca(t[p]):
        return cria_pedra_branca()
    
def obtem_linha_horizontal(t, p):

    """
    Retorna as posições e pedras em uma linha horizontal do tabuleiro.

    Parâmetros:
        t (dict): Tabuleiro.
        p (tuple): Posição de referência.

    Retorna:
        tuple: Posições e pedras na mesma linha horizontal.
    """

    col_possiveis = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j']
    lin_possivel = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

    posicoes = list(t.keys())
    pos_linha = []  
    for c, l in posicoes:
        if c in col_possiveis and l in lin_possivel:
            pos = cria_posicao(c,l)
            if obtem_pos_lin(pos) == obtem_pos_lin(p): #As posicoes que estão na mesma linha
                pos_linha.append((pos, obtem_pedra(t,pos)))  
    return tuple(pos_linha)  

def obtem_linha_vertical(t, p):
    """
    Retorna as posições e pedras em uma linha vertical do tabuleiro.

    Parâmetros:
        t (dict): Tabuleiro.
        p (tuple): Posição de referência.

    Retorna:
        tuple: Posições e pedras na mesma coluna vertical.
    """

    col_possiveis = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j']
    lin_possivel = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

    posicoes = list(t.keys())
    pos_coluna = [] 
    for c, l in posicoes:
        if c in col_possiveis and l in lin_possivel:
            pos = cria_posicao(c,l)
            if obtem_pos_col(pos) == obtem_pos_col(p): #As posicoes que estão na mesma coluna
                pos_coluna.append((pos, obtem_pedra(t,pos))) 
    return tuple(pos_coluna)  

def obtem_linhas_diagonais(t, p):

    """
    Obtém as posições e pedras nas diagonais ascendentes e descendentes de uma posição.

    Parâmetros:
        t (dict): Tabuleiro.
        p (tuple): Posição de referência.

    Retorna:
        tuple: Duas diagonais como tuplas de posições e pedras.
    """

    n = obtem_numero_orbitas(t)
    
    diagonal_desc = []
    diagonal_asc = []
    
    # Coordenadas iniciais
    col = obtem_pos_col(p)
    lin = obtem_pos_lin(p)
    
    # Diagonal descendente 
    c, l = col, lin
    while eh_posicao_valida((c, l), n):  # Mover cima
        c = chr(ord(c) - 1)
        l -= 1
    c, l = cria_posicao(chr(ord(c) + 1), l + 1)  # Coordenadas de um extremo

    while eh_posicao_valida((c, l), n):  # Mover para baixo
        diagonal_desc.append(((c, l), obtem_pedra(t, (c, l))))
        c = chr(ord(c) + 1)
        l += 1

    # Diagonal ascendente 
    c, l = col, lin
    while eh_posicao_valida((c, l), n):  # Mover para baixo
        c = chr(ord(c) - 1)
        l += 1
    c, l = cria_posicao(chr(ord(c) + 1), l - 1) # Coordenadas de um extremo

    while eh_posicao_valida((c, l), n):  # Mover para cima
        diagonal_asc.append(((c, l), obtem_pedra(t, (c, l))))
        c = chr(ord(c) + 1)
        l -= 1

    return tuple(diagonal_desc), tuple(diagonal_asc)

def posicoes_de_pedra(t, j):
    """
    Obtém todas as posições de uma pedra específica no tabuleiro.

    Parâmetros:
        t (dict): Tabuleiro.
        j (str): Pedra a ser procurada.

    Retorna:
        tuple: Posições da pedra no tabuleiro.
    """

    return tuple(pos for pos, g in t.items() if g == j)

def obtem_posicoes_pedra(t, j):

    """
    Obtém e ordena as posições de uma pedra específica no tabuleiro.

    Parâmetros:
        t (dict): Tabuleiro.
        j (str): Pedra a ser procurada.

    Retorna:
        tuple: Posições ordenadas da pedra.
    """
    n = obtem_numero_orbitas(t)
    tup_posicoes_pedra =posicoes_de_pedra(t, j)

    return ordena_posicoes(tup_posicoes_pedra, n)

def coloca_pedra(t, p, j):
    t[p] = cria_pedra_neutra()
    t[p] = j 

    return t

def remove_pedra(t, p):
    """
    Remove uma pedra de uma posição no tabuleiro.

    Parâmetros:
        t (dict): Tabuleiro.
        p (tuple): Posição da pedra a ser removida.

    Retorna:
        dict: Tabuleiro atualizado.
    """

    t[p] = cria_pedra_neutra()
    return t

def eh_tabuleiro(arg):
    """
    Verifica se um argumento é um tabuleiro válido.

    Parâmetros:
        arg (dict): Argumento a ser verificado.

    Retorna:
        bool: True se o argumento é um tabuleiro válido, False caso contrário.
    """

    if not isinstance(arg, dict):
        return False
    
    n = obtem_numero_orbitas(arg)
    
    # Gerar as posições ideais para um tabuleiro 2*n x 2*n
    posicoes_ideais = set(cria_tabuleiro_vazio(n).keys())
    
    # Verificar se as posições  no tabuleiro correspondem ao esperado
    if set(arg.keys()) != posicoes_ideais:
        return False
    
    # Verificar se todos os valores do tabuleiro são peças válidas
    jog_validos = {cria_pedra_branca(), cria_pedra_neutra(), cria_pedra_preta()}
    for j in arg.values():
        if j not in jog_validos:
            return False

    return True

def tabuleiros_iguais(t1, t2):
    """
    Verifica se dois tabuleiros são idênticos.

    Parâmetros:
        t1, t2 (dict): Tabuleiros a serem comparados.

    Retorna:
        bool: True se os tabuleiros são iguais, False caso contrário.
    """
    if t1==t2:
        return True
    return False     

def tabuleiro_para_str(t):
    """
    Converte o tabuleiro em uma string formatada para exibição.

    Parâmetros:
    t (dict): O tabuleiro de jogo representado por um dicionário.

    Retorna:
    str: Uma representação visual do tabuleiro em formato de string.

    """

    n = obtem_numero_orbitas(t) 
    col_possiveis = [chr(col) for col in range(ord('a'), ord('a') + 2 * n)]# rever no final pode ser uma funcao a parte


    header = "    " + "   ".join(col_possiveis[:2 * n])

 
    rows = []
    for lin in range(1, 2 * n + 1):
        row_str = f"{str(lin).zfill(2)} "  #isto aqui tbm já podia fazer uma funcao para isso que uso no tabuleiro vazio
        cell_strs = []
        for col in col_possiveis[:2 * n]:
            pos = (col, lin)
           
            piece = obtem_pedra(t, pos)
            if eh_pedra_neutra(piece):
                cell_str = "[ ]"
            elif eh_pedra_branca(piece):
                cell_str = "[O]"
            elif eh_pedra_preta(piece):
                cell_str = "[X]"
            else:
                cell_str = "[ ]"
            cell_strs.append(cell_str)

      
        row_str += "-".join(cell_strs)
        rows.append(row_str)

      
        if lin < 2 * n:
            rows.append("    |" + "   |"* (2 * n-1))


    final_board = header + "\n" + "\n".join(rows)

    return final_board

#2.1.3 alto nivel
def move_pedra(t, p1, p2):

    """
    Move uma peça do tabuleiro de uma posição para outra.

    Parâmetros:
    t (dict): O tabuleiro de jogo representado por um dicionário.
    p1 (tuple): A posição inicial da peça a ser movida.
    p2 (tuple): A posição final para onde a peça será movida.

    Retorna:
    dict: O tabuleiro atualizado após a peça ser movida.

    """

    pedra = obtem_pedra(t, p1)
    remove_pedra(t, p1)
    coloca_pedra(t, p2, pedra)
    
    return t

def obtem_orbitas_horarias(t):
    """
    Organiza as órbitas no tabuleiro em sentido horário.

    Parâmetros:
    t (dict): O tabuleiro de jogo representado por um dicionário.

    Retorna:
    dict: Um dicionário onde cada chave representa a distância ao centro e os valores são listas de posições na órbita correspondente ordenadas no sentido horário.

    """
 
    n = obtem_numero_orbitas(t) 
    orbitas = {}

    # Ordena num dicionario de acordo coma distancia ao centro 
    for p in t.keys():
        distancia = distancia_ao_centro(p, n)
        if distancia not in orbitas:
            orbitas[distancia] = set()  # evita duplicados 
        orbitas[distancia].add(p) 

    # Ordena as posicoes das orbitas em sentido horario
    orbistas_ord = {}
    for dist in sorted(orbitas.keys()):  # vai a cada orbita
        posicoes = list(orbitas[dist]) # cria uma lista
        posicoes_ord = []

        # Determina os limites para cada orbita
        lin_max = max(p[1] for p in posicoes)
        col_max = max(ord(p[0]) - ord('a') + 1 for p in posicoes)
        lin_min = min(p[1] for p in posicoes)
        col_min = min(ord(p[0]) - ord('a') + 1 for p in posicoes)

        # Topo 
        for col in range(col_min, col_max + 1):
            if (chr(ord('a') + col - 1), lin_min) in posicoes:
                posicoes_ord.append((chr(ord('a') + col - 1), lin_min))
                posicoes.remove((chr(ord('a') + col - 1), lin_min))

        # Direita
        for row in range(lin_min + 1, lin_max + 1):
            if (chr(ord('a') + col_max - 1), row) in posicoes:
                posicoes_ord.append((chr(ord('a') + col_max - 1), row))
                posicoes.remove((chr(ord('a') + col_max - 1), row))

        # Baixo
        for col in range(col_max, col_min - 1, -1):
            if (chr(ord('a') + col - 1), lin_max) in posicoes:
                posicoes_ord.append((chr(ord('a') + col - 1), lin_max))
                posicoes.remove((chr(ord('a') + col - 1), lin_max))

        # Esquerda
        for row in range(lin_max - 1, lin_min - 1, -1):
            if (chr(ord('a') + col_min - 1), row) in posicoes:
                posicoes_ord.append((chr(ord('a') + col_min - 1), row))
                posicoes.remove((chr(ord('a') + col_min - 1), row))

        # Para não haver duplicados
        posicoes_ord = list(dict.fromkeys(posicoes_ord))
        orbistas_ord[dist] = posicoes_ord

    return orbistas_ord

def obtem_posicao_seguinte(t ,p, s):

    """
    Obtém a próxima posição em uma órbita em sentido horário ou anti-horário.

    Parâmetros:
    t (dict): O tabuleiro de jogo representado por um dicionário.
    p (tuple): A posição atual na órbita.
    s (bool): Um booleano indicando o sentido da rotação (True para horário, False para anti-horário).

    Retorna:
    tuple: A próxima posição na órbita ou None se `p` não estiver em uma órbita.

    """

    orbitas = obtem_orbitas_horarias(t)


    for dist, posicoes in orbitas.items():
        if p in posicoes:
            # Encontra o índice de `p` na órbita
            index = posicoes.index(p)
            
            if s:  # Horário
                return posicoes[(index + 1) % len(posicoes)]
            #Se p for a última posição da órbita, index + 1 será igual ao tamanho de posicoes. Nesse caso, index + 1 % len(posicoes) retorna 0, o que nos leva de volta ao início da lista.
            else:  # Anti-horário
                return posicoes[(index - 1) % len(posicoes)]
    
    # Retorna None se `p` não estiver em nenhuma órbita
    return None

def roda_tabuleiro(t):
    """
    Roda o tabuleiro, movendo as pedras nas órbitas em sentido horário.

    Parâmetros:
    t (dict): O tabuleiro de jogo representado por um dicionário.

    Retorna:
    dict: O tabuleiro atualizado após a rotação.

    """
  
    orbitas = obtem_orbitas_horarias(t)
    
    # Percorre todas as órbitas
    for r, posicoes in orbitas.items():
        if len(posicoes) > 1:  # Verifica se a órbita tem mais de uma posição
            # Guarda a pedra inicial da primeira posição
            pedra_inicial = t[posicoes[0]]

            # Faz a rotação das pedras na órbita
            for i in range(len(posicoes) - 1):
                t[posicoes[i]] = t[posicoes[i + 1]]
            
            # Coloca a pedra inicial na última posição da órbita
            t[posicoes[-1]] = pedra_inicial

    return t

def verifica_linha_pedras(tab, pos, jog, k):
    """
    Verifica se uma posição faz parte de uma linha contínua de peças do jogador especificado, de tamanho igual ou superior a `k`.

    Parâmetros:
    tab (dict): O tabuleiro de jogo representado por um dicionário.
    pos (tuple): A posição inicial para verificar a linha.
    jog (str): O símbolo da peça do jogador (por exemplo, 'X' ou 'O').
    k (int): O comprimento mínimo da sequência de peças para verificar.

    Retorna:
    bool: True se a posição faz parte de uma sequência válida, False caso contrário.

    Erros:
    ValueError: Se `k` não é um número inteiro positivo, ou se `tab`, `pos` ou `jog` são inválidos.
    """
    if not isinstance(k, int) or k <= 0 or not eh_tabuleiro(tab) or not eh_posicao(pos) or not eh_posicao_valida(pos, obtem_numero_orbitas(tab)):
        raise ValueError('verifica_linha_pedras: argumentos invalidos')

    if jog != obtem_pedra(tab, pos):
        return False

    # Obtem posicoes  horizontais, verticaise diagonais
    linha_posicoes = obtem_linha_horizontal(tab, pos)
    coluna_posicoes = obtem_linha_vertical(tab, pos)
    diagonal_desc, diagonal_asc = obtem_linhas_diagonais(tab, pos)

    # Junta todas as posicoes
    todos_tuplos = [linha_posicoes, coluna_posicoes, diagonal_desc, diagonal_asc]

    for l in todos_tuplos:
        acumulador = 0
        for v in range(len(l)):
            if obtem_pedra(tab, l[v][0]) == jog:
                acumulador += 1
                if acumulador >= k:
                    if pos in [pos[0] for pos in l[:v + 1]]:  # Verifica se pos está na sequencia atual 
                        return True
            else:
                acumulador = 0 

    return False

def eh_vencedor(t, j):
    """
    Verifica se o jogador especificado é o vencedor.

    Parâmetros:
    t (dict): O tabuleiro de jogo representado por um dicionário.
    j (str): O símbolo da peça do jogador.

    Retorna:
    bool: True se o jogador ganhou, False caso contrário.

    """

    n= obtem_numero_orbitas(t)
    # Itera pelo tabuleiro
    for lin in range(1, 2 * n + 1):
        for col in range(2 * n):
            pos = (chr(col + ord('a')), lin) 
            if obtem_pedra(t, pos) == j:  # Verifica se a pedra é igual ao jogador
                # verifica se pertence a uma linha de 2*n para ganhar
                if verifica_linha_pedras(t, pos, j, 2*n): 
                    return True

    return False

def eh_fim_jogo(t):

    """
    Determina se o jogo chegou ao fim.

    Parâmetros:
    t (dict): O tabuleiro de jogo representado por um dicionário.

    Retorna:
    bool: True se o jogo terminou (sem posições livres ou um jogador venceu), False caso contrário.

    """

    n = obtem_numero_orbitas(t)

    # Verifica se há posicoes livres
    posicoes_livres = any(obtem_pedra(t, pos) == ' ' for pos in t)
    
    # Verifica se um jogador gnahou
    preta_vencedora = eh_vencedor(t, cria_pedra_preta())
    branca_vencedora = eh_vencedor(t, cria_pedra_branca())

    return not posicoes_livres or preta_vencedora or branca_vencedora


def escolhe_movimento_manual(t):
    """
    Permite ao jogador escolher manualmente uma posição livre no tabuleiro.

    Parâmetros:
    t (dict): Dicionário que representa o tabuleiro do jogo, com as posições e os valores associados.

    Retorna:
    posicao: A posição escolhida pelo jogador no formato adequado para o tabuleiro.

    Erros:
    ValueError: Se o jogador inserir uma posição fora das colunas ou linhas permitidas, ou uma posição que não está livre.
    """
    n = obtem_numero_orbitas(t)
    col_possiveis= ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j']
    lin_possiveis= ['1','2','3','4','5','6','7','8','9','10']

    while True:
        pos = input("Escolha uma posicao livre:")
        
        # Verifica se o input é valido
        if (len(pos) == 2 or len(pos)==3) and pos[1:] in lin_possiveis and pos[0] in col_possiveis:
            pos_col = pos[0]
            pos_lin = int(pos[1:])
            pos=cria_posicao(pos_col,pos_lin)
            #converte para uma posicao vê se é valida e retorna (redundate prob)
            if eh_posicao_valida(pos, n) and eh_pedra_neutra(obtem_pedra(t,pos)):
                return pos
            
def escolhe_movimento_auto(t, j, lvl):
    """
    Escolhe automaticamente uma posição para o jogador com base no nível de dificuldade.

    Parâmetros:
    t (dict): Dicionário que representa o tabuleiro do jogo, com as posições e os valores associados.
    j (str): Representa o jogador atual, com a pedra que está utilizando.
    lvl (str): Nível de dificuldade do jogo ("facil" ou "normal").

    Retorna:
    posicao: A posição escolhida automaticamente no tabuleiro com base na estratégia definida pelo nível de dificuldade.

    Erros:
    ValueError: Se o nível (`lvl`) não for "facil" ou "normal" ou se o tabuleiro estiver preenchido.
    """

    
    n= obtem_numero_orbitas(t)

    if lvl== 'facil':
        t_copia= cria_copia_tabuleiro(t)
        t_rodado= roda_tabuleiro(t_copia)
        neutras= obtem_posicoes_pedra(t, cria_pedra_neutra())
        
        for pos_livres in neutras:
            for pos_jog in obtem_posicoes_pedra(t_rodado, j):
                
                if obtem_posicao_seguinte(t,pos_livres,False) in obtem_posicoes_adjacentes(pos_jog,n , True):
                    return pos_livres
                
        return obtem_posicoes_pedra(t, cria_pedra_neutra())[0]
    
    if lvl == "normal":
        t_copia= cria_copia_tabuleiro(t)
        t_rodado_1= roda_tabuleiro(t_copia)
        neutras= obtem_posicoes_pedra(t, cria_pedra_neutra())
        t_copia_2= cria_copia_tabuleiro(t_rodado_1)
        t_rodado_2= roda_tabuleiro(t_copia_2)
        
        if eh_pedra_branca(j):
            adversario = cria_pedra_preta()
        else:
            adversario = cria_pedra_branca()

        for L in range(2*n, 0, -1): 

            for pos in neutras:
                t_rodado1_copia = cria_copia_tabuleiro(t_rodado_1)
                pos_seguinte = obtem_posicao_seguinte(t,pos,False)
                tab_possivel = coloca_pedra(t_rodado1_copia, pos_seguinte, j)
                if verifica_linha_pedras(tab_possivel, pos_seguinte, j, L):
                    return pos
        
            for pos in neutras:
                t_rodado2_copia = cria_copia_tabuleiro(t_rodado_2)
                pos_seguinte=obtem_posicao_seguinte(t,pos,False)
                pos_seguinte=obtem_posicao_seguinte(t,pos_seguinte,False)
                tab_possivel = coloca_pedra(t_rodado2_copia, pos_seguinte, adversario)
                if verifica_linha_pedras(tab_possivel, pos_seguinte, adversario, L):
                    return pos
        
        return obtem_posicoes_pedra(t, cria_pedra_neutra())[0]

def orbito(n, modo, jog):
    """
    Função principal que executa o jogo Orbiton.

    Parâmetros:
    n (int): Número de órbitas no tabuleiro (2 <= n <= 5).
    modo (str): Modo de jogo ("facil", "normal", ou "2jogadores").
    jog (str): Símbolo que representa o jogador inicial ('X' para preto ou 'O' para branco).

    Retorna:
    int: 1 se o jogador preto venceu, -1 se o jogador branco venceu, ou 0 em caso de empate.

    Erros:
    ValueError: Se `n` estiver fora do intervalo permitido ou se `modo` não for um dos valores esperados.
    """
    
    modos_possiveis=['facil', 'normal', '2jogadores']

    if not type(n)==int or not (2<=n<=5) or modo not in modos_possiveis or not jog in ["X","O"]:
        raise ValueError('orbito: argumentos invalidos')

    if jog=='X':
        jog=cria_pedra_preta()
        adversario=cria_pedra_branca()
    else:
        jog=cria_pedra_branca()
        adversario=cria_pedra_preta()

    print("Bem-vindo ao ORBITO-"+str(n)+".")

    if modo == 'facil' or modo == 'normal': 

        print("Jogo contra o computador (" + modo + ").")

        if eh_pedra_preta(jog):
            print("O jogador joga com 'X'.")
        else:
            print("O jogador joga com 'O'.")

        tab= cria_tabuleiro_vazio(n)

        print(tabuleiro_para_str(tab)) 

        jogadas = 0

        while not eh_fim_jogo(tab):
            
            if jogadas % 2 == 0: 
                if eh_pedra_preta(jog):
                    print("Turno do jogador.")
                    pos_man = escolhe_movimento_manual(tab)
                    tab = coloca_pedra(tab, pos_man, jog)
                else: 
                    print(f'Turno do computador ({modo}):')
                    pos_auto = escolhe_movimento_auto(tab, adversario, modo)
                    tab = coloca_pedra(tab, pos_auto, adversario)
            else:
                
                if eh_pedra_branca(jog):  
                    print("Turno do jogador.")
                    pos_man = escolhe_movimento_manual(tab)
                    tab = coloca_pedra(tab, pos_man, jog)
                else:  
                    print(f'Turno do computador ({modo}):')
                    pos_auto = escolhe_movimento_auto(tab, adversario, modo)
                    tab = coloca_pedra(tab, pos_auto, adversario)

            tab = roda_tabuleiro(tab)
            print(tabuleiro_para_str(tab))

            jogadas += 1 

        pos_ganhadoras=[]
        for pos in obtem_posicoes_pedra(tab, jog):
            if  verifica_linha_pedras(tab, pos,jog, 2*n):
                pos_ganhadoras.append(pos)
                break
            
        for pos in obtem_posicoes_pedra(tab, adversario):
            if  verifica_linha_pedras(tab, pos, adversario, 2*n):
                pos_ganhadoras.append(pos)
                break

        if len(pos_ganhadoras)==1:
            pos=pos_ganhadoras[0]
            if obtem_pedra(tab,pos)==jog:
                print("VITORIA")
                return pedra_para_int(jog)
            else:
                print("DERROTA")
                return pedra_para_int(adversario)
            
        print('EMPATE')
        return 0
            

    else:
        print('Jogo para dois jogadores.')

        tab= cria_tabuleiro_vazio(n)

        print(tabuleiro_para_str(tab)) 

        jogada_atual=cria_pedra_preta()

        while not eh_fim_jogo(tab):
            if eh_pedra_preta(jogada_atual):
                print("Turno do jogador '" + pedra_para_str(jogada_atual) + "'.")
                pos_man = escolhe_movimento_manual(tab)
                tab = coloca_pedra(tab, pos_man, jogada_atual)
                jogada_atual=cria_pedra_branca()
            else:
                print("Turno do jogador '"+pedra_para_str(jogada_atual)+"'.")
                pos_man = escolhe_movimento_manual(tab)
                tab = coloca_pedra(tab, pos_man, jogada_atual)
                jogada_atual=cria_pedra_preta()

            tab = roda_tabuleiro(tab)
            print(tabuleiro_para_str(tab))


        pos_ganhadoras=[]
        for pos in obtem_posicoes_pedra(tab, cria_pedra_preta()):
            if  verifica_linha_pedras(tab, pos, cria_pedra_preta(), 2*n):
                pos_ganhadoras.append(pos)
                break
            
        for pos in obtem_posicoes_pedra(tab, cria_pedra_branca()):
            if  verifica_linha_pedras(tab, pos, cria_pedra_branca(), 2*n):
                pos_ganhadoras.append(pos)
                break
        
        if len(pos_ganhadoras)==1:
            pos=pos_ganhadoras[0]
            if obtem_pedra(tab,pos)==cria_pedra_preta():
                print("VITORIA DO JOGADOR '"+pedra_para_str(cria_pedra_preta())+"'")
                return pedra_para_int(cria_pedra_preta())
            else:
                print("VITORIA DO JOGADOR '"+pedra_para_str(cria_pedra_branca())+"'")
                return pedra_para_int(cria_pedra_branca())
    
    print('EMPATE')
    return 0

