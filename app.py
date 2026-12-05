import gradio as gr
import os
import matplotlib.pyplot as plt

def merge_sort(stops, steps):
    """Sort shuttle stops and record the sorting stages."""

    # Base case
    if len(stops) <= 1:
        return stops

    # Divides the list into two halves
    mid = len(stops) // 2
    left = stops[:mid]
    right = stops[mid:]

    # Records the splitting stage
    steps.append((
    "Splitting the list into left and right halves",
    stops.copy(),
    ["royalblue"] * len(left) + ["skyblue"] * len(right) 
))

    # Recursively sort both halves
    left = merge_sort(left, steps)
    right = merge_sort(right, steps)

    return merge(left, right, steps)

def merge(left, right, steps):
    """Merge two sorted lists and record each stage."""

    result = []
    i = 0
    j = 0

    # Compares crowd counts
    while i < len(left) and j < len(right):

        # Records the two stops being compared
        steps.append((
            f"Comparing {left[i][0]} and {right[j][0]}",
            [left[i], right[j]],
            "gold"
        ))

        if left[i][1] >= right[j][1]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

        # Records the current merged list
        steps.append((
            "Current merged list",
            result.copy(),
            "blue"
        ))

    # Adds remaining stops
    result.extend(left[i:])
    result.extend(right[j:])

    # Records the completed merge
    steps.append(("Merged list", result.copy(), "blue"))

    return result

def validate_input(user_input):
    """Validate and convert user input into a list of tuples."""

    stops = []

    # Checks if the input is empty
    if user_input.strip() == "":
        raise ValueError("Please enter at least one shuttle stop.")

    # Separates each line
    lines = user_input.strip().splitlines()

    for line in lines:

        # Separates the stop name and crowd count
        parts = line.split(",")

        if len(parts) != 2:
            raise ValueError("Use the format: Stop Name, Crowd Count")

        name = parts[0].strip()
        count = parts[1].strip()

        # Checks if the stop name is empty
        if name == "":
            raise ValueError("Shuttle stop name cannot be empty.")

        # Checks if the crowd count is an integer
        try:
            count = int(count)
        except ValueError:
            raise ValueError("Crowd count must be an integer.")

        # Checks for negative crowd counts
        if count < 0:
            raise ValueError("Crowd count cannot be negative.")

        # Adds the valid stop to the list
        stops.append((name, count))

    return stops

def draw_graph(stops, title, colour):
    """Create a bar chart showing shuttle crowd counts."""

    names = []
    counts = []

    # Separates stop names and crowd counts
    for name, count in stops:
        names.append(name)
        counts.append(count)

    # Creates the bar chart
    fig, ax = plt.subplots(figsize=(8, 4))

    bars = ax.barh(range(len(names)), counts, color=colour)

    ax.set_yticks(range(len(names)))
    ax.set_yticklabels(names)
    ax.set_xlabel("Number of People")
    ax.set_title(title)

    # Displays the first stop at the top
    ax.invert_yaxis()

    # Displays crowd counts beside the bars
    ax.bar_label(bars, padding=3)
    ax.set_xlim(0, max(counts + [1]) * 1.2)

    fig.tight_layout()
    plt.close(fig)

    return fig

def rank_stops(user_input):
    """Sort shuttle stops and prepare the visualization."""

    try:
        # Validates the input
        stops = validate_input(user_input)

        # Records the original list
        steps = [("Original list", stops.copy(), "blue")]

        # Sorts the shuttle stops
        result = merge_sort(stops, steps)

        # Records the final sorted list
        steps.append(("Final ranking", result.copy(), "green"))

        # Creates the final ranking
        ranking = ""

        for i, stop in enumerate(result):
            ranking += f"{i + 1}. {stop[0]}: {stop[1]} people\n"

        # Recommends a shuttle stop
        if result[0][1] == 0:
            recommendation = "No extra shuttle is needed."
        else:
            recommendation = f"Send an extra shuttle to {result[0][0]}."

        # Displays the first sorting stage
        graph = draw_graph(stops, "Original list", "blue")

        return ranking, recommendation, graph, steps, 0, f"Step 1 of {len(steps)}"

    except ValueError as error:
        return "", str(error), None, [], 0, "No sorting steps"

def next_step(steps, index):
    """Display the next sorting step."""

    if len(steps) == 0:
        return None, index, "No sorting steps"

    # Moves forward if another step exists
    if index < len(steps) - 1:
        index += 1

    title, stops, colour = steps[index]

    graph = draw_graph(stops, title, colour)

    return graph, index, f"Step {index + 1} of {len(steps)}"

def previous_step(steps, index):
    """Display the previous sorting step."""

    if len(steps) == 0:
        return None, index, "No sorting steps"

    # Moves backward if a previous step exists
    if index > 0:
        index -= 1

    title, stops, colour = steps[index]

    graph = draw_graph(stops, title, colour)

    return graph, index, f"Step {index + 1} of {len(steps)}"
    
# Creates the graphical user interface
with gr.Blocks() as demo:

    gr.Markdown("# Shuttle Stop Crowd Ranking")

    gr.Markdown(
        "Rank shuttle stops using Merge Sort. "
        "Enter one shuttle stop and crowd count per line."
    )

    user_input = gr.Textbox(
        label="Enter shuttle stops and crowd counts",
        placeholder="ARC, 30\nGoodes Hall, 15",
        lines=6
    )

    sort_button = gr.Button(
        "Rank Shuttle Stops",
        variant="primary"
    )

    gr.Markdown("## Merge Sort Visualization")

    gr.Markdown(
        "Blue: Processing | Yellow: Comparing | Green: Sorted"
    )

    # Stores the sorting steps and current position
    steps_state = gr.State([])
    index_state = gr.State(0)

    graph = gr.Plot(label="Sorting Visualization")

    step_number = gr.Textbox(
        label="Current Step",
        interactive=False
    )

    # Navigation buttons
    with gr.Row():
        previous_button = gr.Button("Previous")
        next_button = gr.Button("Next")

    ranking = gr.Textbox(
        label="Final Ranking",
        lines=6,
        interactive=False
    )

    recommendation = gr.Textbox(
        label="Recommendation or Error",
        interactive=False
    )

    # Connects the sorting button
    sort_button.click(
        fn=rank_stops,
        inputs=user_input,
        outputs=[
            ranking,
            recommendation,
            graph,
            steps_state,
            index_state,
            step_number
        ]
    )

    # Connects the Next button
    next_button.click(
        fn=next_step,
        inputs=[steps_state, index_state],
        outputs=[graph, index_state, step_number]
    )

    # Connects the Previous button
    previous_button.click(
        fn=previous_step,
        inputs=[steps_state, index_state],
        outputs=[graph, index_state, step_number]
    )


# Launch on Render
demo.launch(
    server_name="0.0.0.0",
    server_port=int(os.environ.get("PORT", 7860))
)