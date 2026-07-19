from collections import deque

queue = deque()
queue.append("hello")
queue.append("hello world")
queue.append("go go spain")
print(queue.popleft()) 
print(queue)

clothes = deque()
clothes.append("jeans")
clothes.append("t-shirt")
clothes.append(" jacket")

print(clothes.popleft())