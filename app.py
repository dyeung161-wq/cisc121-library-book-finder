"""
app.py - Sort & Search Lab (CISC 121 project)

A Gradio app (Lecture 12) that lets you step through the searching and sorting
algorithms from CISC 121, predict what happens next, and compare them.

Run it with:   python app.py
"""
import gradio as gr

from algorithms import (ALGORITHMS, PRESETS, SORT_NAMES, SEARCH_NAMES,
                        run_algorithm, compare_all, parse_numbers, parse_target)
from drawing import draw_step, make_gif

LAST = 1000000   # "jump to the end": larger than any step number, then clamped


# ------------------------------------------------------------
# Small helpers
# ------------------------------------------------------------
def read_number(text):
    """Read the step number from its textbox (0 if it is empty or not a number)."""
    try:
        return int(text)
    except ValueError:
        return 0


def read_score(text):
    """Turn "3 / 5" into (3, 5)."""
    parts = text.split("/")
    try:
        return int(parts[0].strip()), int(parts[1].strip())
    except (ValueError, IndexError):
        return 0, 0


def next_checkpoint(steps, number):
    """Index of the next step after `number` that has a Predict-mode question, or -1."""
    for k in range(number + 1, len(steps)):
        if steps[k]["checkpoint"] is not None:
            return k
    return -1


# ------------------------------------------------------------
# Watch mode: show one step
# ------------------------------------------------------------
def show_step(name, list_text, target_text, number):
    """Return (picture, message, stats, log, step number) for one step."""
    steps, error = run_algorithm(name, list_text, target_text)
    if error:
        return None, f"**Input problem:** {error}", "", "", "0"
    last = len(steps) - 1
    if number < 0:
        number = 0
    if number > last:
        number = last
    step = steps[number]
    info = ALGORITHMS[name]

    picture = draw_step(step, name)
    message = f"### Step {number} of {last}\n{step['message']}"
    stats = f"**Comparisons so far:** {step['comparisons']}"
    if info["moves"] != "":
        stats += f"  \n**{info['moves'].capitalize()} so far:** {step['moves']}"
    stats += (f"\n\n**Time complexity:** {info['time']}  \n**Space:** {info['space']}"
              f"\n\n{info['note']}")
    log_lines = []
    for k in range(number + 1):
        log_lines.append(f"{k}. {steps[k]['message']}")
    log = "\n".join(log_lines)
    return picture, message, stats, log, str(number)


def start(name, list_text, target_text):
    return show_step(name, list_text, target_text, 0)


def go_next(name, list_text, target_text, step_text):
    return show_step(name, list_text, target_text, read_number(step_text) + 1)


def go_back(name, list_text, target_text, step_text):
    return show_step(name, list_text, target_text, read_number(step_text) - 1)


def go_end(name, list_text, target_text):
    return show_step(name, list_text, target_text, LAST)


def load_preset(preset_name, name, list_text, target_text):
    """Fill in a worked example from the lectures and show its first step."""
    if preset_name not in PRESETS:
        return name, list_text, target_text, None, "Pick an example first.", "", "", "0"
    name, list_text, target_text = PRESETS[preset_name]
    picture, message, stats, log, step_text = show_step(name, list_text, target_text, 0)
    return name, list_text, target_text, picture, message, stats, log, step_text


# ------------------------------------------------------------
# Predict mode: Predict -> Run -> Explain
# ------------------------------------------------------------
def ask_question(name, list_text, target_text, step_text):
    steps, error = run_algorithm(name, list_text, target_text)
    if error:
        return f"**Input problem:** {error}"
    k = next_checkpoint(steps, read_number(step_text))
    if k == -1:
        return ("No more questions for this run. Press **Start / Reset** to try again, "
                "or pick another algorithm or list.")
    question = steps[k]["checkpoint"]
    if question["type"] == "list":
        hint = "Type the numbers separated by commas, e.g. 1, 2, 3"
    else:
        hint = "Type one index (use -1 for 'not found')"
    return f"**Question:** {question['question']}\n\n_{hint}, then press **Check my answer**._"


def check_answer(name, list_text, target_text, step_text, answer_text, score_text):
    """Mark the answer, then jump to the step it was about so the student sees why."""
    picture, message, stats, log, step_text = show_step(name, list_text, target_text,
                                                        read_number(step_text))
    steps, error = run_algorithm(name, list_text, target_text)
    if error:
        return picture, message, stats, log, step_text, "", score_text, answer_text, ""
    k = next_checkpoint(steps, read_number(step_text))
    if k == -1:
        return (picture, message, stats, log, step_text, "No question to answer - press "
                "**Start / Reset** to try again.", score_text, answer_text, "")
    if answer_text.strip() == "":
        return (picture, message, stats, log, step_text, "Type an answer first.",
                score_text, answer_text, ask_question(name, list_text, target_text, step_text))

    question = steps[k]["checkpoint"]
    if question["type"] == "list":
        guess, problem = parse_numbers(answer_text)
    else:
        guess, problem = parse_target(answer_text)
    if problem:
        return (picture, message, stats, log, step_text, f"Couldn't read that answer: {problem}",
                score_text, answer_text, ask_question(name, list_text, target_text, step_text))

    correct, attempted = read_score(score_text)
    attempted += 1
    if guess == question["answer"]:
        correct += 1
        feedback = f"### ✅ Correct!\n{steps[k]['message']}"
    else:
        feedback = (f"### ❌ Not quite.\nYou said **{guess}**, but the answer is "
                    f"**{question['answer']}**.\n\nWhy: {steps[k]['message']}")
    # Reveal: move the visualization to the step the question was about.
    picture, message, stats, log, step_text = show_step(name, list_text, target_text, k)
    next_question = ask_question(name, list_text, target_text, step_text)
    return (picture, message, stats, log, step_text, feedback, f"{correct} / {attempted}", "",
            next_question)


# ------------------------------------------------------------
# Extras: compare every algorithm, export a GIF
# ------------------------------------------------------------
def export_gif(name, list_text, target_text):
    steps, error = run_algorithm(name, list_text, target_text)
    if error:
        return None
    path = name.lower().replace(" ", "_") + ".gif"
    return make_gif(steps, name, path)


# ------------------------------------------------------------
# The interface
# ------------------------------------------------------------
INTRO = """
# 🔎 Sort & Search Lab
Step through the **searching** (Lecture 10) and **sorting** (Lectures 11 & 13) algorithms from
CISC 121, **predict** what happens next, and **compare** their costs (Lecture 14).

1. Pick an algorithm and type a list (or load a lecture example).
2. Press **Start / Reset**, then **Next ▶** to watch each step.
3. In **Predict mode**, answer the question *before* the algorithm runs that step.
"""

algorithm_names = SEARCH_NAMES + SORT_NAMES

with gr.Blocks(title="Sort & Search Lab") as demo:
    gr.Markdown(INTRO)

    with gr.Row():
        algorithm = gr.Dropdown(choices=algorithm_names, value="Bubble Sort", label="Algorithm")
        preset = gr.Dropdown(choices=list(PRESETS.keys()), value=None,
                             label="Or load a worked example from the lectures")
        load_button = gr.Button("Load example")
    with gr.Row():
        list_box = gr.Textbox(label=f"List of whole numbers (comma-separated, up to 16)",
                              value="6, 5, 3, 1, 8, 7, 2, 4")
        target_box = gr.Textbox(label="Target (searches only)", value="")

    with gr.Row():
        start_button = gr.Button("Start / Reset", variant="primary")
        back_button = gr.Button("◀ Back")
        next_button = gr.Button("Next ▶")
        end_button = gr.Button("Jump to end ⏭")
        step_box = gr.Textbox(label="Step", value="0", interactive=False)

    with gr.Row():
        picture = gr.Image(label="Visualization", type="pil")
        with gr.Column():
            message = gr.Markdown("Press **Start / Reset** to begin.")
            stats = gr.Markdown()

    log = gr.Textbox(label="Step log (every step so far)", lines=8, interactive=False)

    gr.Markdown("## 🧠 Predict mode - Predict → Run → Explain")
    with gr.Row():
        ask_button = gr.Button("Ask me about the next step")
        score_box = gr.Textbox(label="Score (correct / attempted)", value="0 / 0",
                               interactive=False)
    question = gr.Markdown()
    with gr.Row():
        answer_box = gr.Textbox(label="Your answer")
        check_button = gr.Button("Check my answer", variant="primary")
    feedback = gr.Markdown()

    gr.Markdown("## 📊 Compare every algorithm on this list")
    compare_button = gr.Button("Compare")
    compare_table = gr.Markdown()

    gr.Markdown("## 🎞️ Save the run as an animated GIF")
    gif_button = gr.Button("Make GIF")
    gif_output = gr.Image(label="Animated GIF (right-click to save)", type="filepath")

    # Wire the buttons to the functions: Button.click(fn, inputs, outputs)
    view_outputs = [picture, message, stats, log, step_box]
    start_button.click(fn=start, inputs=[algorithm, list_box, target_box], outputs=view_outputs)
    next_button.click(fn=go_next, inputs=[algorithm, list_box, target_box, step_box],
                      outputs=view_outputs)
    back_button.click(fn=go_back, inputs=[algorithm, list_box, target_box, step_box],
                      outputs=view_outputs)
    end_button.click(fn=go_end, inputs=[algorithm, list_box, target_box], outputs=view_outputs)
    load_button.click(fn=load_preset, inputs=[preset, algorithm, list_box, target_box],
                      outputs=[algorithm, list_box, target_box] + view_outputs)
    ask_button.click(fn=ask_question, inputs=[algorithm, list_box, target_box, step_box],
                     outputs=question)
    check_button.click(fn=check_answer,
                       inputs=[algorithm, list_box, target_box, step_box, answer_box, score_box],
                       outputs=view_outputs + [feedback, score_box, answer_box, question])
    compare_button.click(fn=compare_all, inputs=[list_box, target_box], outputs=compare_table)
    gif_button.click(fn=export_gif, inputs=[algorithm, list_box, target_box], outputs=gif_output)

demo.launch(theme=gr.themes.Soft())
