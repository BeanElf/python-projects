"""Linear search and binary search, with a step counter to compare them.

Linear search checks every item in turn: O(n), works on any list.
Binary search halves the search range each step: O(log n), but the list
must already be sorted.
"""


def linear_search(items, target):
    """Return (index, comparisons). Index is -1 if target is missing."""
    for i, value in enumerate(items):
        if value == target:
            return i, i + 1
    return -1, len(items)


def binary_search(items, target):
    """Return (index, comparisons) for a sorted list. Index is -1 if missing."""
    low, high = 0, len(items) - 1
    comparisons = 0
    while low <= high:
        mid = (low + high) // 2
        comparisons += 1
        if items[mid] == target:
            return mid, comparisons
        if items[mid] < target:
            low = mid + 1   # target must be in the right half
        else:
            high = mid - 1  # target must be in the left half
    return -1, comparisons


if __name__ == "__main__":
    data = list(range(1, 1_000_001))
    target = int(input("Search 1 to 1,000,000 for: "))
    for name, search in [("Linear", linear_search), ("Binary", binary_search)]:
        index, steps = search(data, target)
        where = f"found at index {index}" if index != -1 else "not found"
        print(f"{name} search: {where} after {steps:,} comparisons")
