import timeit
import functools
import matplotlib.pyplot as plt
import numpy as np
import matplotlib

# Встановлюємо бекенд для PyCharm
matplotlib.use('TkAgg')


# LRU Cache approach
def fibonacci_lru(n):
    @functools.lru_cache(maxsize=None)
    def fib(n):
        if n < 2:
            return n
        return fib(n - 1) + fib(n - 2)

    return fib(n)


# Splay Tree implementation
class Node:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.left = None
        self.right = None


class SplayTree:
    def __init__(self):
        self.root = None

    def _splay(self, root, key):
        if not root or root.key == key:
            return root

        if key < root.key:
            if not root.left:
                return root
            if key < root.left.key:
                root.left.left = self._splay(root.left.left, key)
                root = self._rotate_right(root)
            elif key > root.left.key:
                root.left.right = self._splay(root.left.right, key)
                if root.left.right:
                    root.left = self._rotate_left(root.left)
            return self._rotate_right(root) if root.left else root
        else:
            if not root.right:
                return root
            if key > root.right.key:
                root.right.right = self._splay(root.right.right, key)
                root = self._rotate_left(root)
            elif key < root.right.key:
                root.right.left = self._splay(root.right.left, key)
                if root.right.left:
                    root.right = self._rotate_right(root.right)
            return self._rotate_left(root) if root.right else root

    def _rotate_left(self, root):
        new_root = root.right
        root.right = new_root.left
        new_root.left = root
        return new_root

    def _rotate_right(self, root):
        new_root = root.left
        root.left = new_root.right
        new_root.right = root
        return new_root

    def insert(self, key, value):
        if not self.root:
            self.root = Node(key, value)
            return
        self.root = self._splay(self.root, key)
        if key == self.root.key:
            return
        new_node = Node(key, value)
        if key < self.root.key:
            new_node.right = self.root
            new_node.left = self.root.left
            self.root.left = None
        else:
            new_node.left = self.root
            new_node.right = self.root.right
            self.root.right = None
        self.root = new_node

    def search(self, key):
        if not self.root:
            return None
        self.root = self._splay(self.root, key)
        return self.root.value if self.root.key == key else None


def fibonacci_splay(n, tree):
    if n < 2:
        return n
    cached_value = tree.search(n)
    if cached_value is not None:
        return cached_value
    result = fibonacci_splay(n - 1, tree) + fibonacci_splay(n - 2, tree)
    tree.insert(n, result)
    return result


# Performance measurement
n_values = list(range(0, 950, 50))
lru_times = []
splay_times = []

for n in n_values:
    tree = SplayTree()
    lru_time = timeit.timeit(lambda: fibonacci_lru(n), number=5) / 5
    splay_time = timeit.timeit(lambda: fibonacci_splay(n, tree), number=5) / 5
    lru_times.append(lru_time)
    splay_times.append(splay_time)

# Print table before showing the plot
print(f"{'n':<10}{'LRU Cache Time (s)':<25}{'Splay Tree Time (s)'}")
print("-" * 50)
for i in range(len(n_values)):
    print(f"{n_values[i]:<10}{lru_times[i]:<25}{splay_times[i]}")

# Plot results
plt.figure(figsize=(10, 5))
plt.plot(n_values, lru_times, label='LRU Cache', marker='o')
plt.plot(n_values, splay_times, label='Splay Tree', marker='x')
plt.xlabel('Число Фібоначчі (n)')
plt.ylabel('Середній час виконання (секунди)')
plt.title('Порівняння часу виконання для LRU Cache та Splay Tree')
plt.legend()
plt.grid(True)
plt.show()
