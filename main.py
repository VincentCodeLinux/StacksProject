from collections import deque


queue = deque()


stack = []


last5 = deque(maxlen=5)


def add(cmd):
    queue.append(cmd)
    print(f"Added: {cmd}")


def execute():
    if queue:
        cmd = queue.popleft()  # Queue behavior
        stack.append(cmd)      # Stack behavior
        last5.append(cmd)      # Deque stores last 5
        print(f"Executed: {cmd}")
    else:
        print("No commands to execute.")


def undo():
    if stack:
        cmd = stack.pop()      # Stack undo
        print(f"Undone: {cmd}")
    else:
        print("Nothing to undo.")


def show_last5():
    print("Last 5 executed commands:", list(last5))

print("Simple Terminal Simulator")
print("Commands: ADD <cmd>, EXECUTE, UNDO, LAST5, EXIT")

while True:
    user_input = input("> ").strip()
    if user_input.upper() == "EXIT":
        break
    elif user_input.upper() == "EXECUTE":
        execute()
    elif user_input.upper() == "UNDO":
        undo()
    elif user_input.upper() == "LAST5":
        show_last5()
    elif user_input.upper().startswith("ADD "):
        cmd = user_input[4:].strip()
        add(cmd)
    else:
        print("Unknown command. Try ADD, EXECUTE, UNDO, LAST5, EXIT")