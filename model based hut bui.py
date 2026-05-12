import random

matrix = [[random.randint(0, 1) for _ in range(4)] for _ in range(4)]

print("Ma trận gốc:")
for row in matrix:
    print(row)

y, x = 0, 0
moves = []

visited_states = set()

directions = [
    (0, 1, "RIGHT"),
    (0, -1, "LEFT"),
    (1, 0, "DOWN"),
    (-1, 0, "UP")
]


def suck(y, x):
    if matrix[y][x] == 1:
        matrix[y][x] = 0
        moves.append("SUCK")


def move(y, x):
    global visited_states

    possible_moves = []

    for dy, dx, action in directions:
        new_y = y + dy
        new_x = x + dx

        if 0 <= new_y < 4 and 0 <= new_x < 4:
            state = (new_y, new_x, action)

            if matrix[new_y][new_x] == 1 and state not in visited_states:
                visited_states.add(state)
                moves.append(action)
                return new_y, new_x

    for dy, dx, action in directions:
        new_y = y + dy
        new_x = x + dx

        if 0 <= new_y < 4 and 0 <= new_x < 4:
            state = (new_y, new_x, action)

            if state not in visited_states:
                possible_moves.append((new_y, new_x, action, state))

    if possible_moves:
        new_y, new_x, action, state = possible_moves[0]
        visited_states.add(state)
        moves.append(action)
        return new_y, new_x

    valid_moves = []

    for dy, dx, action in directions:
        new_y = y + dy
        new_x = x + dx

        if 0 <= new_y < 4 and 0 <= new_x < 4:
            valid_moves.append((new_y, new_x, action))

    new_y, new_x, action = random.choice(valid_moves)
    moves.append(action)
    return new_y, new_x


def all_clean():
    for row in matrix:
        if 1 in row:
            return False
    return True


while not all_clean():
    suck(y, x)
    if not all_clean():
        y, x = move(y, x)

print("\nMa trận sau khi hút:")
for row in matrix:
    print(row)

print("\nVisited states:")
print(visited_states)

print("\nCác bước:")
print(moves)