def calculate(expression):
    try:
        # Evaluate safely (basic math only)
        result = eval(expression, {"__builtins__": None}, {})
        return result
    except:
        return "Error"

def main():
    print("Simple Calculator")
    print("Type 'exit' to quit\n")

    while True:
        user_input = input("Enter calculation ")
                           

        if user_input.lower() == "exit":
            print("Goodbye!")
            break

        result = calculate(user_input)
        print("Result:", result, "\n")

if __name__ == "__main__":
    main()
