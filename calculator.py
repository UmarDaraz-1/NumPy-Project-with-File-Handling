def add(a, b):
    return a + b

def subtract(a, b):   # spelling fix
    return a - b

def multiply(a, b):
    return a * b      # return added

def divide(a, b):     # spelling fix
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero")
    return a / b


OPS = { 
    '1': ("Add", add),
    '2': ("Subtract", subtract),
    '3': ("Multiply", multiply),
    '4': ("Divide", divide),
    'q': ("Quit", None)
}


def read_number(prompt):
    while True:
        raw = input(prompt).strip()
        try:
            return float(raw)
        except ValueError:
            print("Invalid Number. Try again")


while True:
    # 1) Menu print karna
    for key in ('1','2','3','4','q'):
        name, _ = OPS[key]   # dictionary name fix
        print(f"  {key}) {name}")
    choice = input("Enter choice: ").strip().lower()

    # 2) Quit condition
    if choice == 'q':
        print("Goodbye!")
        break

    # 3) Invalid choice handle
    if choice not in OPS:
        print("❌ Invalid choice. Try again.")
        continue

    # 4) Numbers lena
    a = read_number("Enter first number: ")
    b = read_number("Enter second number: ")

    # 5) Function call karna
    name, fn = OPS[choice]
    try:
        result = fn(a, b)
        out = int(result) if result.is_integer() else result
        print(f"✅ {name}: {a} and {b} -> {out}")
    except ZeroDivisionError as e:
        print(f"❌ {e}")
