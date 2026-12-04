# 🔎 Sort & Search Simulator

**🎬 Demo video:** _(add your 30–120 second video link here)_

A simple interactive app for practising the searching and sorting algorithms from CISC 121.
Predict what an algorithm does first, check your prediction, then watch every step as a bar chart.
Then use the **Library Book Finder** to see why sorting a shelf first makes finding books faster.

## Features

- **5 algorithms:** Linear Search and Binary Search (Lecture 10), plus Bubble Sort, Insertion Sort
  and Selection Sort (Lecture 11).
- **Step-by-step simulation:** every pass of a sort, or every index a search checks, is shown as
  a row of bars (🟦). The index being checked is highlighted in orange (🟧).
- **Predict and check:** predict step 1 (the list after the first pass, or the first index checked),
  then get instant ✅ / ❌ feedback with the correct answer.
- **Results:** how many passes the sort took, or where the search found the target (or -1 if it is
  not in the list) and how many checks it needed.
- **📚 Library Book Finder:** find a book on a shelf of call numbers, three ways in a row:
  1. Linear Search on the messy, unsorted shelf, checking one book at a time
  2. Sort the shelf once with Selection Sort, which always costs n(n-1)/2 comparisons
  3. Binary Search on the sorted shelf, halving it each check

  Each check shows the shelf with the book being looked at highlighted (📙). A table then compares
  the number of checks. The app also works out how many look-ups it takes before sorting the shelf
  pays off. This is the real trade-off between sorting first and searching fast.
- **Input checks:** a clear message for letters, too few or too many numbers, numbers outside 1–20,
  a missing target, or Binary Search on an unsorted list (it suggests the sorted version).

## How to run it

You need Python 3.10 or newer.

```bash
git clone https://github.com/dyeung161-wq/cisc121-sort-search-simulator.git
cd cisc121-sort-search-simulator
pip install -r requirements.txt
python app.py
```

Then open the link Gradio prints (usually http://127.0.0.1:7860) in your browser.

## How to use it

1. Pick an algorithm and type 2–10 whole numbers from 1 to 20, e.g. `6, 5, 3, 1, 8, 7, 2, 4`.
   Searches also need a **target**.
2. Type your prediction for step 1 and press **Check my prediction**.
3. Press **Simulate** to see every step and the result.
4. In **Library Book Finder**, type the call numbers on a shelf (2–15 whole numbers) and the book
   to find, then press **Find the book**.

The whole app is one file, `app.py`. It has one function per algorithm, plus functions for reading
the input, drawing the bars and the shelf, simulating, checking a prediction, and finding a book.
The Gradio interface comes at the end.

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
