print("Hello, World!")

count = 0
for number in range(10):
    if number % 2 == 0:
        count += 1
        print(f"{number} is even.")
print(f"Total even numbers: {count}")

#FizzBuzz implementation
def fizzbuzz(input):
    if input % 3 == 0 and input % 5 == 0:
        return "FizzBuzz"
    if input % 3 == 0:
        return "Fizz"
    if input % 5 == 0:
        return "Buzz"
    return input
print(fizzbuzz(15))  # Output: FizzBuzz