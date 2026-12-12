# Library Book Finder

**Demo video:** [Project-Demo-Final.mp4](https://github.com/dyeung161-wq/cisc121-library-book-finder/blob/main/Project-Demo-Final.mp4)

An interactive simulator for the searching and sorting algorithms from CISC 121, set in a library.
You pick a shelf of books (call numbers) and a book to find. The app then shows, step by step, how
long it takes to find the book on a messy shelf, and how much faster it gets after the shelf is sorted.

## Features

- **Three algorithms in a row:**
  1. **Linear Search** (Lecture 10) on the unsorted shelf, checking one book at a time.
  2. **Selection Sort** (Lecture 11) sorts the shelf once. It always costs n(n-1)/2 comparisons.
  3. **Binary Search** (Lecture 10) on the sorted shelf, halving it with every check.
- **Step-by-step shelf picture:** every check shows the whole shelf with the book being looked at
  shown in bold, so you can see Linear Search walk along the shelf while Binary Search jumps to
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

I learned that Binary Search is only efficient after sorting the shelf, and sorting has its own cost. The trade-off table showed this clearly: Binary Search saved 3 checks, but Selection Sort required 45 comparisons. I also learned that Big-O differences like O(n) and O(log n) matter much more with larger lists or repeated searches than with just 10 books. Building the project taught me to keep things simple, test different inputs, and make sure I understand and can explain every line of AI-assisted code.

## Opportunities

In the future, I could add a quiz mode where users predict how many checks Binary Search will need before seeing the answer. I could also include more sorting and searching algorithms from class, such as Insertion Sort, Bubble Sort, and Merge Sort. The visual experience could improve with a real shelf image or an animation showing each comparison. Finally, I could deploy the app on Hugging Face Spaces so others can access it through a public link.

## Wins

I am proud that the app works from start to finish and handles incorrect inputs without crashing. I took an abstract concept like Big-O and made it easier to understand through a simple library shelf example. The entire app is only 155 lines in one file, making it easy to read and explain. I also used the same algorithm approaches and commenting style taught in class, while successfully building a working Gradio interface around them.

## AI Use Disclosure

This project used AI assistance, which is permitted for the CISC 121 project (Level 4).
I used Claude (Anthropic) to check which concepts and constructs my course notes cover, and to point out bugs in my code. I also used Claude to look up new functions/terms that are not taught in this course (ex. text.split()). It also wrote test cases for my code, and to assemble the Colab notebook, the GitHub repository and this report.
