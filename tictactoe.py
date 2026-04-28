"""
Tic Tac Toe Player
"""

import math

# Constantes del juego
X = "X"
O = "O"
EMPTY = None


def initial_state():
    """
    Retorna el estado inicial del tablero (3x3 vacío).
    """
    return [[EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY]]


def player(board):
    """
    Determina qué jugador tiene el turno actual.
    Cuenta cuántas X y O hay en el tablero.
    """
    x_count = 0
    o_count = 0

    for row in board:
        for cell in row:
            if cell == X:
                x_count += 1
            elif cell == O:
                o_count += 1

    # Si hay igual número, juega X (empieza siempre)
    if x_count == o_count:
        return X
    else:
        return O


def actions(board):
    """
    Devuelve todas las posiciones vacías disponibles como un set de tuplas (i, j).
    """
    possible_actions = set()

    for i in range(3):
        for j in range(3):
            if board[i][j] == EMPTY:
                possible_actions.add((i, j))

    return possible_actions


def result(board, action):
    """
    Retorna un nuevo tablero aplicando la acción dada.
    NO modifica el tablero original.
    """
    import copy

    i, j = action

    # Verifica que la acción sea válida
    if board[i][j] is not EMPTY:
        raise Exception("Invalid action")

    # Copia profunda del tablero
    new_board = copy.deepcopy(board)

    # Coloca la jugada del jugador actual
    new_board[i][j] = player(board)

    return new_board


def winner(board):
    """
    Determina si hay un ganador en el tablero.
    Revisa filas, columnas y diagonales.
    """

    # Revisar filas
    for row in board:
        if row[0] == row[1] == row[2] and row[0] is not EMPTY:
            return row[0]

    # Revisar columnas
    for j in range(3):
        if board[0][j] == board[1][j] == board[2][j] and board[0][j] is not EMPTY:
            return board[0][j]

    # Diagonal principal
    if board[0][0] == board[1][1] == board[2][2] and board[0][0] is not EMPTY:
        return board[0][0]

    # Diagonal secundaria
    if board[0][2] == board[1][1] == board[2][0] and board[0][2] is not EMPTY:
        return board[0][2]

    return None


def terminal(board):
    """
    Retorna True si el juego terminó:
    - Hay ganador
    - O no quedan espacios vacíos
    """

    # Si alguien ganó, termina
    if winner(board) is not None:
        return True

    # Si aún hay espacios vacíos, no termina
    for row in board:
        if EMPTY in row:
            return False

    # Si no hay espacios y no hay ganador → empate
    return True


def utility(board):
    """
    Asigna valor al estado final:
    X gana = 1
    O gana = -1
    Empate = 0
    """
    win = winner(board)

    if win == X:
        return 1
    elif win == O:
        return -1
    else:
        return 0


def minimax(board):
    """
    Implementación del algoritmo Minimax.
    Retorna la mejor jugada posible para el jugador actual.
    """

    # Si el juego ya terminó, no hay movimientos
    if terminal(board):
        return None

    def max_value(board):
        """
        Función para el jugador X (maximizador).
        Busca el valor más alto posible.
        """
        if terminal(board):
            return utility(board)

        v = -math.inf
        for action in actions(board):
            # X asume que O responderá de la peor forma posible
            v = max(v, min_value(result(board, action)))
        return v

    def min_value(board):
        """
        Función para el jugador O (minimizador).
        Busca el valor más bajo posible.
        """
        if terminal(board):
            return utility(board)

        v = math.inf
        for action in actions(board):
            # O asume que X responderá de la mejor forma posible
            v = min(v, max_value(result(board, action)))
        return v

    current_player = player(board)

    # Si juega X → maximizar
    if current_player == X:
        best_value = -math.inf
        best_move = None

        for action in actions(board):
            value = min_value(result(board, action))

            # Elegir la acción con mayor valor
            if value > best_value:
                best_value = value
                best_move = action

        return best_move

    # Si juega O → minimizar
    else:
        best_value = math.inf
        best_move = None

        for action in actions(board):
            value = max_value(result(board, action))

            # Elegir la acción con menor valor
            if value < best_value:
                best_value = value
                best_move = action

        return best_move