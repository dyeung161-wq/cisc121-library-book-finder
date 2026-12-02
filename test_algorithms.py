"""
test_algorithms.py - checks that every algorithm is correct.

1. The worked examples from the lecture notes (Lectures 10, 11, 13) must be
   reproduced step for step.
2. Every possible list of length 0 to 6 made from the values 0-3 (5,461 lists)
   is sorted and searched, and the answers are checked.

Run it with:   python test_algorithms.py
"""
from algorithms import (bubble_sort_steps, insertion_sort_steps, selection_sort_steps,
                        merge_sort_steps, quick_sort_steps, linear_search_steps,
                        binary_search_steps, interpolation_search_steps, run_algorithm,
                        parse_numbers, ALGORITHMS, SORT_NAMES, SEARCH_NAMES,
                        PRESETS)

passed = 0


def check(condition, description):
    global passed
    if not condition:
        raise AssertionError("FAILED: " + description)
    passed += 1


def lists_with_kind(steps, kind):
    result = []
    for step in steps:
        if step["kind"] == kind:
            result.append(step["list"])
    return result


def checkpoint_answers(steps):
    result = []
    for step in steps:
        if step["checkpoint"] is not None:
            result.append(step["checkpoint"]["answer"])
    return result


# ------------------------------------------------------------
# 1. Lecture worked examples
# ------------------------------------------------------------
example = [6, 5, 3, 1, 8, 7, 2, 4]

# Lecture 11 - Bubble Sort table: list after each pass
steps = bubble_sort_steps(example)
check(lists_with_kind(steps, "pass") == [
    [5, 3, 1, 6, 7, 2, 4, 8],
    [3, 1, 5, 6, 2, 4, 7, 8],
    [1, 3, 5, 2, 4, 6, 7, 8],
    [1, 3, 2, 4, 5, 6, 7, 8],
    [1, 2, 3, 4, 5, 6, 7, 8],
    [1, 2, 3, 4, 5, 6, 7, 8]], "Lecture 11 bubble sort passes")
check(steps[-1]["moves"] == 6 + 4 + 3 + 2 + 1 + 0, "bubble sort swap total = 16")
check(example == [6, 5, 3, 1, 8, 7, 2, 4], "the original list is not changed")

# Lecture 11 - Insertion Sort table: list after each insertion, shifts per i
steps = insertion_sort_steps(example)
check(lists_with_kind(steps, "insert") == [
    [5, 6, 3, 1, 8, 7, 2, 4],
    [3, 5, 6, 1, 8, 7, 2, 4],
    [1, 3, 5, 6, 8, 7, 2, 4],
    [1, 3, 5, 6, 8, 7, 2, 4],
    [1, 3, 5, 6, 7, 8, 2, 4],
    [1, 2, 3, 5, 6, 7, 8, 4],
    [1, 2, 3, 4, 5, 6, 7, 8]], "Lecture 11 insertion sort table")
check(steps[-1]["moves"] == 1 + 2 + 3 + 0 + 1 + 5 + 4, "insertion sort shifts = 16")

# Lecture 11 - Selection Sort table
steps = selection_sort_steps(example)
check(checkpoint_answers(steps) == [
    [1, 5, 3, 6, 8, 7, 2, 4],
    [1, 2, 3, 6, 8, 7, 5, 4],
    [1, 2, 3, 6, 8, 7, 5, 4],
    [1, 2, 3, 4, 8, 7, 5, 6],
    [1, 2, 3, 4, 5, 7, 8, 6],
    [1, 2, 3, 4, 5, 6, 8, 7],
    [1, 2, 3, 4, 5, 6, 7, 8]], "Lecture 11 selection sort table")
check(steps[-1]["comparisons"] == 8 * 7 // 2, "selection sort always makes n(n-1)/2 comparisons")

# Lecture 13 - Merge Sort [42, 17, 8, 29, 33, 5, 21]
steps = merge_sort_steps([42, 17, 8, 29, 33, 5, 21])
check(checkpoint_answers(steps) == [
    [8, 17], [8, 17, 42], [29, 33], [5, 21], [5, 21, 29, 33],
    [5, 8, 17, 21, 29, 33, 42]], "Lecture 13 merge sort merges")
final_merge = []
for step in steps:
    if step["kind"] == "compare":
        final_merge.append(step["message"])
check("compare 8 vs 5 -> pick 5" in final_merge[-6], "final merge starts with 8 vs 5")
check("compare 42 vs 33 -> pick 33" in final_merge[-1], "final merge ends with 42 vs 33")

# Lecture 13 - Quick Sort [29, 17, 42, 8, 33, 5, 21], pivot = last element
steps = quick_sort_steps([29, 17, 42, 8, 33, 5, 21])
pivots = []
for step in steps:
    if step["kind"] == "pivot placed":
        pivots.append(step["list"][step["focus"][0]])
check(pivots == [21, 5, 17, 29, 33], "Lecture 13 quick sort pivots 21, 5, 17, 29, 33")
check(lists_with_kind(steps, "pivot placed")[0] == [17, 8, 5, 21, 33, 42, 29],
      "Lecture 13 first partition -> [17, 8, 5, 21, 33, 42, 29]")
check(steps[-1]["list"] == [5, 8, 17, 21, 29, 33, 42], "quick sort result")

# Lecture 10 - searches
def probes(steps):
    result = []
    for step in steps:
        if step["kind"] in ["compare", "found"] and step["focus"]:
            result.append(step["focus"][0])
    return result

steps = linear_search_steps([42, 7, 19, 3, 25], 19)
check(probes(steps) == [0, 1, 2] and steps[-1]["kind"] == "found", "linear search finds 19 at 2")
steps = binary_search_steps([2, 5, 8, 12, 16, 23, 38], 23)
check(probes(steps) == [3, 5] and steps[-1]["focus"] == [5], "binary search 23: mids 3, 5")
steps = binary_search_steps([2, 5, 7, 10, 14, 18, 22], 7)
check(probes(steps) == [3, 1, 2] and steps[-1]["focus"] == [2], "binary search 7: mids 3, 1, 2")
steps = binary_search_steps([3, 7, 9, 12, 15, 19, 25, 31, 42], 19)
check(probes(steps) == [4, 6, 5], "notebook example: mids 4, 6, 5")
steps = interpolation_search_steps([10, 20, 30, 40, 50, 60, 70, 80, 90], 70)
check(probes(steps) == [6] and steps[-1]["kind"] == "found", "interpolation 70 -> index 6")
steps = interpolation_search_steps([10, 20, 30, 40, 50, 60, 70, 80, 90], 55)
check(probes(steps) == [4] and steps[-1]["kind"] == "not found",
      "interpolation 55 -> pos 4, then -1 (the slide's 'index 5' was wrong)")
steps = binary_search_steps([5, 1, 3], 3)
check(steps[-1]["kind"] == "error", "binary search refuses an unsorted list")

# ------------------------------------------------------------
# 2. Every list of length 0-6 from the values 0-3
# ------------------------------------------------------------
def all_lists(length, values, current, result):
    """Tree recursion (like generate_binary in the Recursion notebook)."""
    if length == 0:
        result.append(current[:])
        return
    for value in values:
        current.append(value)
        all_lists(length - 1, values, current, result)
        current.pop()   # backtrack


test_lists = []
for length in range(0, 7):
    all_lists(length, [0, 1, 2, 3], [], test_lists)
check(len(test_lists) == 1 + 4 + 16 + 64 + 256 + 1024 + 4096, "5,461 test lists")

for lst in test_lists:
    expected = sorted(lst)
    for name in SORT_NAMES:
        steps = ALGORITHMS[name]["function"](lst)
        check(steps[-1]["list"] == expected, f"{name} sorts {lst}")
        check(steps[-1]["kind"] == "done", f"{name} on {lst} ends with 'done'")
        for step in steps:
            check(len(step["list"]) == len(lst), "every step keeps every element")
    for target in [-1, 0, 2, 3, 4]:
        # linear search on the unsorted list
        last = linear_search_steps(lst, target)[-1]
        if target in lst:
            check(last["kind"] == "found" and lst[last["focus"][0]] == target
                  and lst.index(target) == last["focus"][0],
                  f"linear search finds the FIRST {target} in {lst}")
        else:
            check(last["kind"] == "not found", f"linear search: {target} not in {lst}")
        # binary and interpolation search on the sorted list
        for name in ["Binary Search", "Interpolation Search"]:
            last = ALGORITHMS[name]["function"](expected, target)[-1]
            if target in expected:
                check(last["kind"] == "found" and expected[last["focus"][0]] == target,
                      f"{name} finds {target} in {expected}")
            else:
                check(last["kind"] == "not found", f"{name}: {target} not in {expected}")

# Worst/best cases from Lecture 14
check(quick_sort_steps([1, 2, 3, 4, 5, 6, 7, 8])[-1]["comparisons"] == 8 * 7 // 2,
      "quick sort on a sorted list makes n(n-1)/2 comparisons (worst case)")
check(insertion_sort_steps([1, 2, 3, 4, 5, 6, 7, 8])[-1]["comparisons"] == 7,
      "insertion sort on a sorted list makes n-1 comparisons (best case)")
check(insertion_sort_steps([8, 7, 6, 5, 4, 3, 2, 1])[-1]["moves"] == 8 * 7 // 2,
      "insertion sort on a reversed list shifts n(n-1)/2 times (worst case)")

# Every Predict-mode question's answer must match the step it is about
for name in SORT_NAMES:
    for lst in [example, [3, 3, 1, 2, 1], [9], [2, 1]]:
        steps, error = run_algorithm(name, ", ".join([str(v) for v in lst]), "")
        check(error == "", f"{name} runs on {lst}")
        for step in steps:
            if step["checkpoint"] is not None and step["checkpoint"]["type"] == "list":
                if name == "Merge Sort" or name == "Quick Sort":
                    check(len(step["checkpoint"]["answer"]) <= len(lst), "part of the list")
                else:
                    check(step["checkpoint"]["answer"] == step["list"],
                          f"{name} question answer = list shown at that step")

# Input handling
check(parse_numbers("6, 5, 3") == ([6, 5, 3], ""), "parse '6, 5, 3'")
check(parse_numbers("6 5 -3") == ([6, 5, -3], ""), "spaces and negative numbers")
check(parse_numbers("6, five")[1] != "", "non-number is rejected")
check(run_algorithm("Bubble Sort", "", "")[1] != "", "empty list is rejected")
check(run_algorithm("Bubble Sort", ", ".join(["1"] * 17), "")[1] != "", "17 numbers rejected")
check(run_algorithm("Binary Search", "1, 2, 3", "")[1] != "", "search without a target")
check(run_algorithm("Binary Search", "1, 2, 3", "x")[1] != "", "non-number target")
for preset_name in PRESETS:
    name, list_text, target_text = PRESETS[preset_name]
    steps, error = run_algorithm(name, list_text, target_text)
    check(error == "" and len(steps) > 1, f"preset runs: {preset_name}")

# ------------------------------------------------------------
# 3. The game (game.py)
# ------------------------------------------------------------
from game import (LEVELS, START_LIVES, POINTS, BONUS, play, level_steps, level_questions,
                  before_step, current_question, question_text, max_score, hearts)


def right_answer(level, question):
    steps, k, before = current_question(level, question)
    answer = steps[k]["checkpoint"]["answer"]
    if steps[k]["checkpoint"]["type"] == "list":
        return ", ".join([str(v) for v in answer])
    return str(answer)


def wrong_answer(level, question):
    steps, k, before = current_question(level, question)
    if steps[k]["checkpoint"]["type"] == "list":
        return "999"
    return "-999"


check(len(LEVELS) == 8, "8 levels")
for level in range(1, len(LEVELS) + 1):
    steps = level_steps(level)
    questions = level_questions(level)
    check(1 <= len(questions) <= 3, f"level {level} has 1-3 questions")
    for k in questions:
        check(steps[k]["checkpoint"] is not None, f"level {level} question is a checkpoint")
        before = before_step(steps, k)
        check(before < k, "the 'right now' picture comes before the answer")
        if steps[k]["checkpoint"]["type"] == "list" and LEVELS[level - 1]["name"] in [
                "Bubble Sort", "Insertion Sort", "Selection Sort"]:
            check(steps[k]["checkpoint"]["answer"] == steps[k]["list"],
                  "quadratic-sort answer = the list at that step")
    for question in range(1, len(questions) + 1):
        check("Question" in question_text(level, question), "question text builds")

# A perfect game: every answer right -> win with full lives and the top score.
level, question, lives, score, mistakes = 1, 1, START_LIVES, 0, 0
answers_given = 0
outcome = ""
while outcome != "win":
    r = play(level, question, lives, score, mistakes, right_answer(level, question))
    check(r["outcome"] in ["right", "win"], f"right answer marked right at level {level}")
    level, question, lives, score, mistakes = (r["level"], r["question"], r["lives"],
                                               r["score"], r["mistakes"])
    outcome = r["outcome"]
    answers_given += 1
    check(answers_given < 100, "the game ends")
check(lives == START_LIVES and score == max_score(), "perfect run: full lives, top score")
check(max_score() == POINTS * 23 + BONUS * 8, "top score = 23 questions x 10 + 8 bonuses")
check(play(level, question, lives, score, mistakes, "1")["outcome"] == "win",
      "after winning, Submit just says you won")

# Three wrong answers -> game over, and the game stays over.
level, question, lives, score, mistakes = 1, 1, START_LIVES, 0, 0
for n in range(START_LIVES):
    r = play(level, question, lives, score, mistakes, wrong_answer(level, question))
    level, question, lives, score, mistakes = (r["level"], r["question"], r["lives"],
                                               r["score"], r["mistakes"])
check(r["outcome"] == "game over" and lives == 0 and score == 0, "3 wrong answers = game over")
check(play(level, question, 0, score, mistakes, "1")["outcome"] == "game over",
      "a finished game stays finished")

# A mistake loses the flawless bonus but the level still counts.
r = play(1, 1, 3, 0, 0, wrong_answer(1, 1))
r = play(r["level"], r["question"], r["lives"], r["score"], r["mistakes"], right_answer(1, 2))
r = play(r["level"], r["question"], r["lives"], r["score"], r["mistakes"], right_answer(1, 3))
check(r["level"] == 2 and r["score"] == 2 * POINTS and r["lives"] == 2,
      "level 1 with one mistake: 20 points, no bonus, 2 lives")

# Bad input costs nothing.
for bad in ["", "   ", "abc", "1, two"]:
    r = play(4, 1, 2, 30, 0, bad)
    check(r["outcome"] == "unreadable" and r["lives"] == 2 and r["score"] == 30
          and r["question"] == 1, f"unreadable answer '{bad}' costs no life")
check(hearts(1) == "❤️🤍🤍", "hearts")

print(f"All {passed} checks passed.")
