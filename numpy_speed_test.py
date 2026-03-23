"""
NumPy Speed Test
Assignment Date: 20-02-2026
Description: Compare Python lists vs NumPy arrays with 1M numbers,
measure execution time, write 3 observations.
"""

import time
import numpy as np


def measure_time(func, *args):
    """Measure execution time of a function."""
    start = time.time()
    result = func(*args)
    end = time.time()
    return result, end - start


# ========================== OPERATIONS ==========================

def list_addition(lst1, lst2):
    """Add two Python lists element-wise."""
    return [a + b for a, b in zip(lst1, lst2)]


def numpy_addition(arr1, arr2):
    """Add two NumPy arrays element-wise."""
    return arr1 + arr2


def list_multiplication(lst, scalar):
    """Multiply each element in a Python list by a scalar."""
    return [x * scalar for x in lst]


def numpy_multiplication(arr, scalar):
    """Multiply each element in a NumPy array by a scalar."""
    return arr * scalar


def list_sum(lst):
    """Sum all elements in a Python list."""
    return sum(lst)


def numpy_sum(arr):
    """Sum all elements in a NumPy array."""
    return np.sum(arr)


def list_square(lst):
    """Square each element in a Python list."""
    return [x ** 2 for x in lst]


def numpy_square(arr):
    """Square each element in a NumPy array."""
    return arr ** 2


def list_mean(lst):
    """Calculate mean of a Python list."""
    return sum(lst) / len(lst)


def numpy_mean(arr):
    """Calculate mean of a NumPy array."""
    return np.mean(arr)


# ========================== MAIN ==========================

def main():
    SIZE = 1_000_000  # 1 Million numbers

    print("=" * 65)
    print("   ⚡  NumPy SPEED TEST: Python Lists vs NumPy Arrays  ⚡")
    print("=" * 65)
    print(f"\n   📊 Test Size: {SIZE:,} numbers\n")

    # Create data
    print("   Creating test data...")
    python_list1 = list(range(1, SIZE + 1))
    python_list2 = list(range(SIZE, 0, -1))
    numpy_array1 = np.arange(1, SIZE + 1)
    numpy_array2 = np.arange(SIZE, 0, -1)
    print("   ✅ Data created!\n")

    # Store results
    results = []

    # ─── Test 1: Element-wise Addition ───
    print("─" * 65)
    print("   TEST 1: Element-wise Addition")
    print("─" * 65)

    _, list_time = measure_time(list_addition, python_list1, python_list2)
    _, numpy_time = measure_time(numpy_addition, numpy_array1, numpy_array2)
    speedup = list_time / numpy_time

    print(f"   Python List : {list_time:.6f} seconds")
    print(f"   NumPy Array : {numpy_time:.6f} seconds")
    print(f"   ⚡ Speedup  : {speedup:.1f}x faster with NumPy")
    results.append(("Addition", list_time, numpy_time, speedup))

    # ─── Test 2: Scalar Multiplication ───
    print(f"\n{'─' * 65}")
    print("   TEST 2: Scalar Multiplication (×5)")
    print("─" * 65)

    _, list_time = measure_time(list_multiplication, python_list1, 5)
    _, numpy_time = measure_time(numpy_multiplication, numpy_array1, 5)
    speedup = list_time / numpy_time

    print(f"   Python List : {list_time:.6f} seconds")
    print(f"   NumPy Array : {numpy_time:.6f} seconds")
    print(f"   ⚡ Speedup  : {speedup:.1f}x faster with NumPy")
    results.append(("Multiplication", list_time, numpy_time, speedup))

    # ─── Test 3: Sum of Elements ───
    print(f"\n{'─' * 65}")
    print("   TEST 3: Sum of All Elements")
    print("─" * 65)

    _, list_time = measure_time(list_sum, python_list1)
    _, numpy_time = measure_time(numpy_sum, numpy_array1)
    speedup = list_time / numpy_time

    print(f"   Python List : {list_time:.6f} seconds")
    print(f"   NumPy Array : {numpy_time:.6f} seconds")
    print(f"   ⚡ Speedup  : {speedup:.1f}x faster with NumPy")
    results.append(("Sum", list_time, numpy_time, speedup))

    # ─── Test 4: Squaring Elements ───
    print(f"\n{'─' * 65}")
    print("   TEST 4: Squaring Each Element")
    print("─" * 65)

    _, list_time = measure_time(list_square, python_list1)
    _, numpy_time = measure_time(numpy_square, numpy_array1)
    speedup = list_time / numpy_time

    print(f"   Python List : {list_time:.6f} seconds")
    print(f"   NumPy Array : {numpy_time:.6f} seconds")
    print(f"   ⚡ Speedup  : {speedup:.1f}x faster with NumPy")
    results.append(("Squaring", list_time, numpy_time, speedup))

    # ─── Test 5: Mean Calculation ───
    print(f"\n{'─' * 65}")
    print("   TEST 5: Mean Calculation")
    print("─" * 65)

    _, list_time = measure_time(list_mean, python_list1)
    _, numpy_time = measure_time(numpy_mean, numpy_array1)
    speedup = list_time / numpy_time

    print(f"   Python List : {list_time:.6f} seconds")
    print(f"   NumPy Array : {numpy_time:.6f} seconds")
    print(f"   ⚡ Speedup  : {speedup:.1f}x faster with NumPy")
    results.append(("Mean", list_time, numpy_time, speedup))

    # ─── Summary ───
    print(f"\n{'=' * 65}")
    print("   📋 SUMMARY TABLE")
    print(f"{'=' * 65}")
    print(f"   {'Operation':<20} {'Python List':>14} {'NumPy Array':>14} {'Speedup':>10}")
    print(f"   {'─' * 58}")

    for op, lt, nt, sp in results:
        print(f"   {op:<20} {lt:>13.6f}s {nt:>13.6f}s {sp:>9.1f}x")

    avg_speedup = sum(r[3] for r in results) / len(results)
    print(f"   {'─' * 58}")
    print(f"   {'Average Speedup':<20} {'':>14} {'':>14} {avg_speedup:>9.1f}x")

    # ─── Observations ───
    print(f"\n{'=' * 65}")
    print("   📝 OBSERVATIONS")
    print(f"{'=' * 65}")
    print("""
   1. NumPy arrays are significantly faster than Python lists for
      numerical operations. This is because NumPy uses optimized C
      code under the hood, while Python lists use interpreted loops
      that are inherently slower.

   2. The speed difference is most pronounced in element-wise
      operations (addition, multiplication, squaring) because NumPy
      leverages vectorized operations that process entire arrays at
      once, avoiding the overhead of Python's for-loop and dynamic
      type checking.

   3. For large-scale data processing and scientific computing,
      NumPy is the clear winner. The memory efficiency is also
      better since NumPy arrays store homogeneous data types in
      contiguous memory blocks, while Python lists store references
      to individual objects scattered in memory.
    """)
    print("=" * 65)
    print("   ✅ Speed test complete!")


if __name__ == "__main__":
    main()
