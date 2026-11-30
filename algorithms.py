"""
algorithms.py - Sort & Search Lab (CISC 121 project)

The searching algorithms from Lecture 10 and the sorting algorithms from
Lectures 11 and 13, written the same way as the lecture code.

The lecture notebooks PRINT a trace while they run (for example
"low=0, high=8 -> mid=4 ..."). Here, instead of printing, every algorithm
RECORDS each step in a list called `steps`. Each step is a dictionary that
holds a copy of the list at that moment plus a message explaining what
happened. The app then replays the steps one at a time.
"""


# ------------------------------------------------------------
# Recording one step
# ------------------------------------------------------------
def make_step(arr, kind, message, counts, focus=None, active=None,
              sorted_part=None, pointers=None, checkpoint=None):
    """Return a dictionary describing one step of an algorithm."""
    if focus is None:
        focus = []
    if sorted_part is None:
        sorted_part = []
    if pointers is None:
        pointers = {}
    step = {
        "list": arr[:],                 # a copy (slice), so later changes don't affect this step
        "kind": kind,                   # "start", "compare", "swap", "shift", "found", "done", ...
        "message": message,             # plain-English explanation of the step
        "focus": focus,                 # indexes to highlight
        "active": active,               # (low, high) part being worked on, or None
        "sorted": sorted_part,          # indexes already in the sorted part
        "pointers": pointers,           # labels under the bars, e.g. {"low": 0, "mid": 3}
        "comparisons": counts["comparisons"],
        "moves": counts["moves"],
        "checkpoint": checkpoint,       # a Predict-mode question about this step, or None
    }
    return step


def new_counts():
    """Counters for the number of comparisons and moves (swaps/shifts/writes)."""
    return {"comparisons": 0, "moves": 0}


def is_sorted(arr):
    """Ascending order: a[i] <= a[i+1] for every index i < n-1 (Lecture 11)."""
    for i in range(len(arr) - 1):
        if arr[i] > arr[i + 1]:
            return False
    return True


def all_indexes(arr):
    return list(range(len(arr)))


# ============================================================
# SEARCHING (Lecture 10)
# ============================================================
def linear_search_steps(arr, target):
    """Linear search: check each element in sequence until the target is found."""
    steps = []
    counts = new_counts()
    steps.append(make_step(arr, "start",
                           f"Linear search for {target}. Start at index 0 and compare each "
                           f"element with the target. The list does not need to be sorted.",
                           counts))
    for i in range(len(arr)):
        counts["comparisons"] += 1
        question = {"question": "Which index does linear search check next?",
                    "answer": i, "type": "index"}
        if arr[i] == target:
            steps.append(make_step(arr, "found",
                                   f"i = {i}: arr[{i}] = {arr[i]} == {target} -> FOUND. Return {i}.",
                                   counts, focus=[i], pointers={"i": i}, checkpoint=question))
            return steps
        steps.append(make_step(arr, "compare",
                               f"i = {i}: arr[{i}] = {arr[i]} != {target} -> move to the next element.",
                               counts, focus=[i], pointers={"i": i}, checkpoint=question))
    steps.append(make_step(arr, "not found",
                           f"Reached the end of the list without finding {target} -> return -1.",
                           counts,
                           checkpoint={"question": "The whole list has been checked. "
                                                   "What does linear search return?",
                                       "answer": -1, "type": "index"}))
    return steps


def binary_search_steps(arr, target):
    """Binary search: repeatedly halve the search interval of a SORTED list."""
    steps = []
    counts = new_counts()
    if not is_sorted(arr):
        steps.append(make_step(arr, "start", f"Binary search for {target}.", counts))
        steps.append(make_step(arr, "error",
                               "Binary search needs a SORTED list (Lecture 10 precondition). "
                               "This list is not sorted, so the halving logic would give wrong "
                               "answers. Sort it first, or use Linear Search.",
                               counts))
        return steps

    low = 0
    high = len(arr) - 1
    steps.append(make_step(arr, "start",
                           f"Binary search for {target}. Start with the whole sorted list: "
                           f"low = 0, high = {high}.",
                           counts, active=(low, high), pointers={"low": low, "high": high}))
    while low <= high:
        mid = (low + high) // 2
        counts["comparisons"] += 1
        question = {"question": f"low = {low}, high = {high}. Which index (mid) does "
                                f"binary search check next?",
                    "answer": mid, "type": "index"}
        where = {"low": low, "mid": mid, "high": high}
        if arr[mid] == target:
            steps.append(make_step(arr, "found",
                                   f"mid = ({low} + {high}) // 2 = {mid}. arr[{mid}] = {arr[mid]} "
                                   f"== {target} -> FOUND. Return {mid}.",
                                   counts, focus=[mid], active=(low, high), pointers=where,
                                   checkpoint=question))
            return steps
        elif arr[mid] < target:
            steps.append(make_step(arr, "compare",
                                   f"mid = ({low} + {high}) // 2 = {mid}. arr[{mid}] = {arr[mid]} "
                                   f"< {target} -> search the RIGHT half: low = {mid + 1}.",
                                   counts, focus=[mid], active=(low, high), pointers=where,
                                   checkpoint=question))
            low = mid + 1
        else:
            steps.append(make_step(arr, "compare",
                                   f"mid = ({low} + {high}) // 2 = {mid}. arr[{mid}] = {arr[mid]} "
                                   f"> {target} -> search the LEFT half: high = {mid - 1}.",
                                   counts, focus=[mid], active=(low, high), pointers=where,
                                   checkpoint=question))
            high = mid - 1
    steps.append(make_step(arr, "not found",
                           f"low = {low} > high = {high} -> the search interval is empty. "
                           f"{target} is not in the list -> return -1.",
                           counts,
                           checkpoint={"question": f"low = {low} and high = {high}. "
                                                   f"What does binary search return?",
                                       "answer": -1, "type": "index"}))
    return steps


def interpolation_search_steps(arr, target):
    """Interpolation search: estimate the target's position from its value (Lecture 10)."""
    steps = []
    counts = new_counts()
    if not is_sorted(arr):
        steps.append(make_step(arr, "start", f"Interpolation search for {target}.", counts))
        steps.append(make_step(arr, "error",
                               "Interpolation search is an improved binary search, so it also "
                               "needs a SORTED list. Sort it first, or use Linear Search.",
                               counts))
        return steps

    low = 0
    high = len(arr) - 1
    steps.append(make_step(arr, "start",
                           f"Interpolation search for {target}. It works best when the values "
                           f"are evenly spread (uniform). low = 0, high = {high}.",
                           counts, active=(low, high), pointers={"low": low, "high": high}))
    while low <= high and arr[low] <= target <= arr[high]:
        if arr[low] == arr[high]:
            counts["comparisons"] += 1
            if arr[low] == target:
                steps.append(make_step(arr, "found",
                                       f"arr[low] == arr[high] = {arr[low]} == {target} "
                                       f"-> FOUND. Return {low}.",
                                       counts, focus=[low], active=(low, high),
                                       pointers={"low": low, "high": high}))
                return steps
            break
        pos = low + ((target - arr[low]) * (high - low)) // (arr[high] - arr[low])
        counts["comparisons"] += 1
        question = {"question": f"low = {low}, high = {high}. Which index (pos) does the "
                                f"interpolation formula pick next?",
                    "answer": pos, "type": "index"}
        formula = (f"pos = {low} + ({target} - {arr[low]}) * ({high} - {low}) // "
                   f"({arr[high]} - {arr[low]}) = {pos}.")
        where = {"low": low, "pos": pos, "high": high}
        if arr[pos] == target:
            steps.append(make_step(arr, "found",
                                   f"{formula} arr[{pos}] = {arr[pos]} == {target} -> FOUND. "
                                   f"Return {pos}.",
                                   counts, focus=[pos], active=(low, high), pointers=where,
                                   checkpoint=question))
            return steps
        elif arr[pos] < target:
            steps.append(make_step(arr, "compare",
                                   f"{formula} arr[{pos}] = {arr[pos]} < {target} -> search "
                                   f"the right part: low = {pos + 1}.",
                                   counts, focus=[pos], active=(low, high), pointers=where,
                                   checkpoint=question))
            low = pos + 1
        else:
            steps.append(make_step(arr, "compare",
                                   f"{formula} arr[{pos}] = {arr[pos]} > {target} -> search "
                                   f"the left part: high = {pos - 1}.",
                                   counts, focus=[pos], active=(low, high), pointers=where,
                                   checkpoint=question))
            high = pos - 1

    if low <= high:
        reason = (f"{target} is outside arr[low]..arr[high] = {arr[low]}..{arr[high]}, "
                  f"so it cannot be in this part")
    else:
        reason = f"low = {low} > high = {high}, so the search interval is empty"
    steps.append(make_step(arr, "not found",
                           f"{reason} -> return -1.",
                           counts,
                           checkpoint={"question": "The loop is about to stop. What does "
                                                   "interpolation search return?",
                                       "answer": -1, "type": "index"}))
    return steps


# ============================================================
# QUADRATIC SORTS (Lecture 11) - all in-place
# ============================================================
def bubble_sort_steps(arr):
    """Bubble sort: repeated passes swap out-of-order neighbours until no swaps."""
    a = arr[:]
    steps = []
    counts = new_counts()
    steps.append(make_step(a, "start",
                           "Bubble sort: compare neighbours a[i-1] and a[i]; swap if they are "
                           "out of order. The largest value 'bubbles' to the right end each pass.",
                           counts))
    if len(a) <= 1:
        steps.append(make_step(a, "done", "0 or 1 element -> already (trivially) sorted.",
                               counts, sorted_part=all_indexes(a)))
        return steps

    n = len(a)
    swapped = True
    pass_number = 0
    while swapped:
        swapped = False
        pass_number += 1
        done = list(range(n, len(a)))
        for i in range(1, n):
            counts["comparisons"] += 1
            left = a[i - 1]
            right = a[i]
            if a[i - 1] > a[i]:
                a[i - 1], a[i] = a[i], a[i - 1]  # Swap
                counts["moves"] += 1
                swapped = True
                steps.append(make_step(a, "swap",
                                       f"Pass {pass_number}, i = {i}: {left} > {right} -> swap them.",
                                       counts, focus=[i - 1, i], active=(0, n - 1),
                                       sorted_part=done, pointers={"i-1": i - 1, "i": i}))
            else:
                steps.append(make_step(a, "compare",
                                       f"Pass {pass_number}, i = {i}: {left} <= {right} -> "
                                       f"in order, no swap.",
                                       counts, focus=[i - 1, i], active=(0, n - 1),
                                       sorted_part=done, pointers={"i-1": i - 1, "i": i}))
        n -= 1  # Unsorted part shortened by one element
        if swapped:
            message = (f"End of pass {pass_number}: the largest unsorted value is now in place "
                       f"at index {n}. n -= 1 -> the next pass skips the sorted right end.")
            done = list(range(n, len(a)))
        else:
            message = (f"End of pass {pass_number}: no swaps this pass -> swapped stays False "
                       f"-> the list is sorted.")
            done = all_indexes(a)
        steps.append(make_step(a, "pass", message, counts, sorted_part=done,
                               checkpoint={"question": f"Bubble Sort, pass {pass_number}: type "
                                                       f"the whole list as it will be at the "
                                                       f"END of this pass.",
                                           "answer": a[:], "type": "list"}))
    steps.append(make_step(a, "done", f"Sorted in {pass_number} passes.", counts,
                           sorted_part=all_indexes(a)))
    return steps


def insertion_sort_steps(arr):
    """Insertion sort: take each value in turn, scan backwards, insert where it belongs."""
    a = arr[:]
    steps = []
    counts = new_counts()
    steps.append(make_step(a, "start",
                           "Insertion sort: take each value x in turn (from i = 1), scan "
                           "backwards through the sorted part, shift bigger values right, "
                           "then insert x.",
                           counts, sorted_part=[0]))
    if len(a) <= 1:
        steps.append(make_step(a, "done", "0 or 1 element -> already (trivially) sorted.",
                               counts, sorted_part=all_indexes(a)))
        return steps

    n = len(a)
    for i in range(1, n):  # note that i == 1 initially
        x = a[i]  # x is the value to insert
        j = i - 1
        steps.append(make_step(a, "pick",
                               f"i = {i}: take x = a[{i}] = {x}. Scan left from j = {j}.",
                               counts, focus=[i], sorted_part=list(range(0, i)),
                               pointers={"i": i, "j": j}))
        while j >= 0:
            counts["comparisons"] += 1
            if x < a[j]:
                a[j + 1] = a[j]
                counts["moves"] += 1
                steps.append(make_step(a, "shift",
                                       f"x = {x} < a[{j}] = {a[j]} -> shift {a[j]} right to "
                                       f"index {j + 1}. j -= 1.",
                                       counts, focus=[j, j + 1], sorted_part=list(range(0, i + 1)),
                                       pointers={"i": i, "j": j}))
                j -= 1
            else:
                steps.append(make_step(a, "compare",
                                       f"x = {x} is not < a[{j}] = {a[j]} -> stop scanning.",
                                       counts, focus=[j], sorted_part=list(range(0, i + 1)),
                                       pointers={"i": i, "j": j}))
                break
        a[j + 1] = x  # do the insertion
        steps.append(make_step(a, "insert",
                               f"Insert x = {x} at index {j + 1}. Indexes 0..{i} are now sorted.",
                               counts, focus=[j + 1], sorted_part=list(range(0, i + 1)),
                               pointers={"i": i},
                               checkpoint={"question": f"Insertion Sort, i = {i} (x = {x}): type "
                                                       f"the whole list after x is inserted.",
                                           "answer": a[:], "type": "list"}))
    steps.append(make_step(a, "done", "i reached n -> the outer loop ends. Sorted!", counts,
                           sorted_part=all_indexes(a)))
    return steps


def selection_sort_steps(arr):
    """Selection sort: find the minimum of the unsorted part, swap it into place."""
    a = arr[:]
    steps = []
    counts = new_counts()
    steps.append(make_step(a, "start",
                           "Selection sort: find the minimum of the unsorted part and swap it "
                           "to the front. The sorted part grows at the left end.",
                           counts))
    if len(a) <= 1:
        steps.append(make_step(a, "done", "0 or 1 element -> already (trivially) sorted.",
                               counts, sorted_part=all_indexes(a)))
        return steps

    n = len(a)
    i = 0
    while i < n - 1:
        min_index = i  # called `min` in the lecture code: the index of the minimum value
        j = i + 1
        steps.append(make_step(a, "pick",
                               f"i = {i}: assume a[{i}] = {a[i]} is the minimum (min = {i}).",
                               counts, focus=[i], active=(i, n - 1),
                               sorted_part=list(range(0, i)), pointers={"i": i, "min": i}))
        while j < n:
            counts["comparisons"] += 1
            if a[j] < a[min_index]:
                min_index = j
                steps.append(make_step(a, "compare",
                                       f"a[{j}] = {a[j]} is smaller -> new minimum, min = {j}.",
                                       counts, focus=[j], active=(i, n - 1),
                                       sorted_part=list(range(0, i)),
                                       pointers={"i": i, "j": j, "min": min_index}))
            else:
                steps.append(make_step(a, "compare",
                                       f"a[{j}] = {a[j]} is not smaller than the minimum "
                                       f"{a[min_index]}.",
                                       counts, focus=[j], active=(i, n - 1),
                                       sorted_part=list(range(0, i)),
                                       pointers={"i": i, "j": j, "min": min_index}))
            j += 1
        if min_index != i:  # If min has changed, a swap is needed
            old = a[i]
            a[i], a[min_index] = a[min_index], a[i]  # Swap
            counts["moves"] += 1
            message = (f"Minimum is {a[i]} at index {min_index} -> swap a[{i}] and "
                       f"a[{min_index}] ({old} <-> {a[i]}).")
            kind = "swap"
            focus = [i, min_index]
        else:
            message = f"Minimum {a[i]} is already at index {i} -> no swap (min == i)."
            kind = "compare"
            focus = [i]
        steps.append(make_step(a, kind, message, counts, focus=focus,
                               sorted_part=list(range(0, i + 1)),
                               pointers={"i": i, "min": min_index},
                               checkpoint={"question": f"Selection Sort, i = {i}: type the "
                                                       f"whole list after this pass's swap.",
                                           "answer": a[:], "type": "list"}))
        i += 1
    steps.append(make_step(a, "done", f"i = {n - 1} = n-1 -> the outer loop ends. Sorted!",
                           counts, sorted_part=all_indexes(a)))
    return steps


# ============================================================
# RECURSIVE SORTS (Lecture 13)
# ============================================================
def merge_sort_steps(arr):
    """Merge sort: divide the list into halves, sort each half, merge them."""
    view = arr[:]   # the list as shown on screen; merged parts are written back into it
    steps = []
    counts = new_counts()
    steps.append(make_step(view, "start",
                           "Merge sort: divide the list in half until each part has 0 or 1 "
                           "element (base case), then merge the sorted halves back together.",
                           counts))
    merge_sort_record(view[:], 0, view, steps, counts)
    steps.append(make_step(view, "done", "All halves merged. Sorted!", counts,
                           sorted_part=all_indexes(view)))
    return steps


def merge_sort_record(a, start, view, steps, counts):
    """Recursive merge sort of `a`, which sits at index `start` of the full list `view`."""
    # Base case
    if len(a) <= 1:
        return a
    # Divide
    mid = len(a) // 2
    left = a[:mid]
    right = a[mid:]
    steps.append(make_step(view, "divide",
                           f"Divide: {a} -> {left} | {right} (mid = {len(a)} // 2 = {mid}).",
                           counts, active=(start, start + len(a) - 1)))
    # Recursive calls
    left = merge_sort_record(left, start, view, steps, counts)
    right = merge_sort_record(right, start + mid, view, steps, counts)
    # Merge
    return merge_record(left, right, start, view, steps, counts)


def merge_record(left, right, start, view, steps, counts):
    """Merge two sorted lists: repeatedly pick the smaller front element."""
    result = []
    i = 0
    j = 0
    end = start + len(left) + len(right) - 1
    while i < len(left) and j < len(right):
        counts["comparisons"] += 1
        left_pos = start + i
        right_pos = start + len(left) + j
        if left[i] <= right[j]:      # <= keeps equal values in order (stable)
            picked = left[i]
            i += 1
        else:
            picked = right[j]
            j += 1
        result.append(picked)
        steps.append(make_step(view, "compare",
                               f"Merge: compare {view[left_pos]} vs {view[right_pos]} -> pick "
                               f"{picked}. Result so far: {result}",
                               counts, focus=[left_pos, right_pos], active=(start, end)))
    # Add all remaining elements from the other list
    leftovers = left[i:] + right[j:]
    while i < len(left):
        result.append(left[i])
        i += 1
    while j < len(right):
        result.append(right[j])
        j += 1
    # Write the merged result back into the list on screen
    for k in range(len(result)):
        view[start + k] = result[k]
        counts["moves"] += 1
    if leftovers:
        extra = f" One list ran out, so {leftovers} were added to the end."
    else:
        extra = ""
    steps.append(make_step(view, "merge",
                           f"Merged {left} + {right} -> {result}.{extra}",
                           counts, focus=list(range(start, end + 1)), active=(start, end),
                           checkpoint={"question": f"Merge Sort: type the merged list you get "
                                                   f"from {left} and {right}.",
                                       "answer": result[:], "type": "list"}))
    return result


def quick_sort_steps(arr):
    """Quick sort: partition around a pivot (the last element), then sort each side."""
    a = arr[:]
    steps = []
    counts = new_counts()
    placed = []   # indexes whose pivot is already in its final position
    steps.append(make_step(a, "start",
                           "Quick sort (pivot = last element): move smaller values left of "
                           "the pivot and larger values right, then quick sort each side. "
                           "low and high mark which part of the same list is being sorted.",
                           counts))
    quick_sort_record(a, 0, len(a) - 1, steps, counts, placed)
    steps.append(make_step(a, "done", "Every part has 0 or 1 element. Sorted!", counts,
                           sorted_part=all_indexes(a)))
    return steps


def quick_sort_record(a, low, high, steps, counts, placed):
    if low < high:
        p = partition_record(a, low, high, steps, counts, placed)
        quick_sort_record(a, low, p - 1, steps, counts, placed)   # left part
        quick_sort_record(a, p + 1, high, steps, counts, placed)  # right part
    elif low == high:
        placed.append(low)
        steps.append(make_step(a, "base",
                               f"quick_sort(a, {low}, {high}): 1 element -> base case, "
                               f"already in place.",
                               counts, focus=[low], active=(low, high),
                               sorted_part=placed[:], pointers={"low": low, "high": high}))


def partition_record(a, low, high, steps, counts, placed):
    """Partition a[low..high] around the pivot a[high]; return the pivot's final index."""
    pivot = a[high]
    steps.append(make_step(a, "pivot",
                           f"quick_sort(a, {low}, {high}): pivot = last element = {pivot}.",
                           counts, focus=[high], active=(low, high), sorted_part=placed[:],
                           pointers={"low": low, "high": high}))
    i = low - 1   # end of the 'smaller than pivot' side
    for j in range(low, high):
        counts["comparisons"] += 1
        if a[j] <= pivot:
            i += 1
            if i != j:
                small = a[j]
                big = a[i]
                a[i], a[j] = a[j], a[i]
                counts["moves"] += 1
                steps.append(make_step(a, "swap",
                                       f"{small} <= pivot {pivot} -> swap it to the left side "
                                       f"(swap {big} and {small}).",
                                       counts, focus=[i, j], active=(low, high),
                                       sorted_part=placed[:], pointers={"i": i, "j": j}))
            else:
                steps.append(make_step(a, "compare",
                                       f"{a[j]} <= pivot {pivot} -> it is already on the left side.",
                                       counts, focus=[j], active=(low, high),
                                       sorted_part=placed[:], pointers={"i": i, "j": j}))
        else:
            steps.append(make_step(a, "compare",
                                   f"{a[j]} > pivot {pivot} -> it stays on the right side.",
                                   counts, focus=[j], active=(low, high),
                                   sorted_part=placed[:], pointers={"i": i, "j": j}))
    # Place the pivot between the two sides
    p = i + 1
    if p != high:
        a[p], a[high] = a[high], a[p]
        counts["moves"] += 1
    placed.append(p)
    steps.append(make_step(a, "pivot placed",
                           f"Pivot {pivot} goes to index {p}: its final sorted position. "
                           f"Left part {a[low:p]}, right part {a[p + 1:high + 1]}.",
                           counts, focus=[p], active=(low, high), sorted_part=placed[:],
                           pointers={"pivot": p},
                           checkpoint={"question": f"Quick Sort: partition indexes {low} to "
                                                   f"{high} around pivot {pivot}. Type that part "
                                                   f"of the list after partitioning.",
                                       "answer": a[low:high + 1], "type": "list"}))
    return p


# ============================================================
# Facts about each algorithm (from the Lecture 11 and 14 tables)
# ============================================================
ALGORITHMS = {
    "Linear Search": {"function": linear_search_steps, "search": True, "moves": "",
                      "time": "O(n)", "space": "O(1)",
                      "note": "Works on any list - no sorting needed. Checks every element in the worst case."},
    "Binary Search": {"function": binary_search_steps, "search": True, "moves": "",
                      "time": "O(log n)", "space": "O(1) iterative",
                      "note": "Requires sorted input. Halves the search space every step."},
    "Interpolation Search": {"function": interpolation_search_steps, "search": True, "moves": "",
                             "time": "depends on the data", "space": "O(1)",
                             "note": "Requires sorted input. Great on evenly spread values; uneven gaps -> more steps."},
    "Bubble Sort": {"function": bubble_sort_steps, "search": False, "moves": "swaps",
                    "time": "O(n²)", "space": "O(1)",
                    "note": "Stable, in-place. Fast on sorted/nearly sorted lists (stops after a pass with no swaps)."},
    "Insertion Sort": {"function": insertion_sort_steps, "search": False, "moves": "shifts",
                       "time": "O(n²)", "space": "O(1)",
                       "note": "Stable, in-place. Best case O(n) when already sorted; worst case is reverse order."},
    "Selection Sort": {"function": selection_sort_steps, "search": False, "moves": "swaps",
                       "time": "O(n²)", "space": "O(1)",
                       "note": "Unstable, in-place. Fixed time complexity: same work whatever the data."},
    "Merge Sort": {"function": merge_sort_steps, "search": False, "moves": "writes",
                   "time": "O(n log n)", "space": "O(n)",
                   "note": "Stable, divide & conquer. Always O(n log n) - the splits are always balanced."},
    "Quick Sort": {"function": quick_sort_steps, "search": False, "moves": "swaps",
                   "time": "O(n²) worst, O(n log n) best", "space": "O(log n) average stack",
                   "note": "Pivot = last element. Worst case: an already-sorted list (bad pivots)."},
}

SORT_NAMES = ["Bubble Sort", "Insertion Sort", "Selection Sort", "Merge Sort", "Quick Sort"]
SEARCH_NAMES = ["Linear Search", "Binary Search", "Interpolation Search"]

# Worked examples from the lectures: name -> (algorithm, list, target)
PRESETS = {
    "Lecture 11 - Insertion Sort [6, 5, 3, 1, 8, 7, 2, 4]": ("Insertion Sort", "6, 5, 3, 1, 8, 7, 2, 4", ""),
    "Lecture 11 - Bubble Sort [6, 5, 3, 1, 8, 7, 2, 4]": ("Bubble Sort", "6, 5, 3, 1, 8, 7, 2, 4", ""),
    "Lecture 11 - Selection Sort [6, 5, 3, 1, 8, 7, 2, 4]": ("Selection Sort", "6, 5, 3, 1, 8, 7, 2, 4", ""),
    "Lecture 13 - Merge Sort [42, 17, 8, 29, 33, 5, 21]": ("Merge Sort", "42, 17, 8, 29, 33, 5, 21", ""),
    "Lecture 13 - Quick Sort [29, 17, 42, 8, 33, 5, 21]": ("Quick Sort", "29, 17, 42, 8, 33, 5, 21", ""),
    "Lecture 14 - Quick Sort worst case (already sorted)": ("Quick Sort", "1, 2, 3, 4, 5, 6, 7, 8", ""),
    "Lecture 14 - Quick Sort best case [1, 3, 2, 5, 7, 6, 4]": ("Quick Sort", "1, 3, 2, 5, 7, 6, 4", ""),
    "Lecture 14 - Insertion Sort worst case (reverse order)": ("Insertion Sort", "8, 7, 6, 5, 4, 3, 2, 1", ""),
    "Lecture 14 - Insertion Sort best case (already sorted)": ("Insertion Sort", "1, 2, 3, 4, 5, 6, 7, 8", ""),
    "Lecture 10 - Linear Search: find 19 in [42, 7, 19, 3, 25]": ("Linear Search", "42, 7, 19, 3, 25", "19"),
    "Lecture 10 - Binary Search: find 23 in [2, 5, 8, 12, 16, 23, 38]": ("Binary Search", "2, 5, 8, 12, 16, 23, 38", "23"),
    "Lecture 10 - Binary Search: find 7 in [2, 5, 7, 10, 14, 18, 22]": ("Binary Search", "2, 5, 7, 10, 14, 18, 22", "7"),
    "Lecture 10 - Interpolation: find 70 in [10, 20, ..., 90]": ("Interpolation Search", "10, 20, 30, 40, 50, 60, 70, 80, 90", "70"),
    "Lecture 10 - Interpolation: find 55 (not in the list)": ("Interpolation Search", "10, 20, 30, 40, 50, 60, 70, 80, 90", "55"),
    "Lecture 10 - Interpolation on uneven data: find 300": ("Interpolation Search", "10, 20, 30, 40, 50, 100, 200, 300, 400", "300"),
}

MAX_LENGTH = 16


# ------------------------------------------------------------
# Reading the user's input
# ------------------------------------------------------------
def parse_numbers(text):
    """Turn "6, 5, 3" into [6, 5, 3]. Returns (numbers, error_message)."""
    text = text.replace(" ", ",")
    numbers = []
    for piece in text.split(","):
        piece = piece.strip()
        if piece == "":
            continue
        try:
            numbers.append(int(piece))
        except ValueError:
            return [], f"'{piece}' is not a whole number. Use whole numbers separated by commas."
    return numbers, ""


def parse_target(text):
    """Turn the target text into a whole number. Returns (target, error_message)."""
    text = text.strip()
    if text == "":
        return 0, "Searches need a target: type the number to look for."
    try:
        return int(text), ""
    except ValueError:
        return 0, f"'{text}' is not a whole number."


def run_algorithm(name, list_text, target_text):
    """Run one algorithm and return (steps, error_message)."""
    if name not in ALGORITHMS:
        return [], "Pick an algorithm first."
    numbers, error = parse_numbers(list_text)
    if error:
        return [], error
    if len(numbers) == 0:
        return [], "Type at least one number."
    if len(numbers) > MAX_LENGTH:
        return [], f"Use at most {MAX_LENGTH} numbers so every bar fits on screen."
    info = ALGORITHMS[name]
    if info["search"]:
        target, error = parse_target(target_text)
        if error:
            return [], error
        return info["function"](numbers, target), ""
    return info["function"](numbers), ""


def compare_all(list_text, target_text):
    """Run every sort (and every search, if there is a target) on the same list.
    Returns a Markdown table, so the counts can be compared with Big-O (Lecture 14)."""
    numbers, error = parse_numbers(list_text)
    if error:
        return error
    if len(numbers) == 0:
        return "Type at least one number."
    if len(numbers) > MAX_LENGTH:
        return f"Use at most {MAX_LENGTH} numbers."
    lines = [f"**Same list, every sort** (n = {len(numbers)})", "",
             "| Algorithm | Comparisons | Swaps / shifts / writes | Worst-case time | Space |",
             "| --- | --- | --- | --- | --- |"]
    for name in SORT_NAMES:
        last = ALGORITHMS[name]["function"](numbers)[-1]
        info = ALGORITHMS[name]
        lines.append(f"| {name} | {last['comparisons']} | {last['moves']} {info['moves']} | "
                     f"{info['time']} | {info['space']} |")
    target, error = parse_target(target_text)
    if error == "":
        # Binary and interpolation search need a sorted list, so they search a sorted
        # copy (made with merge sort from Lecture 13).
        sorted_copy = merge_sort_steps(numbers)[-1]["list"]
        lines += ["", f"**Every search for {target}** (binary & interpolation search use the "
                      f"sorted copy {sorted_copy})", "",
                  "| Algorithm | Elements checked | Result | Time |",
                  "| --- | --- | --- | --- |"]
        for name in SEARCH_NAMES:
            if name == "Linear Search":
                last = ALGORITHMS[name]["function"](numbers, target)[-1]
            else:
                last = ALGORITHMS[name]["function"](sorted_copy, target)[-1]
            if last["kind"] == "found":
                result = f"found at index {last['focus'][0]}"
            else:
                result = "not found (-1)"
            lines.append(f"| {name} | {last['comparisons']} | {result} | "
                         f"{ALGORITHMS[name]['time']} |")
    else:
        lines += ["", "_Type a target to compare the three searches too._"]
    return "\n".join(lines)
