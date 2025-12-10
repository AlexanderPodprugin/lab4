from itertools import combinations

# Предметы
items = {
    "r": {"size": 3, "value": 25},
    "p": {"size": 2, "value": 15},
    "a": {"size": 2, "value": 15},
    "m": {"size": 2, "value": 20},
    "i": {"size": 1, "value": 5},
    "k": {"size": 1, "value": 15},
    "x": {"size": 3, "value": 20},
    "t": {"size": 1, "value": 25},
    "f": {"size": 1, "value": 15},
    "d": {"size": 1, "value": 10},
    "s": {"size": 2, "value": 20},
    "c": {"size": 2, "value": 20},
}

start_score = 15

ROWS, COLS = 2, 4
capacity_8 = ROWS * COLS
capacity_7 = 7

all_items = list(items.keys())


# Подсчёт финальных очков 
def score_for(selected):
    score = start_score
    for name, data in items.items():
        if name in selected:
            score += data["value"]
        else:
            score -= data["value"]
    return score


# Подсчёт занятого места 
def size_of(selected):
    return sum(items[x]["size"] for x in selected)


# Вывод 2×4 инвентаря 
def print_inventory(selected):
    grid = [["-" for _ in range(COLS)] for _ in range(ROWS)]
    items_list = list(selected)
    idx = 0
    for r in range(ROWS):
        for c in range(COLS):
            if idx < len(items_list):
                grid[r][c] = items_list[idx]
                idx += 1
    for row in grid:
        print(",".join(f"[{x}]" for x in row))


# Основная задача: 2×4 
best_score = -10**9
best_set = None

for r in range(1, len(all_items) + 1):
    for comb in combinations(all_items, r):
        if size_of(comb) <= capacity_8:
            s = score_for(comb)
            if s > best_score:
                best_score = s
                best_set = comb

print("\nЛучшее решение для инвентаря 2x4:")
print_inventory(best_set)
print("Выбранные предметы:", best_set)
print("Итоговые очки:", best_score)


# Допзадание: все комбинации для 7 ячеек
valid_sets = []

for r in range(1, len(all_items) + 1):
    for comb in combinations(all_items, r):
        if size_of(comb) <= capacity_7:
            s = score_for(comb)
            if s > 0:
                valid_sets.append((comb, s))

print("\nДопзадание — комбинации для 7 ячеек с положительным итоговым счётом:")
print("Всего подходящих комбинаций:", len(valid_sets))

for combo, sc in valid_sets:
    print(sorted(combo), sc)
