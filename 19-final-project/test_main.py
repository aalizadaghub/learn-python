def load(path):
    try:
        with open(path, encoding="utf-8") as file:
            result = []
            for line in file:
                if line.strip():
                    result.append(int(line.strip()))
            return result
    except FileNotFoundError:
        return []


def save(path, expenses):
    with open(path, "w", encoding="utf-8") as file:
        for amount in expenses:
            file.write(f"{amount}\n")


def amount(text):
    try:
        n = int(text)
        if n > 0:
            return n
    except ValueError:
        pass
    return None


def total(expenses):
    return sum(expenses)


def main():
    path = "expenses.txt"
    try:
        expenses = load(path)
        for n in expenses:
            if n <= 0:
                raise ValueError("Invalid amount in the file")
    except (ValueError, OSError):
        print("Cannot read the data")
        return
    while True:
        choice = input("1 add, 2 total, 0 exit: ")
        if choice == "1":
            result = amount(input("Cents: "))
            if result is None:
                print("Invalid amount")
            else:
                new_list = expenses + [result]
                try:
                    save(path, new_list)
                except OSError:
                    print("Cannot save the data")
                    return
                expenses = new_list
        elif choice == "2":
            print(total(expenses))
        elif choice == "0":
            break
        else:
            print("Unknown option")


if __name__ == "__main__":
    main()