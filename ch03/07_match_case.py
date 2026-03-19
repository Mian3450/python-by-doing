# HTTP status code handler
status = 404

match status:
    case 200:
        print("OK")
    case 301:
        print("Redirect")
    case 404:
        print("Not Found")
    case 500:
        print("Server Error")
    case _:
        print(f"Unknown: {status}")

# Command parser
cmd = input("Command: ").lower().strip()

match cmd:
    case "help":
        print("Available: help, status, quit")
    case "status":
        print("All systems running.")
    case "quit":
        print("Goodbye!")
    case _:
        print(f"Unknown command: {cmd}")
