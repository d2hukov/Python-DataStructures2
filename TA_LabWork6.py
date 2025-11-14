# Task 1

def find_even_sum_pairs(numbers):
    try:
        if not isinstance(numbers, list):
            raise TypeError("Вхідні дані повинні бути списком.")
        
        for element in numbers:
            if not isinstance(element, (int, float)):
                raise ValueError("Усі елементи списку повинні бути числами.")

        result_pairs = []
        for i in numbers:
            for j in numbers:
                if (i + j) % 2 == 0:
                    result_pairs.append((i, j))

        comprehension_result = [
            (i, j)
            for i in numbers
            for j in numbers
            if (i + j) % 2 == 0
        ]

        return comprehension_result

    except (TypeError, ValueError) as error:
        print(f"Помилка: {error}")
        return []


# result = find_even_sum_pairs([1, 2, 3])
# print(result)

# result = find_even_sum_pairs([10, "a"])
# print(result)


# Task 2

def recursive_sum(numbers):
    try:

        if not isinstance(numbers, list):
            raise TypeError("Вхідні дані повинні бути списком.")

        for element in numbers:
            if not isinstance(element, (int, float)):
                raise ValueError("Список повинен містити лише числа.")

        if len(numbers) == 0:
            return 0

        return numbers[0] + recursive_sum(numbers[1:])

    except (TypeError, ValueError) as error:
        print(f"Помилка: {error}")

        return None

# result = recursive_sum([1, 2, 3, 4])
# print(result)

# result = recursive_sum([])
# print(result)

# Task 3
class CustomStopIterator:
    def __init__(self, data):
        if not hasattr(data, "__iter__"):
            raise TypeError("Об'єкт не є ітерованим.")
        self.data = data
        self.index = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.index >= len(self.data):
            raise StopIteration

        element = self.data[self.index]
        self.index += 1

        if element == "STOP":
            raise StopIteration

        return element

# it = CustomStopIterator(["a", "b", "STOP", "c"])
# for elem in it:
#     print(elem)

# it = CustomStopIterator("HELLOWORLD")
# for elem in it:
#     print(elem)

# matrix = [[1, 2], ["STOP", 4]]
# it = CustomStopIterator(matrix)
# for row in it:
#     print(row)

# Task 4

def even_number_generator(start, end):
    try:
        if not isinstance(start, int) or not isinstance(end, int):
            raise TypeError("Початок і кінець діапазону повинні бути цілими числами.")
        if start > end:
            raise ValueError("Початкове значення має бути меншим або рівним кінцевому.")

        for number in range(start, end + 1):
            if number % 2 == 0:
                yield number

    except (TypeError, ValueError) as error:
        print(f"Помилка: {error}")

        return

# for num in even_number_generator(1, 10):
#     print(num)

# for num in even_number_generator("a", 10):
#     print(num)

