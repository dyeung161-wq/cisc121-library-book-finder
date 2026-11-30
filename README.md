# 🔎 Sort & Search Lab

**🎬 Demo video:** _(add your 30–120 second video link here)_
**🌐 Live app:** _(optional: add your Hugging Face Space link here)_

An interactive Python app for **learning, practising and testing yourself on** the searching and
sorting algorithms from CISC 121. Step through each algorithm one comparison at a time,
**predict** what it will do next, and **compare** how much work each one does on the same list.

| Searching (Lecture 10) | Sorting (Lectures 11 & 13) |
| --- | --- |
| Linear Search | Bubble Sort |
| Binary Search | Insertion Sort |
| Interpolation Search | Selection Sort |
| | Merge Sort |
| | Quick Sort (pivot = last element) |

---

## Features

- **Watch mode:** step forward and back through any algorithm. Each step shows:
  - a bar chart of the list, with the elements being compared, moved and already sorted in different colours
  - pointer labels (`low`, `mid`, `high`, `i`, `j`, `min`, `pivot`) under the bars
  - a plain-English explanation of what happened and why
  - live counters for comparisons and swaps / shifts / writes
  - the algorithm's time and space complexity (Lecture 14)
- **Predict mode (Predict → Run → Explain):** the app asks about the next step *before* it
  happens. For example:
  - "Which index does binary search check next?"
  - "Type the list at the end of bubble sort pass 2."

  It then marks your answer, jumps to that step to show why, and keeps a running score.
- **Lecture examples:** one click loads the worked examples from the lectures, including the
  best and worst cases from Lecture 14:
  - Lecture 11 sorts on `[6, 5, 3, 1, 8, 7, 2, 4]`
  - Lecture 13 merge and quick sort examples
  - Lecture 10 searches, including interpolation search on uneven data
  - Quick Sort on an already-sorted list; Insertion Sort on a reversed list
- **Compare:** runs all five sorts (and all three searches) on the same list and puts their
  comparison and swap counts side by side with their Big-O. This is how you see that O(n²)
  and O(n log n) really are different.
- **Built-in checks:** Binary and Interpolation Search refuse an unsorted list and explain the
  sorted-list requirement. Bad input (letters, an empty list, more than 16 numbers) gets a clear
  message instead of a crash.
- **GIF export:** saves the whole run as an animated GIF, built frame by frame with Pillow the
  same way as the Thanksgiving sticker notebook.

## How to run it

You need Python 3.10 or newer.

```bash
git clone https://github.com/dyeung161-wq/cisc121-sort-search-lab.git
cd cisc121-sort-search-lab
pip install -r requirements.txt
python app.py
```

Then open the link Gradio prints (usually http://127.0.0.1:7860) in your browser.

**Using it:**
1. Pick an algorithm and type a list such as `6, 5, 3, 1, 8, 7, 2, 4`, or choose a lecture
   example and press **Load example**. Searches also need a **target**.
2. Press **Start / Reset**, then **Next ▶** to step through it (**◀ Back** and **Jump to end**
   work too).
3. Press **Ask me about the next step**, type your prediction, then **Check my answer**.
4. Press **Compare** to see every algorithm's cost on your list, or **Make GIF** to save the run.

**Running the tests:** `python test_algorithms.py` checks every algorithm against the worked
examples in the lecture notes. It also sorts and searches every possible list of length 0–6
made from the values 0–3 (5,461 lists). That's about 700,000 checks in total.

## How it works

| File | What it does |
| --- | --- |
| `algorithms.py` | The 8 algorithms. Each one follows the lecture code. Where the lecture code would `print` a trace, it records each step (a dictionary holding a copy of the list plus an explanation) in a list. |
| `drawing.py` | Draws one step as a bar chart with Pillow (`Image`, `ImageDraw`), and saves all the steps as an animated GIF. |
| `app.py` | The Gradio interface (`gr.Blocks`, `Textbox`, `Dropdown`, `Button.click`, `Image`, `Markdown`). |
| `test_algorithms.py` | The correctness tests. |
| `requirements.txt` | The libraries Hugging Face / pip need. |

The app keeps no hidden memory between clicks. The step number and the score live in textboxes.
Each click re-runs the algorithm on the current input and shows the requested step, so the
display can never get out of step with the input.

## Course concepts used

- **Searching and sorting (Lectures 10, 11, 13):**
  - Linear, binary and interpolation search
  - Bubble, insertion and selection sort (in-place, with the `swapped` flag and `n -= 1` early stop)
  - Merge sort (divide, recurse, merge)
  - Quick sort (partition around the last element, with `low`/`high`)
- **Algorithm analysis (Lecture 14):** comparison counts, best and worst cases, Big-O for time
  and space.
- **Recursion (Lecture 9):** merge sort and quick sort; the tests generate all their test lists
  with tree recursion and backtracking.
- **Data structures (Lecture 8):** lists, tuples, dictionaries.
- **Python basics (Lectures 5–7):** functions with default parameters, `for`/`while` loops with
  `break`, `if/elif/else`, slicing, f-strings, `try/except` for input checking, string methods.
- **Project workflow (Lecture 12):** Gradio interface, `app.py` + `requirements.txt`, ready for
  Hugging Face Spaces.

## Lessons Learned

_(Write this section in your own words.)_

## Opportunities

_(Write this section in your own words.)_

## Wins

_(Write this section in your own words.)_

## AI Use Disclosure

This project used AI assistance, which is permitted for the CISC 121 project (Level 4).
_(Describe here which tool you used, what it did, and what you did yourself. For example:
the code was generated with Claude, an AI assistant, restricted to concepts taught in CISC 121
lectures and practice notebooks; I reviewed, tested and can explain every part.)_
