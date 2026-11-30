"""
drawing.py - draws one step of an algorithm as a picture of bars.

Uses Pillow (Image, ImageDraw, ImageFont) the same way as the Thanksgiving GIF
sticker notebook: draw rectangles and text on a blank image, one image per
frame, and save all the frames as an animated GIF.
"""
from PIL import Image, ImageDraw, ImageFont

WIDTH = 900
HEIGHT = 440
MARGIN = 40
TOP = 60             # space for the title
BAR_AREA = 250       # tallest bar height in pixels
BASE_Y = TOP + BAR_AREA + 20   # y-position of the bottom of the bars

# Colours (red, green, blue)
BACKGROUND = (255, 255, 255)
NORMAL = (120, 150, 210)       # an ordinary element
OUTSIDE = (215, 215, 215)      # outside the part being worked on (low..high)
FOCUS = (245, 166, 35)         # the elements being compared right now
SWAP = (231, 76, 60)           # elements that just moved
SORTED = (46, 170, 100)        # in the sorted part / final position
FOUND = (30, 130, 60)          # the search found the target
TEXT = (30, 30, 30)
FAINT_TEXT = (120, 120, 120)

MOVE_KINDS = ["swap", "shift", "merge", "pivot placed", "insert"]


def load_font(size):
    """Try a few common fonts; fall back to Pillow's built-in font."""
    for name in ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
                 "DejaVuSans-Bold.ttf", "arialbd.ttf", "arial.ttf"]:
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            pass
    return ImageFont.load_default()


FONT_TITLE = load_font(20)
FONT_VALUE = load_font(16)
FONT_SMALL = load_font(13)


def centered_text(draw, x_center, y, text, font, fill):
    """Draw text so that its middle sits at x_center (like the sticker notebook)."""
    box = draw.textbbox((0, 0), text, font=font)
    text_width = box[2] - box[0]
    draw.text((x_center - text_width // 2, y), text, font=font, fill=fill)


def bar_colour(index, step):
    """Choose the colour of one bar for this step."""
    kind = step["kind"]
    if index in step["focus"]:
        if kind == "found":
            return FOUND
        if kind in MOVE_KINDS:
            return SWAP
        return FOCUS
    if index in step["sorted"]:
        return SORTED
    active = step["active"]
    if active is not None:
        low = active[0]
        high = active[1]
        if index < low or index > high:
            return OUTSIDE
    return NORMAL


def draw_step(step, title):
    """Return a Pillow image showing the list at this step."""
    image = Image.new("RGB", (WIDTH, HEIGHT), BACKGROUND)
    draw = ImageDraw.Draw(image)
    centered_text(draw, WIDTH // 2, 15, title, FONT_TITLE, TEXT)

    values = step["list"]
    n = len(values)
    if n == 0:
        centered_text(draw, WIDTH // 2, HEIGHT // 2, "(empty list)", FONT_VALUE, FAINT_TEXT)
        return image

    # Scale the bars so the biggest value fills BAR_AREA (negative numbers start lower).
    smallest = min(values)
    biggest = max(values)
    bottom_value = min(0, smallest)
    value_range = biggest - bottom_value
    if value_range == 0:
        value_range = 1

    slot = (WIDTH - 2 * MARGIN) // n      # width given to each bar
    bar_width = slot * 3 // 4

    for index in range(n):
        value = values[index]
        bar_height = 6 + (value - bottom_value) * (BAR_AREA - 6) // value_range
        x_left = MARGIN + index * slot + (slot - bar_width) // 2
        x_center = x_left + bar_width // 2
        draw.rectangle([x_left, BASE_Y - bar_height, x_left + bar_width, BASE_Y],
                       fill=bar_colour(index, step))
        centered_text(draw, x_center, BASE_Y - bar_height - 22, str(value), FONT_VALUE, TEXT)
        centered_text(draw, x_center, BASE_Y + 6, str(index), FONT_SMALL, FAINT_TEXT)

    # Pointer labels (low, mid, high, i, j, ...) under their index.
    # Several pointers on the same index are stacked.
    rows_used = {}
    for name, index in step["pointers"].items():
        if 0 <= index < n:
            row = 0
            if index in rows_used:
                row = rows_used[index]
            rows_used[index] = row + 1
            x_center = MARGIN + index * slot + slot // 2
            centered_text(draw, x_center, BASE_Y + 26 + row * 18, "^ " + name,
                          FONT_SMALL, FOCUS if name != "pivot" else SORTED)

    draw_legend(draw)
    return image


def draw_legend(draw):
    items = [(FOCUS, "comparing"), (SWAP, "moved"), (SORTED, "sorted / final"),
             (FOUND, "found"), (OUTSIDE, "outside low..high")]
    x = MARGIN
    y = HEIGHT - 28
    for colour, label in items:
        draw.rectangle([x, y, x + 14, y + 14], fill=colour)
        draw.text((x + 20, y - 1), label, font=FONT_SMALL, fill=TEXT)
        box = draw.textbbox((0, 0), label, font=FONT_SMALL)
        x += 20 + (box[2] - box[0]) + 28


def make_gif(steps, title, path):
    """Save every step as one frame of an animated GIF (Thanksgiving notebook method)."""
    frames = []
    for number in range(len(steps)):
        frames.append(draw_step(steps[number], f"{title} - step {number} of {len(steps) - 1}"))
    frames[0].save(
        path,
        format="GIF",
        save_all=True,
        append_images=frames[1:],
        duration=700,   # milliseconds per frame
        loop=0,         # repeat forever
    )
    return path
