def selectionsort(arr, n):

    # Selection Sort Logic
    for i in range(n - 1):
        min_index = i

        for j in range(i + 1, n):
            if arr[j] < arr[min_index]:
                min_index = j

        # Swap elements
        arr[i], arr[min_index] = arr[min_index], arr[i]

    # Print Ascending Order
    print("\nSORTED ARRAY IN ASCENDING ORDER \n")
    for i in arr:
        print(i, end=" ")

    # Print Descending Order
    print("\n\nSORTED ARRAY IN DESCENDING ORDER \n")
    for i in range(n - 1, -1, -1):
        print(arr[i], end=" ")


# Input array size
n = int(input("Enter The Size Of Array \n"))

# Input array elements
arr = []
print("Enter The Element Of Array ")
for i in range(n):
    arr.append(int(input()))

# Call function
selectionsort(arr, n)
