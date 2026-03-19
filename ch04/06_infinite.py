# while True + break pattern
while True:
    cmd = input("Command (quit to exit): ")
    if cmd == "quit":
        print("Goodbye!")
        break
    print(f"You typed: {cmd}")
