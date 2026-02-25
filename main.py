import numpy as np


class DataAnalytics:

    def __init__(self):
        self.__array = None

    def __check(self):
        if self.__array is None:
            print("Please create array first!")
            return False
        return True

    def set_array(self, arr):
        self.__array = arr

    def get_array(self):
        return self.__array

    def add(self, arr2):
        return self.__array + arr2

    def subtract(self, arr2):
        return self.__array - arr2

    def multiply(self, arr2):
        return self.__array * arr2

    def divide(self, arr2):
        return self.__array / arr2

    def dot_product(self, arr2):
        return np.dot(self.__array, arr2)

    def matrix_multiply(self, arr2):
        return np.matmul(self.__array, arr2)

    def combine(self, arr2):
        return np.vstack((self.__array, arr2))

    def split(self, parts):
        return np.array_split(self.__array, parts)

    def search(self, value):
        return np.where(self.__array == value)

    def sort_asc(self):
        return np.sort(self.__array, axis=None)

    def sort_desc(self):
        return np.sort(self.__array, axis=None)[::-1]

    def filter_greater(self, value):
        return self.__array[self.__array > value]

    def total_sum(self):
        return np.sum(self.__array)

    def mean(self):
        return np.mean(self.__array)

    def median(self):
        return np.median(self.__array)

    def std(self):
        return np.std(self.__array)

    def variance(self):
        return np.var(self.__array)

    def minimum(self):
        return np.min(self.__array)

    def maximum(self):
        return np.max(self.__array)

    def percentile(self, p):
        return np.percentile(self.__array, p)

    def correlation(self, arr2):
        return np.corrcoef(self.__array.flatten(), arr2.flatten())


def create_array_ui(obj):
    print("\n1. 1D")
    print("2. 2D")
    print("3. 3D")

    ch = int(input("Enter choice: "))

    match ch:
        case 1:
            data = list(map(int, input("Enter elements: ").split()))
            arr = np.array(data)
        case 2:
            r = int(input("Rows: "))
            c = int(input("Columns: "))
            data = list(map(int, input("Enter elements: ").split()))
            arr = np.array(data).reshape(r, c)
        case 3:
            x = int(input("Depth: "))
            y = int(input("Rows: "))
            z = int(input("Columns: "))
            data = list(map(int, input("Enter elements: ").split()))
            arr = np.array(data).reshape(x, y, z)
        case _:
            print("Invalid choice")
            return

    obj.set_array(arr)
    print("Array Created:")
    print(arr)


def main():

    obj = DataAnalytics()

    while True:

        print("\n===== NumPy Analyzer =====")
        print("1. Create Array")
        print("2. Mathematical Operations")
        print("3. Combine / Split")
        print("4. Search / Sort / Filter")
        print("5. Aggregates & Statistics")
        print("6. Exit")

        choice = int(input("Enter choice: "))

        match choice:

            case 1:
                create_array_ui(obj)

            case 2:
                if obj.get_array() is None:
                    print("Create array first!")
                    continue

                print("1.Add 2.Sub 3.Mul 4.Div 5.Dot 6.MatrixMul")
                op = int(input("Enter choice: "))
                data = list(map(int, input("Enter second array elements: ").split()))
                arr2 = np.array(data).reshape(obj.get_array().shape)

                match op:
                    case 1: print(obj.add(arr2))
                    case 2: print(obj.subtract(arr2))
                    case 3: print(obj.multiply(arr2))
                    case 4: print(obj.divide(arr2))
                    case 5: print(obj.dot_product(arr2))
                    case 6: print(obj.matrix_multiply(arr2))
                    case _: print("Invalid")

            case 3:
                if obj.get_array() is None:
                    print("Create array first!")
                    continue

                print("1.Combine 2.Split")
                op = int(input("Enter choice: "))

                match op:
                    case 1:
                        data = list(map(int, input("Enter second array elements: ").split()))
                        arr2 = np.array(data).reshape(obj.get_array().shape)
                        print(obj.combine(arr2))
                    case 2:
                        parts = int(input("Number of splits: "))
                        for part in obj.split(parts):
                            print(part)
                    case _:
                        print("Invalid")

            case 4:
                if obj.get_array() is None:
                    print("Create array first!")
                    continue

                print("1.Search 2.SortAsc 3.SortDesc 4.Filter")
                op = int(input("Enter choice: "))

                match op:
                    case 1:
                        val = int(input("Value: "))
                        print(obj.search(val))
                    case 2:
                        print(obj.sort_asc())
                    case 3:
                        print(obj.sort_desc())
                    case 4:
                        val = int(input("Value: "))
                        print(obj.filter_greater(val))
                    case _:
                        print("Invalid")

            case 5:
                if obj.get_array() is None:
                    print("Create array first!")
                    continue

                print("1.Sum 2.Mean 3.Median 4.Std 5.Var 6.Min 7.Max 8.Percentile 9.Correlation")
                op = int(input("Enter choice: "))

                match op:
                    case 1: print(obj.total_sum())
                    case 2: print(obj.mean())
                    case 3: print(obj.median())
                    case 4: print(obj.std())
                    case 5: print(obj.variance())
                    case 6: print(obj.minimum())
                    case 7: print(obj.maximum())
                    case 8:
                        p = int(input("Enter percentile: "))
                        print(obj.percentile(p))
                    case 9:
                        data = list(map(int, input("Enter second array elements: ").split()))
                        arr2 = np.array(data).reshape(obj.get_array().shape)
                        print(obj.correlation(arr2))
                    case _:
                        print("Invalid")

            case 6:
                print("Thank you for using NumPy Analyzer! Goodbye!")
                break

            case _:
                print("Invalid choice")


if __name__ == "__main__":
    main()