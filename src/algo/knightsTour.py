# using warnsdoff's algo

BOARD_SIZE = 8
DIRECTION_AMOUNT = 8
import heapq

def KnightMoves_nextnext_count(curr_x, curr_y, board, directions):
    count = 0
    n = len(board)

    for i in range(DIRECTION_AMOUNT):
        next_x = curr_x + directions[i][0]
        next_y = curr_y + directions[i][1]

        if (0 <= next_x < n and 0 <= next_y < n and board[next_x][next_y] == -1):
            count += 1

    return count


def KnightMoves_next(curr_x, curr_y, board, directions):
    moveList = []
    n = len(board)

    for i in range(DIRECTION_AMOUNT):
        next_x = curr_x + directions[i][0]
        next_y = curr_y + directions[i][1]

        # loop through possible moves
        if (0 <= next_x < n and 0 <= next_y < n and board[next_x][next_y] == -1):

            # check amount of possible moves from each of the possible moves
            options = KnightMoves_nextnext_count(next_x, next_y, board, directions)

            heapq.heappush(moveList, [options, i])

    return moveList



def KTSolver(curr_x, curr_y, step, size, board, directions):
    if step == size * size:
        return True

    moves = KnightMoves_next(curr_x, curr_y, board, directions)

    for move in moves:
        direction_index = move[1]
        next_x = curr_x + directions[direction_index][0]
        next_y = curr_y + directions[direction_index][1]

        board[next_x][next_y] =  step

        if KTSolver(next_x, next_y, step + 1, size, board, directions):
            return True

        # if branch fail
        board[next_x][next_y] = -1

    return False




def initKT (start_x, start_y):

    # knight movement
    directions = [
        [2,1], [1,2], [-1, 2], [-2, 1], [-2, -1], [-1, -2], [1, -2], [2, -1]
    ]

    board = [[-1] * BOARD_SIZE for _ in range(BOARD_SIZE)]

    if KTSolver(start_x, start_y, 1, BOARD_SIZE, board, directions):
        return board

    return []