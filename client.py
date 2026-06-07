from tasks import add, process_data

# Sync call (blocks)
result = add.delay(4, 6)  
print(f"Task ID: {result.id}")

# Get result (blocks until done)
print(f"Result: {result.get(timeout=10)}")  # Output: 10

# Async usage - don't wait
task = process_data.delay("hello world")
print(f"Task running in background! ID: {task.id}")

# Check status later
print(f"Ready? {task.ready()}")  # False if still processing
print(f"Result: {task.get()}")   # Will wait for completion

# Multiple tasks in parallel
results = [add.delay(i, i*2) for i in range(5)]
for r in results:
    print(f"Async result: {r.get()}")  # [0, 3, 6, 9, 12]