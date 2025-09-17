tabuleiro = [[' ' for _ in range(3)] for _ in range(3)]

jogador = 'X'


def exibeTabuleiro():
    for linha in range(3):
        print(' | '.join(tabuleiro[linha]))
        if linha < 2:
            print('-' * 10)


def jogada(linha, coluna):

    if (
        not 0 <= linha <= 2 or
        not 0 <= coluna <= 2 or
        tabuleiro[linha][coluna] != ' '
    ):
        print('Jogada invalida!')
        return jogador

    tabuleiro[linha][coluna] = jogador
    return 'O' if jogador == 'X' else 'X'


def temVencedor():
    """VERIFICA AS LINHAS"""
    for linha in range(3):
        if (
            tabuleiro[linha][0] != ' ' and
            (tabuleiro[linha][0] == tabuleiro[linha][1] and
             tabuleiro[linha][0] == tabuleiro[linha][2])
        ):
            print(f'O jogador {tabuleiro[linha][0]} GANHOU!!!')
            return True
    """VERIFICA AS COLUNAS"""
    for coluna in range(3):
        if (
            tabuleiro[0][coluna] != ' ' and
            (tabuleiro[0][coluna] == tabuleiro[1][coluna] and
             tabuleiro[0][coluna] == tabuleiro[2][coluna])
        ):
            print(f'O jogador {tabuleiro[0][coluna]} GANHOU!!!')
            return True
    """VERIFICA AS DIAGONAIS"""
    if (
        tabuleiro[1][1] != ' ' and
        ((tabuleiro[1][1] == tabuleiro[0][0] and
         tabuleiro[1][1] == tabuleiro[2][2]) or
         (tabuleiro[1][1] == tabuleiro[0][2] and
         tabuleiro[1][1] == tabuleiro[2][0]))
    ):
        print(f'O jogador {tabuleiro[1][1]} GANHOU!!!')
        return True
    return False


def empate():
    """TEM EMPATE"""
    for linha in range(3):
        for coluna in range(3):
            if (tabuleiro[linha][coluna] == ' '):
                return False
    print('O jogo ficou empatado!!!')
    return True


while True:

    try:
        linha = int(input('Digite uma linha: '))
        coluna = int(input('Digite a coluna: '))

    except IndexError:
        print('Digite numeros entre 0 e 2.')
    except ValueError:
        print('Digite numeros inteiros!')
    except KeyboardInterrupt:
        print('Ecerrar jogo!')
        break

    jogador = jogada(linha, coluna)
    exibeTabuleiro()
    if temVencedor() or empate():
        break
