import gradio as gr #import gradio to build the web interface


# Bubble Sort

def bubble_sort(a):
    a = a.copy() #work on a copy so the original list is not changed
    steps = [] #store the list after every pass
    n = len(a) #get number of elements in list
    swapped = True #keep going while the last pass made a swap

    while swapped:
        swapped = False #no swaps yet in this pass
        for i in range(n - 1): #compare each pair of neighbours
            if a[i] > a[i + 1]: #check if the pair is in the wrong order
                a[i], a[i + 1] = a[i + 1], a[i] #swap the pair
                swapped = True #remember that a swap happened
        n -= 1 #largest value is now at the end, so skip it next pass
        steps.append(a.copy()) #save the list after this pass

    return steps #return the list after every pass


# Insertion Sort

def insertion_sort(a):
    a = a.copy() #work on a copy so the original list is not changed
    steps = [] #store the list after every insertion

    for i in range(1, len(a)): #take each element after the first
        x = a[i] #value to insert into the sorted part on the left
        j = i - 1 #start comparing with the element just left of it
        while j >= 0 and a[j] > x: #shift bigger values one place right
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = x #insert x into its correct position
        steps.append(a.copy()) #save the list after this insertion

    return steps #return the list after every insertion


# Selection Sort

def selection_sort(a):
    a = a.copy() #work on a copy so the original list is not changed
    steps = [] #store the list after every pass

    for i in range(len(a) - 1): #position to fill with the next smallest value
        min_index = i #assume the smallest value is at position i
        for j in range(i + 1, len(a)): #look through the unsorted part
            if a[j] < a[min_index]: #found a smaller value
                min_index = j #remember where it is
        a[i], a[min_index] = a[min_index], a[i] #swap smallest value into position i
        steps.append(a.copy()) #save the list after this pass

    return steps #return the list after every pass


# Linear Search

def linear_search(a, target):
    steps = [] #store every index that gets checked

    for i in range(len(a)): #check each element from left to right
        steps.append(i) #remember this index was checked
        if a[i] == target: #stop as soon as the target is found
            break

    return steps #return every index checked


# Binary Search

def binary_search(a, target):
    steps = [] #store every middle index that gets checked
    low = 0 #set starting position for binary search
    high = len(a) - 1 #set ending position for binary search

    while low <= high: #continue searching while range is valid
        mid = (low + high) // 2 #find middle position
        steps.append(mid) #remember this index was checked
        if a[mid] == target: #target found
            break
        elif a[mid] < target: #target is bigger, so search the right half
            low = mid + 1
        else: #target is smaller, so search the left half
            high = mid - 1

    return steps #return every index checked


# Read Input

def read_numbers(text):
    numbers = [] #store the numbers the user typed

    for piece in text.replace(",", " ").split(): #split on commas and spaces
        if not piece.isdigit(): #only whole numbers are allowed
            return None
        numbers.append(int(piece))

    return numbers #return list of numbers


# Run Algorithm

def run(algorithm, numbers_text, target_text):
    a = read_numbers(numbers_text) #turn the text into a list of numbers

    #check the list is usable
    if a is None or len(a) < 2 or len(a) > 10:
        return a, [], "Type 2 to 10 whole numbers, e.g. 6, 5, 3, 1"
    for x in a:
        if x < 1 or x > 20: #keep the bars short enough to fit on screen
            return a, [], "Use numbers from 1 to 20."

    #run the chosen sort
    if algorithm == "Bubble Sort":
        return a, bubble_sort(a), ""
    if algorithm == "Insertion Sort":
        return a, insertion_sort(a), ""
    if algorithm == "Selection Sort":
        return a, selection_sort(a), ""

    #searches also need a target
    if not target_text.strip().isdigit():
        return a, [], "Searches need a target: type the whole number to look for."
    target = int(target_text)

    if algorithm == "Linear Search":
        return a, linear_search(a, target), ""

    #binary search only works on a sorted list
    in_order = a.copy()
    in_order.sort()
    if a != in_order:
        return a, [], f"Binary Search needs a sorted list. Try this one: {in_order}"
    return a, binary_search(a, target), ""


# Draw Bars

def draw_bars(a, checked):
    lines = [] #store one line of blocks per number

    for i in range(len(a)):
        block = "🟦" #normal number
        if i == checked:
            block = "🟧" #the number being checked by a search
        lines.append(f"`{i}` " + block * a[i] + f" {a[i]}") #index, bar, value

    return "  \n".join(lines) #each bar on its own line


# Simulate

def simulate(algorithm, numbers_text, target_text):
    a, steps, error = run(algorithm, numbers_text, target_text)
    if error:
        return error #show the input problem instead of crashing

    text = f"### Start: {a}\n" + draw_bars(a, -1) #show the starting list

    #sorts: show the list after every pass
    if "Sort" in algorithm:
        for p in range(len(steps)):
            text += f"\n\n### Pass {p + 1}: {steps[p]}\n" + draw_bars(steps[p], -1)
        return text + f"\n\n## ✅ Sorted in {len(steps)} passes: {steps[-1]}"

    #searches: show every index that was checked
    for s in range(len(steps)):
        i = steps[s] #index checked in this step
        text += f"\n\n### Step {s + 1}: check index {i} (value {a[i]})\n" + draw_bars(a, i)

    last = steps[-1] #the last index checked
    if a[last] == int(target_text):
        return text + f"\n\n## ✅ Found {a[last]} at index {last} after {len(steps)} checks"
    return text + f"\n\n## ❌ Not found (-1) after {len(steps)} checks"


# Check Prediction

def check(algorithm, numbers_text, target_text, answer):
    a, steps, error = run(algorithm, numbers_text, target_text)
    if error:
        return error #show the input problem instead of crashing

    correct = steps[0] #the right answer is step 1
    guess = read_numbers(answer) #turn the answer into numbers
    if guess is None or len(guess) == 0:
        return "Type your prediction as whole numbers, e.g. 5, 3, 1"

    #a search's step 1 is one index, not a list
    if "Search" in algorithm and len(guess) == 1:
        guess = guess[0]

    if guess == correct:
        return f"### ✅ Correct! Step 1 is {correct}. Press Simulate to see every step."
    return (f"### ❌ Not quite. You said {guess}, but step 1 is {correct}. "
            "Press Simulate to see why.")


# Draw Shelf

def draw_shelf(shelf, checked):
    books = [] #store one book label per spot on the shelf

    for i in range(len(shelf)):
        if i == checked:
            books.append(f"📙**{shelf[i]}**") #the book being checked
        else:
            books.append(f"📘{shelf[i]}") #a normal book

    return " ".join(books) #show the whole shelf on one line


# Search Story

def search_story(shelf, steps, target):
    text = "" #store one line per check

    for s in range(len(steps)):
        i = steps[s] #spot checked in this step
        text += f"\n\nCheck {s + 1}: spot {i} has call number {shelf[i]}  \n" + draw_shelf(shelf, i)

    last = steps[-1] #the last spot checked
    if shelf[last] == target:
        return text + f"\n\n**✅ Found book {target} on spot {last} after {len(steps)} checks**"
    return text + f"\n\n**❌ Book {target} is not on the shelf ({len(steps)} checks)**"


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
    sorted_shelf = selection_sort(shelf)[-1] #the shelf after the last pass
    n = len(shelf) #number of books
    sort_cost = n * (n - 1) // 2 #selection sort always makes n(n-1)/2 comparisons
    text += (f"\n\n## 2. Sort the shelf once (Selection Sort: {sort_cost} comparisons)\n"
             + draw_shelf(sorted_shelf, -1))

    #3. search the sorted shelf by halving it each time
    binary_steps = binary_search(sorted_shelf, target)
    text += "\n\n## 3. Sorted shelf: Binary Search" + search_story(sorted_shelf, binary_steps, target)

    #4. compare the two searches
    saved = len(linear_steps) - len(binary_steps) #checks saved by binary search
    text += (f"\n\n## 📊 The trade-off\n"
             f"| Search | Checks |\n| --- | --- |\n"
             f"| Linear Search, unsorted shelf | {len(linear_steps)} |\n"
             f"| Binary Search, sorted shelf | {len(binary_steps)} |\n\n")
    if saved > 0:
        searches = sort_cost // saved + 1 #searches needed before sorting pays off
        text += (f"Binary Search saved **{saved} checks**, but sorting cost **{sort_cost} comparisons** "
                 f"first. Sorting pays off once you look up about **{searches} books** like this one. "
                 "That's why real libraries keep their shelves sorted.")
    else:
        text += ("This time Linear Search was just as fast, because the book was near the front. "
                 "On long shelves, Binary Search (O(log n)) beats Linear Search (O(n)).")
    return text


# Interface

with gr.Blocks(title="Sort & Search Simulator") as demo:
    gr.Markdown("# 🔎 Sort & Search Simulator\n"
                "Practise the CISC 121 searching and sorting algorithms.\n\n"
                "1. Pick an algorithm and type some numbers (and a target for searches).\n"
                "2. **Predict step 1**: the list after pass 1 for a sort, or the first index "
                "checked for a search. Then press **Check my prediction**.\n"
                "3. Press **Simulate** to watch every step.")

    algorithm = gr.Dropdown(choices=["Bubble Sort", "Insertion Sort", "Selection Sort",
                                     "Linear Search", "Binary Search"],
                            value="Bubble Sort", label="Algorithm")
    numbers = gr.Textbox(label="Numbers (2 to 10 whole numbers from 1 to 20)",
                         value="6, 5, 3, 1, 8, 7, 2, 4")
    target = gr.Textbox(label="Target (searches only)")

    answer = gr.Textbox(label="Your prediction for step 1")
    check_button = gr.Button("Check my prediction")
    feedback = gr.Markdown()

    simulate_button = gr.Button("Simulate")
    output = gr.Markdown()

    gr.Markdown("## 📚 Library Book Finder\n"
                "Find a book on a shelf of call numbers. First search the messy shelf one book "
                "at a time, then sort it once and use Binary Search. Is sorting worth it?")
    shelf = gr.Textbox(label="Call numbers on the shelf (2 to 15 whole numbers)",
                       value="512, 108, 730, 245, 901, 333, 667, 150, 804, 421")
    book = gr.Textbox(label="Call number of the book to find", value="667")
    find_button = gr.Button("Find the book")
    library_output = gr.Markdown()

    #connect the buttons to the functions
    check_button.click(fn=check, inputs=[algorithm, numbers, target, answer], outputs=feedback)
    simulate_button.click(fn=simulate, inputs=[algorithm, numbers, target], outputs=output)
    find_button.click(fn=find_book, inputs=[shelf, book], outputs=library_output)

demo.launch(theme=gr.themes.Soft()) #run the app
