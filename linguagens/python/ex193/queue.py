from collections import deque

fila = deque(["João", "Maria", "Pedro"])

while fila:
    pessoa = fila.popleft()
    print(f"Atendendo: {pessoa}")