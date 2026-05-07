import random
import timeit


def insertion_sort(arr):
    copied_arr = arr.copy()

    for i in range(1, len(copied_arr)):
        key = copied_arr[i]
        j = i - 1

        while j >= 0 and copied_arr[j] > key:
            copied_arr[j + 1] = copied_arr[j]
            j = j - 1

        copied_arr[j + 1] = key

    return copied_arr


def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    middle = len(arr) // 2
    left = merge_sort(arr[:middle])
    right = merge_sort(arr[middle:])

    return merge(left, right)


def merge(left, right):
    result = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i = i + 1
        else:
            result.append(right[j])
            j = j + 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result


def create_data(size):
    random_data = [random.randint(1, 10000) for _ in range(size)]
    sorted_data = sorted(random_data)
    reversed_data = sorted(random_data, reverse=True)

    return {
        "random": random_data,
        "sorted": sorted_data,
        "reversed": reversed_data,
    }


def measure_time(function, data):
    # number=1, щоб insertion sort не виконувався дуже довго
    time = timeit.timeit(lambda: function(data), number=1)
    return round(time, 6)


def main():
    random.seed(42)

    sizes = [100, 1000, 5000]

    print("| Size | Data type | Insertion sort | Merge sort | Timsort sorted() |")
    print("|------|-----------|----------------|------------|------------------|")

    for size in sizes:
        datasets = create_data(size)

        for data_type, data in datasets.items():
            insertion_time = measure_time(insertion_sort, data)
            merge_time = measure_time(merge_sort, data)
            timsort_time = measure_time(sorted, data)

            print(
                f"| {size} | {data_type} | {insertion_time} | "
                f"{merge_time} | {timsort_time} |"
            )


if __name__ == "__main__":
    main()
