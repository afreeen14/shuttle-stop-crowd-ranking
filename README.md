# Shuttle Stop Crowding Ranking- Merge Sort

## Problem Description

Campus shuttle stops are ranked based on the number of people waiting at each stop to determine where an extra shuttle bus is needed the most.

## Algorithm Selection

Merge Sort seemed suitable as it sorts data efficiently by dividing it into smaller lists and merging them in order. It has a time complexity of O(n log n). The shuttle stops can be sorted in descending order according to their crowd counts, placing the busiest shuttle stop first.

**Assumptions and Preconditions**

Merge Sort does not require the input data to be sorted beforehand. However the following conditions must be met:

- **Shuttle stop names:** Each stop must have name. The application checks for empty names.
- **Crowd counts:** Each count should be a non-negative integer. The application rejects negative, decimal and non-numeric values.
- **Input size:** At least one shuttle stop must be entered. The application checks that the list is not empty.

If any of these conditions are not met, the application displays an error message.

Stops with equal crowd counts retain their original order.

**Visualization**

The application shows the splitting, comparison and merging stages of Merge Sort.

Blue: Stops being processed

Yellow: Stops being compared

Green: Stops in their final sorted positions

The final result recommends the shuttle stop with the largest crowd. If all crowd counts are zero, the application indicates that no extra shuttle is needed.

## Demo video/gif/screenshot of test

**Merge Sort Demonstration**

The following screenshots show how Merge Sort divides, compares and merges shuttle stops to rank them from the highest to lowest crowd count.

![Merge Sort Visualization.png](Shuttle%20Stop%20Crowding%20Ranking-%20Merge%20Sort/Merge_Sort_Visualization.png)

![Merge Sort Visualization.png](Shuttle%20Stop%20Crowding%20Ranking-%20Merge%20Sort/Merge_Sort_Visualization%201.png)

![Merge Sort Visualization.png](Shuttle%20Stop%20Crowding%20Ranking-%20Merge%20Sort/Merge_Sort_Visualization%202.png)

![Merge Sort Visualization.png](Shuttle%20Stop%20Crowding%20Ranking-%20Merge%20Sort/Merge_Sort_Visualization%203.png)

![Merge Sort Visualization.png](Shuttle%20Stop%20Crowding%20Ranking-%20Merge%20Sort/Merge_Sort_Visualization%204.png)

**Testing and Verification**

I tested the application with normal inputs, edge cases and invalid inputs to make sure that Merge Sort and input validation works correctly.

The table below summarizes the testing results.

| Test | Expected result | Actual result | Status |
| --- | --- | --- | --- |
| Unsorted list | Descending order | Descending order | Pass |
| Already sorted | Order should remain unchanged | Order unchanged | Pass |
| Reverse sorted | Descending order | Descending order | Pass |
| Equal counts | Preserve original order of ties | Original order preserved | Pass |
| Single stop | Return the same stop | Same stop returned | Pass |
| Zero counts | No extra shuttle needed | Correct recommendation | Pass |
| Negative count | Should reject negative count | Error displayed | Pass |
| Non-integer count | Should reject decimal count | Error displayed | Pass |
| Empty input | Should reject empty input | Error displayed | Pass |
| Incorrect format | Should reject incorrect format | Error displayed | Pass |

**Testing screenshots**

The following show selected test cases to demonstrate that the application correctly handles normal inouts, edge cases and invalid inputs:

**Test 4:** Equal Crowd Counts

![Merge Sort Visualization.png](Shuttle%20Stop%20Crowding%20Ranking-%20Merge%20Sort/Merge_Sort_Visualization%205.png)

![Final Ranking.png](Shuttle%20Stop%20Crowding%20Ranking-%20Merge%20Sort/Final_Ranking.png)

**Test 6**: Zero crowd counts

![Merge Sort Visualization.png](Shuttle%20Stop%20Crowding%20Ranking-%20Merge%20Sort/Merge_Sort_Visualization%206.png)

![Final Ranking.png](Shuttle%20Stop%20Crowding%20Ranking-%20Merge%20Sort/Final_Ranking%201.png)

**Test 8:** Non-integer crowd count

![Merge Sort Visualization.png](Shuttle%20Stop%20Crowding%20Ranking-%20Merge%20Sort/Merge_Sort_Visualization%207.png)

## Problem Breakdown & Computational Thinking

**Decomposition**

- Collect shuttle stop names and crowd counts
- Validate the user input
- Divide the list into smaller sublists
- Compare and merge the sublists in descending order
- Display the ranked stops and recommend where an extra shuttle is needed.

**Pattern Recognition**

Merge sort repeatedly divides the list into two smaller sublists until each contains one element. It then repeatedly compares crowd counts and merges the sublists in descending order.

**Abstraction**

Only relevant information such as shuttle stop names, crowd counts, comparisons and merging steps is displayed. Unnecessary details about how the code works behind the scenes are hidden from the user.

**Algorithm Design**

The user enters shuttle stop names and crowd counts through the Gradio interface. The input is validated and stored as a list of tuples containing the stop name and crowd count. Merge Sort processes the list and the interface displays the sorting steps, final ranking and the recommended shuttle stop.


### **Flowchart**

```mermaid
flowchart TD
  A([Start]) --> B[/Enter stop names and crowd counts/]
  B --> C{Is the input valid?}
  C -- No --> D[Show error message]
  D --> B
  C -- Yes --> E[Split the list into smaller lists]
  E --> F{One item per list?}
  F -- No --> E
  F -- Yes --> G[Compare crowd counts]
  G --> H[Merge from largest to smallest]
  H --> I{All lists merged?}
  I -- No --> G
  I -- Yes --> J[/Display ranked shuttle stops/]
  J --> K[Recommend shuttle stop]
  K --> L([End])
  
```

## Steps to Run

**Requirements:**

- Python 3
- Gradio
- Matplotlib

**How to run the Application**

1. Download the files from the GitHub repository
2. Install the required packages using: `pip install -r requirements.txt`
3. Run the python application using:`python app.py`
4. Open the local URL displayed in the console.
5. Enter the shuttle stop names and crowd counts.
6. Click Rank Shuttle Stops
7. Use Previous and Next buttons to explore the sorting process.
8. View the final ranking and shuttle recommendation.

## Render Link

https://shuttle-stop-crowd-ranking.onrender.com

## Author & AI Acknowledgment

Name: Afreen Khan

Course: CISC 121

**AI Acknowledgment:** 

**ChatGPT** was used to receive assistance with developing draw_graph() function using Matplotlib, including creating horizontal bar charts, displaying crowd counts and using different colours to represent the splitting, comparison, merging and final sorting stages. 

It also helped me understand and implement Gradio components such as gr.Blocks() as demo, gr.Markdown(), gr.Textbox(), gr.Button(), gr.Plot() and gr.State(). It assisted with connecting the button to Python functions and developing the Previous and Next controls to display each stage of Merge Sort.

I ran the code in **Thonny**, tested different inputs, checked the visualizations and compared the actual results with the expected results. I reviewed the generated suggestions and made adjustments where necessary.

**Notion AI** was used to help organize my algorithm steps and format them as a Mermaid flowchart.
