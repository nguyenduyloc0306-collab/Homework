import random

matrix = [[random.randint(0, 1) for _ in range(4)] for _ in range(4)]

print("Ma trận gốc:")
for row in matrix:
    print(row)

y, x = 0, 0

moves = []

def suck(y, x):
    if matrix[y][x] == 1:
        matrix[y][x] = 0
        moves.append("SUCK")

def move(y, x):
    directions = [
        (0, 1, "RIGHT"),   
        (0, -1, "LEFT"),   
        (1, 0, "DOWN"),    
        (-1, 0, "UP")      
    ]

    for dy, dx, action in directions:
        new_y = y + dy
        new_x = x + dx

        if 0 <= new_y < 4 and 0 <= new_x < 4:
            if matrix[new_y][new_x] == 1:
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

print("\nCác bước di chuyển:")
print(moves)