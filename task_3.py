import random
import timeit


def insertion_sort(arr):
    for i in range(1, len(arr)):
        current_value = arr[i]
        position = i - 1

        while position >= 0 and arr[position] > current_value:
            arr[position + 1] = arr[position]
            position -= 1

        arr[position + 1] = current_value

    return arr


def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    middle = len(arr) // 2
    left_part = merge_sort(arr[:middle])
    right_part = merge_sort(arr[middle:])

    return merge(left_part, right_part)


def merge(left, right):
    result = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result


def check_sorting_algorithms(data, data_name):
    print(f"\nНабір даних: {data_name}")
    print(f"Кількість елементів: {len(data)}")

    insertion_time = timeit.timeit(
        lambda: insertion_sort(data.copy()),
        number=5
    )

    merge_time = timeit.timeit(
        lambda: merge_sort(data.copy()),
        number=5
    )

    timsort_time = timeit.timeit(
        lambda: sorted(data.copy()),
        number=5
    )

    print(f"Insertion sort: {insertion_time:.6f} секунд")
    print(f"Merge sort:     {merge_time:.6f} секунд")
    print(f"Timsort:        {timsort_time:.6f} секунд")


def main():
    random_data = [random.randint(0, 10000) for _ in range(1000)]
    sorted_data = list(range(1000))
    reversed_data = list(range(1000, 0, -1))

    check_sorting_algorithms(random_data, "випадкові числа")
    check_sorting_algorithms(sorted_data, "вже відсортований список")
    check_sorting_algorithms(reversed_data, "список у зворотному порядку")


if __name__ == "__main__":
    main()