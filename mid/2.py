MIN_X = 0
MAX_X = 10
profits = [10, 18, 25, 30, 27, 32, 35, 42, 48, 44, 39]

def profit(x):
    return profits[x]

def get_neighbors(x, moves):
    candidates = [x+move for move in moves
                  if MIN_X <= x+move <= MAX_X]
    return candidates

def hill_climbing(start, moves):
    current = start
    trace = [current]
    while True:
        neighbors = get_neighbors(current, moves)
        current_profit = profit(current)
        if not neighbors:
            break
        best_neighbor = max(neighbors, key=profit)
        best_profit = profit(best_neighbor)
        trace.append(best_neighbor)
        if best_profit <= current_profit:
            break
        current = best_neighbor

    return current, trace

best, trace = hill_climbing(1, [-1, 1])
print("1 and [-1, 1]")
print(trace)
print(best)
print(profit(best))
print(f"\n1 and [-2, -1, 1, 2]")
best, trace = hill_climbing(1, [-2, -1, 1, 2])
print(trace)
print(best)
print(profit(best))