import random
import time


# Функція для генерації випадкового масиву
def generate_array(size, min_val=1, max_val=1000):
    return [random.randint(min_val, max_val) for _ in range(size)]


# Функція для генерації випадкових запитів
def generate_queries(num_queries, array_size):
    queries = []
    for _ in range(num_queries):
        query_type = random.choice(["Range", "Update"])
        if query_type == "Range":
            L, R = sorted(random.sample(range(array_size), 2))
            queries.append(("Range", L, R))
        else:
            index = random.randint(0, array_size - 1)
            value = random.randint(1, 1000)
            queries.append(("Update", index, value))
    return queries


# Клас Fenwick Tree (дерево Фенвіка) для швидкого оновлення та підрахунку сум
class FenwickTree:
    def __init__(self, size):
        self.size = size
        self.tree = [0] * (size + 1)

    def update(self, index, delta):
        while index <= self.size:
            self.tree[index] += delta
            index += index & -index

    def query(self, index):
        sum_val = 0
        while index > 0:
            sum_val += self.tree[index]
            index -= index & -index
        return sum_val

    def range_sum(self, L, R):
        return self.query(R) - self.query(L - 1)


# Функції для обробки запитів
def range_sum_no_cache(array, L, R):
    return sum(array[L:R + 1])


def update_no_cache(array, index, value):
    array[index] = value


def range_sum_with_fenwick(fenwick_tree, L, R):
    return fenwick_tree.range_sum(L + 1, R + 1)


def update_with_fenwick(array, fenwick_tree, index, value):
    delta = value - array[index]
    array[index] = value
    fenwick_tree.update(index + 1, delta)


# Основна функція для тестування ефективності
def main():
    N = 100_000  # Розмір масиву
    Q = 50_000  # Кількість запитів
    array = generate_array(N)
    queries = generate_queries(Q, N)

    # Дерево Фенвіка для оптимізації
    fenwick_tree = FenwickTree(N)
    for i in range(N):
        fenwick_tree.update(i + 1, array[i])

    # Тест без кешу
    start_time = time.time()
    for query in queries:
        if query[0] == "Range":
            range_sum_no_cache(array, query[1], query[2])
        else:
            update_no_cache(array, query[1], query[2])
    end_time = time.time()
    print(f"Час виконання без кешування: {end_time - start_time:.2f} секунд")

    # Тест з Fenwick Tree
    start_time = time.time()
    for query in queries:
        if query[0] == "Range":
            range_sum_with_fenwick(fenwick_tree, query[1], query[2])
        else:
            update_with_fenwick(array, fenwick_tree, query[1], query[2])
    end_time = time.time()
    print(f"Час виконання з Fenwick Tree: {end_time - start_time:.2f} секунд")


if __name__ == "__main__":
    main()
