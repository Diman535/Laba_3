class Node:
    def __init__(self, data, priority=0):
        self.data = data
        self.priority = priority
        self.next = None

# ===== Приоритетная очередь =====
class PriorityQueue:
    def __init__(self):
        self.front = None

    def enqueue(self, data, priority):
        new_node = Node(data, priority)
        if self.front is None or priority > self.front.priority:
            new_node.next = self.front
            self.front = new_node
        else:
            current = self.front
            while current.next is not None and current.next.priority >= priority:
                current = current.next
            new_node.next = current.next
            current.next = new_node

    def dequeue(self):
        if self.is_empty():
            print("Очередь пуста!")
            return None
            
        min_priority = float('inf')  
        prev_min = None              
        current = self.front        
        previous = None              
        
        while current is not None:
            if current.priority < min_priority:
                min_priority = current.priority
                prev_min = previous
                
            previous = current
            current = current.next
        
        if prev_min is None:         
            data = self.front.data
            self.front = self.front.next
        else:                         
            data = prev_min.next.data
            prev_min.next = prev_min.next.next
        
        return data

    def is_empty(self):
        return self.front is None

    def print_queue(self):
        current = self.front
        elements = []
        while current is not None:
            elements.append((current.data, current.priority))
            current = current.next
        print("Приоритетная очередь:", elements)
# ===== Обычная очередь =====
class Queue:
    def __init__(self):
        self.front = None
        self.rear = None

    def enqueue(self, data):
        new_node = Node(data)
        if self.rear is None:
            self.front = self.rear = new_node
        else:
            self.rear.next = new_node
            self.rear = new_node

    def dequeue(self):
        if self.is_empty():
            print("Очередь пуста!")
            return None
        data = self.front.data
        self.front = self.front.next
        if self.front is None:
            self.rear = None
        return data

    def is_empty(self):
        return self.front is None

    def print_queue(self):
        current = self.front
        elements = []
        while current is not None:
            elements.append(current.data)
            current = current.next
        print("Очередь:", elements)

# ===== Стек =====
class Stack:
    def __init__(self):
        self.top = None

    def push(self, data):
        new_node = Node(data)
        new_node.next = self.top
        self.top = new_node

    def pop(self):
        if self.is_empty():
            print("Стек пуст!")
            return None
        data = self.top.data
        self.top = self.top.next
        return data

    def is_empty(self):
        return self.top is None

    def print_stack(self):
        current = self.top
        elements = []
        while current is not None:
            elements.append(current.data)
            current = current.next
        print("Стек (сверху вниз):", elements)

# ===== Интерфейс командной строки =====
def main_menu():
    queue = Queue()
    stack = Stack()
    pqueue = PriorityQueue()

    while True:
        print("\nВыберите структуру данных:")
        print("1. Обычная очередь")
        print("2. Демонстрация стека")
        print("3. Приоритетная очередь")
        print("4. Выход")
        choice = input("Ваш выбор: ")

        if choice == "1": 
            work_with_queue(queue)
        elif choice == "2":  
            work_with_stack(stack)
        elif choice == "3": 
            work_with_priority_queue(pqueue)
        elif choice == "4":
            break
        else:
            print("Неправильный выбор. Повторите попытку.")

def work_with_queue(q):
    while True:
        print("\nМеню очереди:")
        print("1. Добавить элемент")
        print("2. Удалить элемент")
        print("3. Показать содержимое")
        print("4. Выйти назад")
        choice = input("Ваш выбор: ")
        
        if choice == "1":
            val = input("Введите значение элемента: ")
            q.enqueue(val)
        elif choice == "2":
            result = q.dequeue()
            if result is not None:
                print(f"Извлечённый элемент: {result}")
        elif choice == "3":
            q.print_queue()
        elif choice == "4":
            break
        else:
            print("Неправильный выбор. Повторите попытку.")

def work_with_stack(s):
    while True:
        print("\nМеню стека:")
        print("1. Добавить элемент")
        print("2. Достать элемент")
        print("3. Показать содержимое стека")
        print("4. Выйти назад")
        choice = input("Ваш выбор: ")
        
        if choice == "1":
            val = input("Введите значение элемента: ")
            s.push(val)
        elif choice == "2":
            result = s.pop()
            if result is not None:
                print(f"Доставлен элемент: {result}")
        elif choice == "3":
            s.print_stack()
        elif choice == "4":
            break
        else:
            print("Неправильный выбор. Повторите попытку.")

def work_with_priority_queue(pq):
    while True:
        print("\nМеню приоритетной очереди:")
        print("1. Добавить элемент")
        print("2. Удалить элемент")
        print("3. Показать содержимое приоритизированной очереди")
        print("4. Выйти назад")
        choice = input("Ваш выбор: ")
        
        if choice == "1":
            val = input("Введите значение элемента: ")
            pri = int(input("Введите приоритет элемента: "))
            pq.enqueue(val, pri)
        elif choice == "2":
            result = pq.dequeue()
            if result is not None:
                print(f"Извлечённый элемент: {result}")
        elif choice == "3":
            pq.print_queue()
        elif choice == "4":
            break
        else:
            print("Неправильный выбор. Повторите попытку.")

if __name__ == "__main__":
    main_menu()

