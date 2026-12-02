"""
app.py - Next Move: a 3-lives game about the CISC 121 searching and sorting algorithms.

The Gradio interface (Lecture 12). The game rules live in game.py.

Run it with:   python app.py
"""
import gradio as gr

from game import (LEVELS, START_LIVES, hearts, current_question, question_text, play,
                  max_score)
from drawing import draw_step


# ------------------------------------------------------------
# Small helpers
# ------------------------------------------------------------
def read_number(text, default):
    """Read a whole number from a textbox (or use the default if it isn't one)."""
    try:
        return int(text)
    except ValueError:
        return default


def banner(level, lives, score):
    """The status line at the top of the game."""
    if lives <= 0:
        return f"## 💀 Game over · Score: {score}"
    if level > len(LEVELS):
        return f"## 🏆 You win! · {hearts(lives)} · Score: {score} / {max_score()}"
    info = LEVELS[level - 1]
    return (f"## Level {level} of {len(LEVELS)}: {info['name']}  ·  {hearts(lives)}  ·  "
            f"Score: {score}\n_Example from {info['source']}_")


def now_picture(level, question):
    """Picture of the list right before the current question (no answers shown)."""
    steps, k, before = current_question(level, question)
    return draw_step(steps[before], f"Level {level}: {LEVELS[level - 1]['name']} - right now")


# ------------------------------------------------------------
# Button functions
# ------------------------------------------------------------
def new_game():
    """Start (or restart) at Level 1 with full lives."""
    level = 1
    question = 1
    return (banner(level, START_LIVES, 0), now_picture(level, question), None,
            question_text(level, question), "Good luck! 🍀", "",
            str(level), str(question), str(START_LIVES), "0", "0")


def submit(answer_text, level_text, question_text_box, lives_text, score_text, mistakes_text):
    level = read_number(level_text, 1)
    question = read_number(question_text_box, 1)
    lives = read_number(lives_text, START_LIVES)
    score = read_number(score_text, 0)
    mistakes = read_number(mistakes_text, 0)

    result = play(level, question, lives, score, mistakes, answer_text)
    outcome = result["outcome"]

    # The picture of the step the answer was about (the "reveal").
    reveal = None
    if result["reveal"] != -1:
        reveal = draw_step(result["steps"][result["reveal"]],
                           f"Level {level}: {LEVELS[level - 1]['name']} - the answer")

    new_level = result["level"]
    new_question = result["question"]
    new_lives = result["lives"]
    new_score = result["score"]

    if outcome == "unreadable":
        # Nothing changes: keep the answer so it can be fixed.
        return (banner(level, lives, score), now_picture(level, question), None,
                question_text(level, question), result["feedback"], answer_text,
                level_text, question_text_box, lives_text, score_text, mistakes_text)

    if outcome == "game over" or outcome == "win":
        if reveal is None:
            # The game had already ended before this click.
            now = None
        else:
            now = draw_step(result["steps"][result["reveal"]], "Final position")
        next_question = "Press **Play again** to start a new game."
    else:
        now = now_picture(new_level, new_question)
        next_question = question_text(new_level, new_question)

    return (banner(new_level, new_lives, new_score), now, reveal, next_question,
            result["feedback"], "", str(new_level), str(new_question), str(new_lives),
            str(new_score), str(result["mistakes"]))


# ------------------------------------------------------------
# The interface
# ------------------------------------------------------------
INTRO = f"""
# 🎮 Next Move
**Can you think like an algorithm?** Each level is one searching or sorting algorithm from
CISC 121, run on a worked example from the lectures. Look at the list, then predict what the
algorithm does **next**.

- You have **{START_LIVES} lives**. A wrong answer costs one, and at zero it's game over.
- **+10** for every right answer, and a **+20 bonus** for a level with no mistakes.
- After every answer you see the real step and **why** it happens.
- Clear all {len(LEVELS)} levels to win (top score: {max_score()}).
"""

with gr.Blocks(title="Next Move") as demo:
    gr.Markdown(INTRO)
    start_button = gr.Button("▶ Start / Play again", variant="primary")
    status = gr.Markdown("## Press **Start** to begin")

    with gr.Row():
        now_image = gr.Image(label="Right now (before the next move)", type="pil")
        reveal_image = gr.Image(label="Your last answer, revealed", type="pil")

    question_box = gr.Markdown()
    with gr.Row():
        answer_box = gr.Textbox(label="Your answer")
        submit_button = gr.Button("Submit", variant="primary")
    feedback = gr.Markdown()

    # The game's memory lives in these boxes (the player can see but not edit them).
    with gr.Row():
        level_box = gr.Textbox(label="Level", value="1", interactive=False)
        question_number_box = gr.Textbox(label="Question", value="1", interactive=False)
        lives_box = gr.Textbox(label="Lives", value=str(START_LIVES), interactive=False)
        score_box = gr.Textbox(label="Score", value="0", interactive=False)
        mistakes_box = gr.Textbox(label="Mistakes this level", value="0", interactive=False)

    gr.Markdown("**Colours:** orange = being compared · red = just moved · green = sorted / "
                "found · grey = outside low..high")

    # Wire the buttons to the functions: Button.click(fn, inputs, outputs)
    state_boxes = [level_box, question_number_box, lives_box, score_box, mistakes_box]
    screen = [status, now_image, reveal_image, question_box, feedback, answer_box]
    start_button.click(fn=new_game, inputs=[], outputs=screen + state_boxes)
    submit_button.click(fn=submit, inputs=[answer_box] + state_boxes,
                        outputs=screen + state_boxes)

demo.launch(theme=gr.themes.Soft())
