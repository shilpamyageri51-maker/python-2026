queue = []

# Enqueue
queue.append("A")
queue.append("B")
queue.append("C")

print("Queue:", queue)

# Dequeue
removed = queue.pop(0)
print("Removed Element:", removed)

print("Queue after dequeue:", queue)