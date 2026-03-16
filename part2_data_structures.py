"""
Assignment 6 – Part 2: Elementary Data Structures
===================================================
Implementations (from scratch, no standard-library collections):
  1. DynamicArray   – resizable array with O(1) amortised append
  2. Matrix         – 2-D array with basic operations
  3. Stack          – array-backed LIFO structure
  4. Queue          – circular-array-backed FIFO structure
  5. SinglyLinkedList – pointer-based linked list
  6. DoublyLinkedList – doubly-linked list (bonus)
  7. RootedTree     – rooted tree using linked-list child/sibling representation

Author : Khizer Khan
Date   : March 2026
"""


# ═══════════════════════════════════════════════════════════════════════════
# 1. DYNAMIC ARRAY
# ═══════════════════════════════════════════════════════════════════════════

class DynamicArray:
    """
    A resizable array (similar to Python's built-in list) implemented using
    a fixed-size Python list internally.

    Time Complexities
    -----------------
    Access  (get/set)  : O(1)
    Append             : O(1) amortised  (O(n) on resize)
    Insert at index    : O(n)
    Delete at index    : O(n)
    Search (linear)    : O(n)
    """

    INITIAL_CAPACITY = 4
    GROWTH_FACTOR    = 2       # double capacity on overflow
    SHRINK_THRESHOLD = 0.25    # shrink when load factor < 25 %

    def __init__(self):
        self._capacity = self.INITIAL_CAPACITY
        self._size     = 0
        self._data     = [None] * self._capacity

    # ── Private helpers ──────────────────────────────────────────────────────

    def _resize(self, new_capacity: int):
        """Allocate a new backing array of *new_capacity* and copy data."""
        new_data = [None] * new_capacity
        for i in range(self._size):
            new_data[i] = self._data[i]
        self._data     = new_data
        self._capacity = new_capacity

    def _check_index(self, index: int):
        if not (0 <= index < self._size):
            raise IndexError(f"Index {index} out of range [0, {self._size - 1}]")

    # ── Public interface ─────────────────────────────────────────────────────

    def __len__(self):
        return self._size

    def __getitem__(self, index: int):
        """O(1) random access."""
        self._check_index(index)
        return self._data[index]

    def __setitem__(self, index: int, value):
        """O(1) update."""
        self._check_index(index)
        self._data[index] = value

    def append(self, value):
        """
        O(1) amortised append.
        Doubles the backing array when capacity is exhausted.
        """
        if self._size == self._capacity:
            self._resize(self._capacity * self.GROWTH_FACTOR)
        self._data[self._size] = value
        self._size += 1

    def insert(self, index: int, value):
        """
        O(n) insertion at *index*.  Shifts all elements from *index* onwards
        one position to the right.
        """
        if index < 0 or index > self._size:
            raise IndexError(f"Insert index {index} out of range [0, {self._size}]")
        if self._size == self._capacity:
            self._resize(self._capacity * self.GROWTH_FACTOR)
        for i in range(self._size, index, -1):
            self._data[i] = self._data[i - 1]
        self._data[index] = value
        self._size += 1

    def delete(self, index: int):
        """
        O(n) deletion at *index*.  Shifts elements left and halves the backing
        array when the load factor drops below SHRINK_THRESHOLD.
        """
        self._check_index(index)
        removed = self._data[index]
        for i in range(index, self._size - 1):
            self._data[i] = self._data[i + 1]
        self._data[self._size - 1] = None
        self._size -= 1
        # Shrink to avoid wasting memory
        if self._size > 0 and self._size < self._capacity * self.SHRINK_THRESHOLD:
            self._resize(max(self.INITIAL_CAPACITY, self._capacity // 2))
        return removed

    def search(self, value) -> int:
        """O(n) linear search. Returns first index or -1 if not found."""
        for i in range(self._size):
            if self._data[i] == value:
                return i
        return -1

    def to_list(self) -> list:
        return [self._data[i] for i in range(self._size)]

    def __repr__(self):
        return f"DynamicArray({self.to_list()}, size={self._size}, cap={self._capacity})"


# ═══════════════════════════════════════════════════════════════════════════
# 2. MATRIX
# ═══════════════════════════════════════════════════════════════════════════

class Matrix:
    """
    A 2-D matrix backed by a list-of-lists.

    Time Complexities
    -----------------
    Access  (get/set) : O(1)
    Row insertion     : O(n)  – n = number of columns
    Row deletion      : O(m)  – m = number of rows
    Matrix addition   : O(m × n)
    Matrix multiply   : O(m × k × n)  naïve
    Transpose         : O(m × n)
    """

    def __init__(self, rows: int, cols: int, default=0):
        if rows <= 0 or cols <= 0:
            raise ValueError("Dimensions must be positive integers.")
        self._rows = rows
        self._cols = cols
        self._data = [[default] * cols for _ in range(rows)]

    @classmethod
    def from_list(cls, data: list) -> "Matrix":
        """Create a Matrix from a list-of-lists."""
        rows = len(data)
        cols = len(data[0]) if rows else 0
        m = cls(rows, cols)
        for i, row in enumerate(data):
            if len(row) != cols:
                raise ValueError("All rows must have the same length.")
            for j, val in enumerate(row):
                m._data[i][j] = val
        return m

    def get(self, i: int, j: int):
        """O(1) element access."""
        return self._data[i][j]

    def set(self, i: int, j: int, value):
        """O(1) element update."""
        self._data[i][j] = value

    def insert_row(self, index: int, row: list):
        """O(n) row insertion."""
        if len(row) != self._cols:
            raise ValueError(f"Row length {len(row)} ≠ {self._cols}")
        self._data.insert(index, row[:])
        self._rows += 1

    def delete_row(self, index: int):
        """O(m) row deletion."""
        if not (0 <= index < self._rows):
            raise IndexError(f"Row index {index} out of range.")
        self._data.pop(index)
        self._rows -= 1

    def transpose(self) -> "Matrix":
        """O(m×n) transpose, returns a new Matrix."""
        t = Matrix(self._cols, self._rows)
        for i in range(self._rows):
            for j in range(self._cols):
                t._data[j][i] = self._data[i][j]
        return t

    def __add__(self, other: "Matrix") -> "Matrix":
        """O(m×n) element-wise addition."""
        if self._rows != other._rows or self._cols != other._cols:
            raise ValueError("Matrix dimensions must match for addition.")
        result = Matrix(self._rows, self._cols)
        for i in range(self._rows):
            for j in range(self._cols):
                result._data[i][j] = self._data[i][j] + other._data[i][j]
        return result

    def __mul__(self, other: "Matrix") -> "Matrix":
        """O(m×k×n) naïve matrix multiplication."""
        if self._cols != other._rows:
            raise ValueError(
                f"Cannot multiply ({self._rows}×{self._cols}) by ({other._rows}×{other._cols})."
            )
        result = Matrix(self._rows, other._cols)
        for i in range(self._rows):
            for j in range(other._cols):
                s = 0
                for k in range(self._cols):
                    s += self._data[i][k] * other._data[k][j]
                result._data[i][j] = s
        return result

    def __repr__(self):
        lines = ["Matrix(["]
        for row in self._data:
            lines.append(f"  {row},")
        lines.append("])")
        return "\n".join(lines)


# ═══════════════════════════════════════════════════════════════════════════
# 3. STACK  (array-backed)
# ═══════════════════════════════════════════════════════════════════════════

class Stack:
    """
    LIFO stack backed by a Python list (which itself is a dynamic array).

    Time Complexities
    -----------------
    push   : O(1) amortised
    pop    : O(1) amortised
    peek   : O(1)
    search : O(n)
    """

    def __init__(self):
        self._data = []

    def push(self, value):
        """O(1) amortised – appends to the end of the backing list."""
        self._data.append(value)

    def pop(self):
        """O(1) amortised – removes and returns the top element."""
        if self.is_empty():
            raise IndexError("pop from an empty stack")
        return self._data.pop()

    def peek(self):
        """O(1) – returns the top element without removing it."""
        if self.is_empty():
            raise IndexError("peek on an empty stack")
        return self._data[-1]

    def is_empty(self) -> bool:
        return len(self._data) == 0

    def size(self) -> int:
        return len(self._data)

    def search(self, value) -> int:
        """
        O(n) – returns the 1-based position from the top of the stack,
        or -1 if not found.  (Mirrors Java Stack.search behaviour.)
        """
        for i in range(len(self._data) - 1, -1, -1):
            if self._data[i] == value:
                return len(self._data) - i
        return -1

    def __repr__(self):
        return f"Stack(top→{list(reversed(self._data))})"


# ═══════════════════════════════════════════════════════════════════════════
# 4. QUEUE  (circular array-backed)
# ═══════════════════════════════════════════════════════════════════════════

class Queue:
    """
    FIFO queue backed by a circular array to achieve O(1) enqueue *and*
    dequeue (no shifting required).

    Time Complexities
    -----------------
    enqueue  : O(1) amortised  (O(n) on resize)
    dequeue  : O(1) amortised
    peek     : O(1)
    """

    INITIAL_CAPACITY = 8

    def __init__(self):
        self._capacity = self.INITIAL_CAPACITY
        self._data     = [None] * self._capacity
        self._head     = 0       # index of the front element
        self._size     = 0

    def _resize(self, new_capacity: int):
        """Linearise the circular buffer into a fresh array."""
        new_data = [None] * new_capacity
        for i in range(self._size):
            new_data[i] = self._data[(self._head + i) % self._capacity]
        self._data     = new_data
        self._head     = 0
        self._capacity = new_capacity

    def enqueue(self, value):
        """O(1) amortised – inserts at the tail."""
        if self._size == self._capacity:
            self._resize(self._capacity * 2)
        tail = (self._head + self._size) % self._capacity
        self._data[tail] = value
        self._size += 1

    def dequeue(self):
        """O(1) amortised – removes and returns the front element."""
        if self.is_empty():
            raise IndexError("dequeue from an empty queue")
        value = self._data[self._head]
        self._data[self._head] = None
        self._head = (self._head + 1) % self._capacity
        self._size -= 1
        if self._size > 0 and self._size <= self._capacity // 4:
            self._resize(max(self.INITIAL_CAPACITY, self._capacity // 2))
        return value

    def peek(self):
        """O(1) – returns the front element without removing it."""
        if self.is_empty():
            raise IndexError("peek on an empty queue")
        return self._data[self._head]

    def is_empty(self) -> bool:
        return self._size == 0

    def size(self) -> int:
        return self._size

    def to_list(self) -> list:
        """Returns elements front→back."""
        return [self._data[(self._head + i) % self._capacity] for i in range(self._size)]

    def __repr__(self):
        return f"Queue(front→{self.to_list()})"


# ═══════════════════════════════════════════════════════════════════════════
# 5. SINGLY LINKED LIST
# ═══════════════════════════════════════════════════════════════════════════

class SLLNode:
    """Node for a singly linked list."""
    __slots__ = ("data", "next")

    def __init__(self, data, next_node=None):
        self.data = data
        self.next = next_node


class SinglyLinkedList:
    """
    Singly linked list with head and tail pointers.

    Time Complexities
    -----------------
    prepend (insert at head) : O(1)
    append  (insert at tail) : O(1)  – tail pointer maintained
    insert at index          : O(n)
    delete at head           : O(1)
    delete at tail           : O(n)  – must traverse to second-to-last
    delete by value          : O(n)
    search                   : O(n)
    traversal                : O(n)
    """

    def __init__(self):
        self._head = None
        self._tail = None
        self._size = 0

    def prepend(self, data):
        """O(1) insertion at the head."""
        node = SLLNode(data, self._head)
        self._head = node
        if self._tail is None:
            self._tail = node
        self._size += 1

    def append(self, data):
        """O(1) insertion at the tail."""
        node = SLLNode(data)
        if self._tail:
            self._tail.next = node
        else:
            self._head = node
        self._tail = node
        self._size += 1

    def insert_at(self, index: int, data):
        """O(n) insertion before the element at position *index* (0-indexed)."""
        if index < 0 or index > self._size:
            raise IndexError(f"Index {index} out of range [0, {self._size}]")
        if index == 0:
            self.prepend(data)
            return
        if index == self._size:
            self.append(data)
            return
        current = self._head
        for _ in range(index - 1):
            current = current.next
        new_node = SLLNode(data, current.next)
        current.next = new_node
        self._size += 1

    def delete_head(self):
        """O(1) deletion at the head."""
        if not self._head:
            raise IndexError("delete from an empty list")
        data = self._head.data
        self._head = self._head.next
        if self._head is None:
            self._tail = None
        self._size -= 1
        return data

    def delete_tail(self):
        """O(n) deletion at the tail (must find the penultimate node)."""
        if not self._head:
            raise IndexError("delete from an empty list")
        if self._head is self._tail:
            data = self._head.data
            self._head = self._tail = None
            self._size -= 1
            return data
        current = self._head
        while current.next is not self._tail:
            current = current.next
        data = self._tail.data
        current.next = None
        self._tail = current
        self._size -= 1
        return data

    def delete_value(self, value) -> bool:
        """
        O(n) deletion of the first occurrence of *value*.
        Returns True if deleted, False if not found.
        """
        if not self._head:
            return False
        if self._head.data == value:
            self.delete_head()
            return True
        current = self._head
        while current.next:
            if current.next.data == value:
                if current.next is self._tail:
                    self._tail = current
                current.next = current.next.next
                self._size -= 1
                return True
            current = current.next
        return False

    def search(self, value) -> int:
        """O(n) linear search. Returns the 0-based index or -1."""
        current = self._head
        idx = 0
        while current:
            if current.data == value:
                return idx
            current = current.next
            idx += 1
        return -1

    def traverse(self) -> list:
        """O(n) traversal – returns all elements as a list."""
        result = []
        current = self._head
        while current:
            result.append(current.data)
            current = current.next
        return result

    def reverse(self):
        """O(n) in-place reversal of the list."""
        prev = None
        current = self._head
        self._tail = self._head
        while current:
            nxt = current.next
            current.next = prev
            prev = current
            current = nxt
        self._head = prev

    def __len__(self):
        return self._size

    def __repr__(self):
        return " → ".join(str(x) for x in self.traverse()) + " → None"


# ═══════════════════════════════════════════════════════════════════════════
# 6. DOUBLY LINKED LIST  (bonus)
# ═══════════════════════════════════════════════════════════════════════════

class DLLNode:
    """Node for a doubly linked list."""
    __slots__ = ("data", "prev", "next")

    def __init__(self, data, prev=None, next_node=None):
        self.data = data
        self.prev = prev
        self.next = next_node


class DoublyLinkedList:
    """
    Doubly linked list using sentinel head and tail nodes to simplify
    boundary conditions.

    Time Complexities
    -----------------
    insert at head / tail : O(1)
    insert at index       : O(n)
    delete at head / tail : O(1)
    delete by value       : O(n)  search  +  O(1) delete
    search                : O(n)
    traversal (both dirs) : O(n)
    """

    def __init__(self):
        # Sentinel nodes (do not store user data)
        self._head = DLLNode(None)   # dummy head
        self._tail = DLLNode(None)   # dummy tail
        self._head.next = self._tail
        self._tail.prev = self._head
        self._size = 0

    def _insert_between(self, data, before: DLLNode, after: DLLNode):
        """O(1) – insert a new node holding *data* between *before* and *after*."""
        node = DLLNode(data, before, after)
        before.next = node
        after.prev  = node
        self._size += 1
        return node

    def _delete_node(self, node: DLLNode):
        """O(1) – remove an existing (non-sentinel) node."""
        node.prev.next = node.next
        node.next.prev = node.prev
        self._size -= 1
        return node.data

    def prepend(self, data):
        """O(1) insertion at the front."""
        self._insert_between(data, self._head, self._head.next)

    def append(self, data):
        """O(1) insertion at the back."""
        self._insert_between(data, self._tail.prev, self._tail)

    def delete_head(self):
        """O(1) deletion from the front."""
        if self._size == 0:
            raise IndexError("delete from an empty list")
        return self._delete_node(self._head.next)

    def delete_tail(self):
        """O(1) deletion from the back."""
        if self._size == 0:
            raise IndexError("delete from an empty list")
        return self._delete_node(self._tail.prev)

    def delete_value(self, value) -> bool:
        """O(n) deletion of the first occurrence of *value*."""
        current = self._head.next
        while current is not self._tail:
            if current.data == value:
                self._delete_node(current)
                return True
            current = current.next
        return False

    def search(self, value) -> int:
        """O(n) linear search. Returns 0-based index or -1."""
        current = self._head.next
        idx = 0
        while current is not self._tail:
            if current.data == value:
                return idx
            current = current.next
            idx += 1
        return -1

    def traverse_forward(self) -> list:
        result = []
        current = self._head.next
        while current is not self._tail:
            result.append(current.data)
            current = current.next
        return result

    def traverse_backward(self) -> list:
        result = []
        current = self._tail.prev
        while current is not self._head:
            result.append(current.data)
            current = current.prev
        return result

    def __len__(self):
        return self._size

    def __repr__(self):
        fwd = " ⇌ ".join(str(x) for x in self.traverse_forward())
        return f"None ⇌ {fwd} ⇌ None"


# ═══════════════════════════════════════════════════════════════════════════
# 7. ROOTED TREE  (left-child / right-sibling representation)
# ═══════════════════════════════════════════════════════════════════════════

class TreeNode:
    """
    Node for a rooted tree using the left-child / right-sibling (LC-RS)
    linked representation.  This allows an unbounded number of children
    while using only two pointers per node.
    """
    __slots__ = ("key", "left_child", "right_sibling", "parent")

    def __init__(self, key):
        self.key           = key
        self.left_child    = None    # first child
        self.right_sibling = None    # next sibling
        self.parent        = None


class RootedTree:
    """
    General rooted tree stored with the LC-RS (left-child / right-sibling)
    representation.

    Supported operations
    --------------------
    add_child(parent, child_key) : O(k) where k = number of existing children
    depth(node)                  : O(depth)  – walk to root
    height(node)                 : O(n)      – DFS
    DFS pre-order traversal      : O(n)
    BFS level-order traversal    : O(n)
    """

    def __init__(self, root_key):
        self.root = TreeNode(root_key)

    def add_child(self, parent: TreeNode, child_key) -> TreeNode:
        """
        Add a new leaf with *child_key* as the last child of *parent*.
        O(k) where k is the current number of children of *parent*.
        """
        child = TreeNode(child_key)
        child.parent = parent

        if parent.left_child is None:
            parent.left_child = child
        else:
            # Traverse to the last sibling
            sibling = parent.left_child
            while sibling.right_sibling:
                sibling = sibling.right_sibling
            sibling.right_sibling = child
        return child

    def depth(self, node: TreeNode) -> int:
        """
        O(depth) – number of edges on the path from *node* to the root.
        The root has depth 0.
        """
        d = 0
        current = node
        while current.parent is not None:
            d += 1
            current = current.parent
        return d

    def height(self, node: TreeNode = None) -> int:
        """
        O(n) – maximum number of edges on any downward path from *node*.
        A leaf has height 0.
        """
        if node is None:
            node = self.root
        if node.left_child is None:
            return 0
        max_h = 0
        child = node.left_child
        while child:
            max_h = max(max_h, 1 + self.height(child))
            child = child.right_sibling
        return max_h

    def dfs_preorder(self, node: TreeNode = None) -> list:
        """O(n) DFS pre-order traversal (parent before children)."""
        if node is None:
            node = self.root
        result = [node.key]
        child = node.left_child
        while child:
            result.extend(self.dfs_preorder(child))
            child = child.right_sibling
        return result

    def bfs_levelorder(self) -> list:
        """O(n) BFS level-order traversal."""
        if not self.root:
            return []
        result  = []
        from collections import deque
        queue = deque([self.root])
        while queue:
            node = queue.popleft()
            result.append(node.key)
            child = node.left_child
            while child:
                queue.append(child)
                child = child.right_sibling
        return result

    def print_tree(self, node: TreeNode = None, prefix: str = "", is_last: bool = True):
        """Pretty-print the tree structure."""
        if node is None:
            node = self.root
        connector = "└── " if is_last else "├── "
        print(prefix + connector + str(node.key))
        children = []
        child = node.left_child
        while child:
            children.append(child)
            child = child.right_sibling
        for i, c in enumerate(children):
            extension = "    " if is_last else "│   "
            self.print_tree(c, prefix + extension, i == len(children) - 1)

    def __repr__(self):
        return f"RootedTree(root={self.root.key}, height={self.height()})"


# ═══════════════════════════════════════════════════════════════════════════
# DEMONSTRATION & TESTING
# ═══════════════════════════════════════════════════════════════════════════

def demo_dynamic_array():
    print("─" * 50)
    print("1. DYNAMIC ARRAY")
    print("─" * 50)
    da = DynamicArray()
    for v in [10, 20, 30, 40, 50]:
        da.append(v)
    print(f"After appends : {da}")
    da.insert(2, 25)
    print(f"Insert 25 @ 2 : {da}")
    da.delete(0)
    print(f"Delete @ 0    : {da}")
    print(f"Search 40     : index={da.search(40)}")
    print(f"da[2]         : {da[2]}")
    print()


def demo_matrix():
    print("─" * 50)
    print("2. MATRIX")
    print("─" * 50)
    A = Matrix.from_list([[1, 2], [3, 4]])
    B = Matrix.from_list([[5, 6], [7, 8]])
    print("A =\n", A)
    print("B =\n", B)
    print("A + B =\n", A + B)
    print("A × B =\n", A * B)
    print("A^T =\n", A.transpose())
    print()


def demo_stack():
    print("─" * 50)
    print("3. STACK")
    print("─" * 50)
    s = Stack()
    for v in [1, 2, 3, 4, 5]:
        s.push(v)
    print(f"After pushes : {s}")
    print(f"Peek         : {s.peek()}")
    print(f"Pop          : {s.pop()}")
    print(f"Search(3)    : position {s.search(3)} from top")
    print(f"After pop    : {s}")
    print()

    # Practical example: balanced parentheses checker
    def is_balanced(expr):
        stk = Stack()
        pairs = {')': '(', ']': '[', '}': '{'}
        for ch in expr:
            if ch in '([{':
                stk.push(ch)
            elif ch in ')]}':
                if stk.is_empty() or stk.peek() != pairs[ch]:
                    return False
                stk.pop()
        return stk.is_empty()

    tests = ["(a + b) * [c - {d}]", "((())", "{[}]"]
    for t in tests:
        print(f"  '{t}' → balanced={is_balanced(t)}")
    print()


def demo_queue():
    print("─" * 50)
    print("4. QUEUE  (circular array)")
    print("─" * 50)
    q = Queue()
    for v in [10, 20, 30, 40]:
        q.enqueue(v)
    print(f"After enqueues : {q}")
    print(f"Dequeue        : {q.dequeue()}")
    print(f"Peek           : {q.peek()}")
    q.enqueue(50)
    print(f"Enqueue 50     : {q}")
    print()


def demo_singly_linked_list():
    print("─" * 50)
    print("5. SINGLY LINKED LIST")
    print("─" * 50)
    sll = SinglyLinkedList()
    for v in [1, 2, 3, 4, 5]:
        sll.append(v)
    print(f"After appends  : {sll}")
    sll.prepend(0)
    print(f"Prepend 0      : {sll}")
    sll.insert_at(3, 99)
    print(f"Insert 99 @ 3  : {sll}")
    sll.delete_value(99)
    print(f"Delete 99      : {sll}")
    sll.delete_head()
    print(f"Delete head    : {sll}")
    sll.delete_tail()
    print(f"Delete tail    : {sll}")
    sll.reverse()
    print(f"Reversed       : {sll}")
    print(f"Search(3)      : index {sll.search(3)}")
    print()


def demo_doubly_linked_list():
    print("─" * 50)
    print("6. DOUBLY LINKED LIST  (bonus)")
    print("─" * 50)
    dll = DoublyLinkedList()
    for v in [10, 20, 30, 40]:
        dll.append(v)
    print(f"Forward  : {dll}")
    print(f"Backward : {dll.traverse_backward()}")
    dll.prepend(5)
    print(f"Prepend 5: {dll}")
    dll.delete_tail()
    print(f"Del tail : {dll}")
    print()


def demo_rooted_tree():
    print("─" * 50)
    print("7. ROOTED TREE  (LC-RS representation)")
    print("─" * 50)
    tree = RootedTree("A")
    b = tree.add_child(tree.root, "B")
    c = tree.add_child(tree.root, "C")
    d = tree.add_child(tree.root, "D")
    e = tree.add_child(b, "E")
    f = tree.add_child(b, "F")
    g = tree.add_child(c, "G")
    tree.add_child(e, "H")

    print("Tree structure:")
    tree.print_tree()
    print(f"\nDFS pre-order  : {tree.dfs_preorder()}")
    print(f"BFS level-order: {tree.bfs_levelorder()}")
    print(f"Height of tree : {tree.height()}")
    print(f"Depth of G     : {tree.depth(g)}")
    print(f"Depth of H     : {tree.depth(e.left_child)}")
    print()


def print_complexity_table():
    print("=" * 70)
    print("TIME COMPLEXITY SUMMARY – ELEMENTARY DATA STRUCTURES")
    print("=" * 70)
    rows = [
        ("Structure",        "Access",  "Search", "Insert",    "Delete"),
        ("-" * 16,           "-" * 8,   "-" * 8,  "-" * 10,   "-" * 10),
        ("Dynamic Array",    "O(1)",    "O(n)",   "O(n)/O(1)†","O(n)/O(1)†"),
        ("Matrix",           "O(1)",    "O(mn)",  "O(n)",      "O(n)"),
        ("Stack",            "O(n)",    "O(n)",   "O(1)†",     "O(1)†"),
        ("Queue (circular)", "O(n)",    "O(n)",   "O(1)†",     "O(1)†"),
        ("Singly Linked",    "O(n)",    "O(n)",   "O(1)/O(n)", "O(1)/O(n)"),
        ("Doubly Linked",    "O(n)",    "O(n)",   "O(1)/O(n)", "O(1)/O(n)"),
        ("Rooted Tree",      "O(n)",    "O(n)",   "O(k)",      "O(n)"),
    ]
    fmt = "{:<20} {:<10} {:<10} {:<12} {:<12}"
    for row in rows:
        print(fmt.format(*row))
    print("\n† amortised")
    print()


if __name__ == "__main__":
    print("=" * 60)
    print("PART 2: ELEMENTARY DATA STRUCTURES – DEMONSTRATION")
    print("=" * 60)
    print()

    print_complexity_table()
    demo_dynamic_array()
    demo_matrix()
    demo_stack()
    demo_queue()
    demo_singly_linked_list()
    demo_doubly_linked_list()
    demo_rooted_tree()

    print("Part 2 complete.")
