# Sorting Algorithms

## Merge Sort

- Consistent performance
- Great for linked lists (can be made in-place)
- Stable, maintains order of equal elements
- Uses extra space, not O(1)
- Overkill for small array
- Slower in practice than Quick Sort due to overhead

Time Complexity: O(n log n)
Space Complexity: O(n)
Stable: Yes

## Quick Sort

- Fast in practice, godo cache performance.
- Sorted input with bad pivot leads to O(n^2)

Time Complexity: O(n log n)
Space Complexity: O(log n)
Stable: No

## Bucket Sort

- Linear time when data is uniformly distributed
- Excellent for floating-point numbers in small range
- Performance depends heavily on input distribution
- Requires knowledge of input range
- Extra memory for buckets

Time Complexity: O(n + k), where k is the number of buckets
Space Complexity: O(n + k)

## Insertion Sort

- Efficient for small datasets or nearly sorted arrays
- In-place and stable
- Poor performance on large datasets O(n^2)

Time Complexity: O(n^2)
Space Complexity: O(1)
Stable: Yes
