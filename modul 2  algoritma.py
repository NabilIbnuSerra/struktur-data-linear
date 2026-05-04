#ARRAY
data = [10,20,30,40]
#akses
print(data[0])

#tambah
data.append(50)

#hapus
data.remove(30)

print(data) 

#LINKED LIST SEDEHNANA
class Node:
    def __init__(self,data):
        self.data = data
        self.next = Node
#membuat node
n1 = Node(10)
n2 = Node(20)

n1.next = n2

print(n1.data)
print(n1.next.data)

#STACK
stack = []
#push
stack.append(10)
stack.append(20)

#pop
stack.pop()

print(stack)

#QUEUE
from collections import deque
queue = deque()

#enqueue
queue.append(10)
queue.append(20)

#dequeue
queue.popleft()

print(queue)

#STUDI KASUS
#Stack  untuk membalik kata
kata = input ("Masukkan kata:")
stack=[]
for huruf in kata:
    stack.append(huruf)

hasil = ""
while stack:
    hasil += stack.pop()

print("Kata dibalik:", hasil)


#Queue untuk Antrian Mahasiswa
from collections import deque
queue = deque()

queue.append("A")
queue.append("B")
queue.append("C")
print("antrian:", list(queue))

queue.popleft()
print("setelah dilayani:", list (queue))

#Linked List
print("STUDI KASUS 3")
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

# buat node
node1 = Node(40)
node2 = Node(50)
node3 = Node(60)

# hubungkan
node1.next = node2
node2.next = node3

# traversal
current = node1
while current:
    print(current.data)
    current = current.next