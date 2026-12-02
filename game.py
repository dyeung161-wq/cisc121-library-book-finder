"""
game.py - the rules of "Next Move", a 3-lives game about searching and sorting.

The game has 8 levels, one per algorithm, in the order they were taught
(Lecture 10 searches, Lecture 11 quadratic sorts, Lecture 13 recursive sorts).
Every level uses a worked example from the lectures. Each question asks
what the algorithm does NEXT. The correct answer comes from actually running
the algorithm in algorithms.py, so it can never be wrong.

There is no Gradio code in this file, so test_algorithms.py can test it directly.
"""
from algorithms import ALGORITHMS, run_algorithm, parse_numbers, parse_target

START_LIVES = 3
POINTS = 10          # for every right answer
BONUS = 20           # for clearing a level with no mistakes

# Each level: the algorithm, the lecture example it runs on, and which of the
# algorithm's questions to ask (1 = its first question, 2 = its second, ...).
LEVELS = [
    {"name": "Linear Search", "list": "42, 7, 19, 3, 25", "target": "19",
     "source": "Lecture 10", "picks": [1, 2, 3]},
    {"name": "Binary Search", "list": "2, 5, 7, 10, 14, 18, 22", "target": "7",
     "source": "Lecture 10", "picks": [1, 2, 3]},
    {"name": "Interpolation Search", "list": "10, 20, 30, 40, 50, 100, 200, 300, 400",
     "target": "300", "source": "Lecture 10 (uneven data)", "picks": [1, 2]},
    {"name": "Bubble Sort", "list": "6, 5, 3, 1, 8, 7, 2, 4", "target": "",
     "source": "Lecture 11", "picks": [1, 2, 3]},
    {"name": "Insertion Sort", "list": "6, 5, 3, 1, 8, 7, 2, 4", "target": "",
     "source": "Lecture 11", "picks": [1, 4, 6]},
    {"name": "Selection Sort", "list": "6, 5, 3, 1, 8, 7, 2, 4", "target": "",
     "source": "Lecture 11", "picks": [1, 2, 3]},
    {"name": "Merge Sort", "list": "42, 17, 8, 29, 33, 5, 21", "target": "",
     "source": "Lecture 13", "picks": [2, 5, 6]},
    {"name": "Quick Sort", "list": "29, 17, 42, 8, 33, 5, 21", "target": "",
     "source": "Lecture 13 (pivot = last element)", "picks": [1, 2, 4]},
]


def hearts(lives):
    """3 -> '❤️❤️❤️', 1 -> '❤️🤍🤍'."""
    return "❤️" * lives + "🤍" * (START_LIVES - lives)


def level_steps(level):
    """Run the algorithm for a level (1-based) and return its list of steps."""
    info = LEVELS[level - 1]
    steps, error = run_algorithm(info["name"], info["list"], info["target"])
    return steps


def question_steps(steps):
    """Step numbers of every step that has a question (a 'checkpoint')."""
    result = []
    for k in range(len(steps)):
        if steps[k]["checkpoint"] is not None:
            result.append(k)
    return result


def level_questions(level):
    """Step numbers of the questions this level asks, in order."""
    all_questions = question_steps(level_steps(level))
    result = []
    for pick in LEVELS[level - 1]["picks"]:
        result.append(all_questions[pick - 1])
    return result


def before_step(steps, k):
    """The step to show BEFORE question k: the step of the question just before it
    (or the very first step). Showing step k - 1 would give away the answer,
    because it is already halfway through the pass."""
    for j in range(k - 1, 0, -1):
        if steps[j]["checkpoint"] is not None:
            return j
    return 0


def current_question(level, question):
    """Return (steps, step number of the question, step number to show before it)."""
    steps = level_steps(level)
    k = level_questions(level)[question - 1]
    return steps, k, before_step(steps, k)


def question_text(level, question):
    """The question as Markdown, with a hint on how to type the answer."""
    steps, k, before = current_question(level, question)
    checkpoint = steps[k]["checkpoint"]
    if checkpoint["type"] == "list":
        hint = "Type the numbers separated by commas, e.g. 1, 2, 3"
    else:
        hint = "Type one index (use -1 for 'not found')"
    total = len(LEVELS[level - 1]["picks"])
    return (f"**Question {question} of {total}:** {checkpoint['question']}\n\n"
            f"_{hint}, then press **Submit**._")


def level_recap(level):
    """What to remember about this level's algorithm (Lecture 14 facts)."""
    name = LEVELS[level - 1]["name"]
    info = ALGORITHMS[name]
    return f"**{name}:** time {info['time']}, space {info['space']}. {info['note']}"


def play(level, question, lives, score, mistakes, answer_text):
    """Mark one answer and move the game on.

    level, question: where the player is (both start at 1)
    lives, score:    what the player has
    mistakes:        wrong answers so far in this level (for the flawless bonus)

    Returns a dictionary with the new level, question, lives, score and mistakes,
    plus:
      "outcome":  "unreadable", "right", "wrong", "game over" or "win"
      "feedback": Markdown explaining the answer
      "reveal":   step number (in this level's steps) the answer was about, or -1
      "steps":    this level's steps (to draw the reveal picture)
    """
    result = {"level": level, "question": question, "lives": lives, "score": score,
              "mistakes": mistakes, "outcome": "", "feedback": "", "reveal": -1,
              "steps": []}
    if lives <= 0:
        result["outcome"] = "game over"
        result["feedback"] = "Game over - press **Play again** to start from Level 1."
        return result
    if level > len(LEVELS):
        result["outcome"] = "win"
        result["feedback"] = "You already won! Press **Play again** for another run."
        return result

    steps, k, before = current_question(level, question)
    checkpoint = steps[k]["checkpoint"]
    result["steps"] = steps

    # 1. Read the answer. A typo is not a wrong answer, so it costs no life.
    if answer_text.strip() == "":
        result["outcome"] = "unreadable"
        result["feedback"] = "Type an answer first."
        return result
    if checkpoint["type"] == "list":
        guess, problem = parse_numbers(answer_text)
    else:
        guess, problem = parse_target(answer_text)
    if problem:
        result["outcome"] = "unreadable"
        result["feedback"] = f"Couldn't read that answer: {problem} (No life lost.)"
        return result

    # 2. Mark it.
    result["reveal"] = k
    if guess == checkpoint["answer"]:
        result["outcome"] = "right"
        score += POINTS
        feedback = f"### ✅ Correct! +{POINTS}\n{steps[k]['message']}"
    else:
        result["outcome"] = "wrong"
        lives -= 1
        mistakes += 1
        feedback = (f"### ❌ Not quite - you lose a life.\nYou said **{guess}**, but the "
                    f"answer is **{checkpoint['answer']}**.\n\nWhy: {steps[k]['message']}")

    # 3. Move on: next question, next level, game over or win.
    if lives == 0:
        result["outcome"] = "game over"
        feedback += (f"\n\n## 💀 Game over\nYou reached Level {level} "
                     f"({LEVELS[level - 1]['name']}) with **{score}** points. "
                     f"Press **Play again** to try once more.")
    elif question < len(LEVELS[level - 1]["picks"]):
        question += 1
    else:
        feedback += f"\n\n## 🎉 Level {level} cleared!\n{level_recap(level)}"
        if mistakes == 0:
            score += BONUS
            feedback += f"\n\n**Flawless level: +{BONUS} bonus!**"
        level += 1
        question = 1
        mistakes = 0
        if level > len(LEVELS):
            result["outcome"] = "win"
            feedback += (f"\n\n## 🏆 You beat all {len(LEVELS)} levels!\n"
                         f"Final score: **{score}** with {hearts(lives)} left.\n\n"
                         + big_o_table())

    result["level"] = level
    result["question"] = question
    result["lives"] = lives
    result["score"] = score
    result["mistakes"] = mistakes
    result["feedback"] = feedback
    return result


def max_score():
    """Score for a perfect run: every answer right and every level flawless."""
    total = 0
    for info in LEVELS:
        total += POINTS * len(info["picks"]) + BONUS
    return total


def big_o_table():
    """Lecture 14 recap of every algorithm in the game, as a Markdown table."""
    lines = ["| Level | Algorithm | Time | Space |", "| --- | --- | --- | --- |"]
    for number in range(1, len(LEVELS) + 1):
        name = LEVELS[number - 1]["name"]
        info = ALGORITHMS[name]
        lines.append(f"| {number} | {name} | {info['time']} | {info['space']} |")
    return "\n".join(lines)
