from tasks import add, mock_process_data

# Test the setup
print("Sending tasks...")
result1 = add.delay(5, 3)
result2 = mock_process_data.delay("World")

print(f"Add result: {result1.get(timeout=5)}")
print(f"Hello result: {result2.get(timeout=5)}")
print("Everything working!")