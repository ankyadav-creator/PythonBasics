# Python loop logic examples

def print_numbers():
    for i in range(1, 6):
        print("for loop:", i)

def sum_even_numbers(limit):
    total = 0
    i = 0
    while i <= limit:
        if i % 2 == 0:
            total += i
        i += 1
    return total

def main():
    numbers = [10, 20, 30, 40, 50]
    for num in numbers:
        print("list item:", num)

    print_numbers()

    print("sum of even numbers up to 10:", sum_even_numbers(10))

if __name__ == "__main__":
    main()
