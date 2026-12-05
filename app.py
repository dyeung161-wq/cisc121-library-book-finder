import gradio as gr #import gradio to build the web interface


# Linear Search

def linear_search(shelf, target):
    steps = [] #store every spot that gets checked

    for i in range(len(shelf)): #check each book from left to right
        steps.append(i) #remember this spot was checked
        if shelf[i] == target: #stop as soon as the book is found
            break

    return steps #return every spot checked


# Selection Sort

def selection_sort(shelf):
    shelf = shelf.copy() #work on a copy so the original shelf is not changed

    for i in range(len(shelf) - 1): #spot to fill with the next smallest call number
        min_index = i #assume the smallest call number is at spot i
        for j in range(i + 1, len(shelf)): #look through the unsorted part
            if shelf[j] < shelf[min_index]: #found a smaller call number
                min_index = j #remember where it is
        shelf[i], shelf[min_index] = shelf[min_index], shelf[i] #swap it into spot i

    return shelf #return the sorted shelf


# Binary Search

def binary_search(shelf, target):
    steps = [] #store every middle spot that gets checked
    low = 0 #set starting position for binary search
    high = len(shelf) - 1 #set ending position for binary search

    while low <= high: #continue searching while range is valid
        mid = (low + high) // 2 #find middle position
        steps.append(mid) #remember this spot was checked
        if shelf[mid] == target: #book found
            break
        elif shelf[mid] < target: #book is further right, so search the right half
            low = mid + 1
        else: #book is further left, so search the left half
            high = mid - 1

    return steps #return every spot checked


# Draw Shelf

def draw_shelf(shelf, checked):
    books = [] #store one book label per spot on the shelf

    for i in range(len(shelf)):
        if i == checked:
            books.append(f"**[{shelf[i]}]**") #the book being checked, in bold
        else:
            books.append(f"[{shelf[i]}]") #a normal book

    return " ".join(books) #show the whole shelf on one line


# Search Story

def search_story(shelf, steps, target):
    text = "" #store one line per check

    for s in range(len(steps)):
        i = steps[s] #spot checked in this step
        text += f"\n\nCheck {s + 1}: spot {i} has call number {shelf[i]}  \n" + draw_shelf(shelf, i)

    last = steps[-1] #the last spot checked
    if shelf[last] == target:
        return text + f"\n\n**Found book {target} on spot {last} after {len(steps)} checks**"
    return text + f"\n\n**Book {target} is not on the shelf ({len(steps)} checks)**"


# Read Input

def read_numbers(text):
    numbers = [] #store the call numbers the user typed

    for piece in text.replace(",", " ").split(): #split on commas and spaces
        if not piece.isdigit(): #only whole numbers are allowed
            return None
        numbers.append(int(piece))

    return numbers #return list of call numbers


# Library Book Finder

def find_book(shelf_text, target_text):
    shelf = read_numbers(shelf_text) #turn the text into a list of call numbers

    #check the input is usable
    if shelf is None or len(shelf) < 2 or len(shelf) > 15:
        return "Type 2 to 15 whole call numbers, e.g. 512, 108, 730"
    if not target_text.strip().isdigit():
        return "Type the call number of the book to find."
    target = int(target_text)

    #1. search the unsorted shelf one book at a time
    linear_steps = linear_search(shelf, target)
    text = "## 1. Unsorted shelf: Linear Search" + search_story(shelf, linear_steps, target)

    #2. sort the shelf once with selection sort
    sorted_shelf = selection_sort(shelf)
    n = len(shelf) #number of books
    sort_cost = n * (n - 1) // 2 #selection sort always makes n(n-1)/2 comparisons
    text += (f"\n\n## 2. Sort the shelf once (Selection Sort: {sort_cost} comparisons)\n"
             + draw_shelf(sorted_shelf, -1))

    #3. search the sorted shelf by halving it each time
    binary_steps = binary_search(sorted_shelf, target)
    text += "\n\n## 3. Sorted shelf: Binary Search" + search_story(sorted_shelf, binary_steps, target)

    #4. compare the two searches
    saved = len(linear_steps) - len(binary_steps) #checks saved by binary search
    text += (f"\n\n## The trade-off\n"
             f"| Search | Checks |\n| --- | --- |\n"
             f"| Linear Search, unsorted shelf | {len(linear_steps)} |\n"
             f"| Binary Search, sorted shelf | {len(binary_steps)} |\n\n")
    if saved > 0:
        searches = sort_cost // saved + 1 #searches needed before sorting pays off
        text += (f"Binary Search needed **{saved} fewer checks**, but sorting cost **{sort_cost} comparisons** "
                 f"first. Sorting pays off once you look up about **{searches} books** like this one. "
                 "That's why real libraries keep their shelves sorted.")
    else:
        text += ("This time Linear Search was just as fast, because the book was near the front. "
                 "On long shelves, Binary Search (O(log n)) beats Linear Search (O(n)).")
    return text


# Interface

with gr.Blocks(title="Library Book Finder") as demo:
    gr.Markdown("# Library Book Finder\n"
                "Find a book on a shelf of call numbers. First search the messy shelf one book "
                "at a time (Linear Search), then sort it once (Selection Sort) and search it by "
                "halving (Binary Search). **Is sorting worth it?**")

    shelf = gr.Textbox(label="Call numbers on the shelf (2 to 15 whole numbers)",
                       value="512, 108, 730, 245, 901, 333, 667, 150, 804, 421")
    book = gr.Textbox(label="Call number of the book to find", value="667")
    find_button = gr.Button("Find the book")
    output = gr.Markdown()

    #connect the button to the function
    find_button.click(fn=find_book, inputs=[shelf, book], outputs=output)

demo.launch(theme=gr.themes.Soft()) #run the app
