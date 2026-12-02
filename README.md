# 🎮 Next Move

**🎬 Demo video:** _(add your 30–120 second video link here)_
**🌐 Live app:** _(optional: add your Hugging Face Space link here)_

**Can you think like an algorithm?** Next Move is a game about the searching and sorting
algorithms from CISC 121. Each level shows you a list partway through an algorithm, and you
predict what it does **next**. You have 3 lives.

| Level | Algorithm | Example from |
| --- | --- | --- |
| 1 | Linear Search | Lecture 10 |
| 2 | Binary Search | Lecture 10 |
| 3 | Interpolation Search | Lecture 10 (uneven data) |
| 4 | Bubble Sort | Lecture 11 |
| 5 | Insertion Sort | Lecture 11 |
| 6 | Selection Sort | Lecture 11 |
| 7 | Merge Sort | Lecture 13 |
| 8 | Quick Sort (pivot = last element) | Lecture 13 |

---

## How to play

1. Press **▶ Start / Play again**.
2. Look at the **"Right now"** picture and read the question. For example:
   - "low = 0, high = 6. Which index (mid) does binary search check next?"
   - "Bubble Sort, pass 2: type the whole list as it will be at the END of this pass."
   - "Merge Sort: type the merged list you get from [29, 33] and [5, 21]."
3. Type your answer and press **Submit**. Type an index as one number (`-1` = not found).
   Type a list as numbers separated by commas.
4. The **"Your last answer, revealed"** picture shows the real step, and the feedback explains
   **why** the algorithm did that.

**Rules:**
- You start with ❤️❤️❤️. A wrong answer costs a life, and at zero it's game over.
- A typo (like letters instead of numbers) does **not** cost a life. You just get to fix it.
- **+10** points for every right answer.
- **+20 bonus** for clearing a level with no mistakes.
- Clear all 8 levels to win. The top score is **390**.
- Each cleared level shows a recap of its Big-O (Lecture 14). Winning shows the full table.

## Features

- **8 levels, 23 questions**, built on the worked examples from Lectures 10, 11 and 13.
- **The answers come from the algorithms themselves.** The game runs the real algorithm and
  records every step. Each question's answer is the step it actually reached, so the answers
  can't drift away from the code.
- **Two pictures:** a bar chart of the list **before** your move, and one of the step your answer
  was about. Colours show what is being compared, what just moved, what is sorted or found, and
  what is outside `low..high`. Pointer labels (`low`, `mid`, `high`, `i`, `j`, `min`, `pivot`)
  sit under the bars.
- **Explanations:** every answer, right or wrong, comes with a plain-English reason, e.g.
  "Minimum is 1 at index 3 -> swap a[0] and a[3] (6 <-> 1)."
- **Lives, score and a flawless bonus**, shown in a status bar with hearts.

## How to run it

You need Python 3.10 or newer.

```bash
git clone https://github.com/dyeung161-wq/cisc121-next-move.git
cd cisc121-next-move
pip install -r requirements.txt
python app.py
```

Then open the link Gradio prints (usually http://127.0.0.1:7860) in your browser.

**Running the tests:** `python test_algorithms.py` checks three things:
- every algorithm against the worked examples in the lecture notes
- sorting and searching every possible list of length 0–6 made from the values 0–3 (5,461 lists)
- the game rules, by playing a perfect game, a losing game and typo answers

That's about 700,000 checks in total.

## How it works

| File | What it does |
| --- | --- |
| `algorithms.py` | The 8 algorithms. Each one follows the lecture code. Where the lecture code would `print` a trace, it records each step (a dictionary holding a copy of the list plus an explanation) in a list. Some steps also hold a question about that step. |
| `game.py` | The game rules: the levels, which questions each level asks, marking an answer, lives, score and the bonus. It has no Gradio code, so it can be tested on its own. |
| `drawing.py` | Draws one step as a bar chart with Pillow (`Image`, `ImageDraw`). |
| `app.py` | The Gradio interface (`gr.Blocks`, `Row`, `Markdown`, `Textbox`, `Button.click`, `Image`). |
| `test_algorithms.py` | The correctness tests. |
| `requirements.txt` | The libraries Hugging Face / pip need. |

The game keeps no hidden memory. The level, question number, lives, score and mistakes live in
the read-only boxes at the bottom of the screen. Each Submit reads them, marks the answer with
`game.py`, and writes the new values back.

## Course concepts used

- **Searching and sorting (Lectures 10, 11, 13):**
  - Linear, binary and interpolation search
  - Bubble, insertion and selection sort (in-place, with the `swapped` flag and `n -= 1` early stop)
  - Merge sort (divide, recurse, merge)
  - Quick sort (partition around the last element, with `low`/`high`)
- **Algorithm analysis (Lecture 14):** Big-O for time and space, best and worst cases.
- **Recursion (Lecture 9):** merge sort and quick sort; the tests build all their test lists with
  tree recursion and backtracking.
- **Data structures (Lecture 8):** lists, tuples, dictionaries.
- **Python basics (Lectures 5–7):** functions with default parameters, `for`/`while` loops,
  `if/elif/else`, slicing, f-strings, `try/except` for reading answers, string methods.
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
