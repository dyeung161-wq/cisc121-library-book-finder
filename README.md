# 📚 Library Book Finder

**🎬 Demo video:** _(add your 30–120 second video link here)_

An interactive simulator for the searching and sorting algorithms from CISC 121, set in a library.
You pick a shelf of books (call numbers) and a book to find. The app then shows, step by step, how
long it takes to find the book on a messy shelf, and how much faster it gets after the shelf is sorted.

## Features

- **Three algorithms in a row:**
  1. **Linear Search** (Lecture 10) on the unsorted shelf, checking one book at a time.
  2. **Selection Sort** (Lecture 11) sorts the shelf once. It always costs n(n-1)/2 comparisons.
  3. **Binary Search** (Lecture 10) on the sorted shelf, halving it with every check.
- **Step-by-step shelf picture:** every check shows the whole shelf with the book being looked at
  highlighted (📙), so you can see Linear Search walk along the shelf while Binary Search jumps to
  the middle.
- **The trade-off:** a table compares the number of checks for both searches. The app also works
  out how many look-ups it takes before sorting the shelf first pays off. This is the Big-O idea
  from Lecture 14: O(n) vs O(log n), plus the cost of sorting.
- **Your own shelves:** type any 2–15 call numbers and any book, including one that isn't on the
  shelf.
- **Input checks:** a clear message for letters, too few or too many books, or a missing book number.

## How to run it

You need Python 3.10 or newer.

```bash
git clone https://github.com/dyeung161-wq/cisc121-library-book-finder.git
cd cisc121-library-book-finder
pip install -r requirements.txt
python app.py
```

Then open the link Gradio prints (usually http://127.0.0.1:7860) in your browser.

## How to use it

1. Type the call numbers on the shelf, e.g. `512, 108, 730, 245, 901, 333, 667, 150, 804, 421`.
2. Type the call number of the book to find, e.g. `667`.
3. Press **Find the book**. Then read the three steps and the trade-off table.

Try a book near the front of the shelf, a book at the end, and a book that isn't there. See when
Binary Search wins and when it doesn't.

The whole app is one file, `app.py`. It has one function per algorithm, plus functions for drawing
the shelf, describing each search, reading the input and finding the book. The Gradio interface
comes at the end.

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
