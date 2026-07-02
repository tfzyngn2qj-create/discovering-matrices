import streamlit as st
import numpy as np

st.set_page_config(page_title="Can You Make This Robot Dance?", page_icon="🤖")

st.title("🤖 Can You Make This Robot Dance?")
st.subheader("An introduction to matrix multiplication- by Mac Murray")

# -----------------------------
# Session state
# -----------------------------

if "step" not in st.session_state:
    st.session_state.step = 0

if "selected_move" not in st.session_state:
    st.session_state.selected_move = "Do nothing"

if "puzzle1_move" not in st.session_state:
    st.session_state.puzzle1_move = "Do nothing"

if "puzzle2_move" not in st.session_state:
    st.session_state.puzzle2_move = "Do nothing"

if "move1" not in st.session_state:
    st.session_state.move1 = "Do nothing"

if "move2" not in st.session_state:
    st.session_state.move2 = "Do nothing"

if "order_choice" not in st.session_state:
    st.session_state.order_choice = "Do nothing"


# -----------------------------
# Robot and transformations
# -----------------------------

robot_points = np.array([
    [0, 2],       # head
    [0, 1],       # neck
    [0, 0],       # body
    [-1.2, 1.4],  # left hand raised
    [1, 0.8],     # right hand lower
    [-0.6, -1],   # left foot
    [0.6, -1],    # right foot
])

moves = {
    "Do nothing": np.array([[1, 0], [0, 1]]),
    "Stretch sideways": np.array([[2, 0], [0, 1]]),
    "Stretch upward": np.array([[1, 0], [0, 2]]),
    "Squish sideways": np.array([[0.5, 0], [0, 1]]),
    "Flip left-right": np.array([[-1, 0], [0, 1]]),
    "Flip up-down": np.array([[1, 0], [0, -1]]),
    "Rotate 90°": np.array([[0, -1], [1, 0]]),
}


# -----------------------------
# Helper functions
# -----------------------------

def next_step():
    st.session_state.step += 1
    st.session_state.selected_move = "Do nothing"
    st.session_state.order_choice = "Do nothing"
    st.rerun()


def apply_moves(points, history):
    transformed = points.copy()
    combined_matrix = np.eye(2)

    for move_name in history:
        matrix = moves[move_name]
        transformed = transformed @ matrix.T
        combined_matrix = matrix @ combined_matrix

    return transformed, combined_matrix


def show_matrix(matrix):
    st.latex(
        rf"""
        \begin{{bmatrix}}
        {matrix[0,0]:g} & {matrix[0,1]:g} \\
        {matrix[1,0]:g} & {matrix[1,1]:g}
        \end{{bmatrix}}
        """
    )


def draw_robot(points, title="Robot"):
    min_x, max_x = points[:, 0].min(), points[:, 0].max()
    min_y, max_y = points[:, 1].min(), points[:, 1].max()

    center_x = (min_x + max_x) / 2
    center_y = (min_y + max_y) / 2

    scale = 60

    svg_points = []

    for x, y in points:
        px = 200 + scale * (x - center_x)
        py = 200 - scale * (y - center_y)
        svg_points.append((px, py))

    head = svg_points[0]
    neck = svg_points[1]
    body = svg_points[2]
    left_hand = svg_points[3]
    right_hand = svg_points[4]
    left_foot = svg_points[5]
    right_foot = svg_points[6]

    svg = f"""
    <svg width="400" height="400" viewBox="0 0 400 400">
        <rect width="400" height="400" fill="#fafafa" rx="20"/>

        <line x1="{neck[0]}" y1="{neck[1]}" x2="{body[0]}" y2="{body[1]}" stroke="black" stroke-width="6" stroke-linecap="round"/>
        <line x1="{neck[0]}" y1="{neck[1]}" x2="{left_hand[0]}" y2="{left_hand[1]}" stroke="black" stroke-width="6" stroke-linecap="round"/>
        <line x1="{neck[0]}" y1="{neck[1]}" x2="{right_hand[0]}" y2="{right_hand[1]}" stroke="black" stroke-width="6" stroke-linecap="round"/>
        <line x1="{body[0]}" y1="{body[1]}" x2="{left_foot[0]}" y2="{left_foot[1]}" stroke="black" stroke-width="6" stroke-linecap="round"/>
        <line x1="{body[0]}" y1="{body[1]}" x2="{right_foot[0]}" y2="{right_foot[1]}" stroke="black" stroke-width="6" stroke-linecap="round"/>

        <circle cx="{head[0]}" cy="{head[1]}" r="25" fill="white" stroke="black" stroke-width="6"/>
        <circle cx="{head[0]-8}" cy="{head[1]-5}" r="3" fill="black"/>
        <circle cx="{head[0]+8}" cy="{head[1]-5}" r="3" fill="black"/>
        <path d="M {head[0]-9} {head[1]+8} Q {head[0]} {head[1]+16} {head[0]+9} {head[1]+8}" stroke="black" stroke-width="3" fill="none"/>
    </svg>
    """

    st.markdown(f"### {title}")
    st.components.v1.html(svg, height=420)


def move_buttons(state_key):
    st.markdown("### Teach your robot a dance move:")

    col1, col2 = st.columns(2)

    with col1:
        if st.button("↔️ Stretch Sideways", use_container_width=True, key=f"{state_key}_sideways"):
            st.session_state[state_key] = "Stretch sideways"

        if st.button("↕️ Stretch Upward", use_container_width=True, key=f"{state_key}_upward"):
            st.session_state[state_key] = "Stretch upward"

        if st.button("⬅️➡️ Flip Left-Right", use_container_width=True, key=f"{state_key}_flip_lr"):
            st.session_state[state_key] = "Flip left-right"

    with col2:
        if st.button("⬆️⬇️ Flip Up-Down", use_container_width=True, key=f"{state_key}_flip_ud"):
            st.session_state[state_key] = "Flip up-down"

        if st.button("🔄 Rotate 90°", use_container_width=True, key=f"{state_key}_rotate"):
            st.session_state[state_key] = "Rotate 90°"

        if st.button("🤏 Squish Sideways", use_container_width=True, key=f"{state_key}_squish"):
            st.session_state[state_key] = "Squish sideways"

    st.caption(f"Current move: **{st.session_state[state_key]}**")
    return st.session_state[state_key]


# -----------------------------
# Lesson
# -----------------------------

step = st.session_state.step
st.progress((step + 1) / 10)


if step == 0:
    st.markdown("""
Meet your robot.

It wants to learn how to dance. Every button below teaches it a different move.

For now, just play. No formulas yet.
""")

    move = move_buttons("selected_move")
    transformed, matrix = apply_moves(robot_points, [move])

    col1, col2 = st.columns(2)

    with col1:
        draw_robot(robot_points, "Before")

    with col2:
        draw_robot(transformed, "After")

    st.markdown("""
Notice how the whole robot moves at once.

Every point in its body follows the same rule.
""")

    if st.button("Next", use_container_width=True):
        next_step()


elif step == 1:
    st.markdown("## Puzzle 1: Make the robot wider")

    st.markdown("""
Your first challenge:

Can you choose the move that makes the robot wider, but not taller?
""")

    move = move_buttons("puzzle1_move")
    transformed, matrix = apply_moves(robot_points, [move])

    col1, col2 = st.columns(2)

    with col1:
        draw_robot(robot_points, "Start")

    with col2:
        draw_robot(transformed, "Your robot")

    if st.button("Check", use_container_width=True):
        if move == "Stretch sideways":
            st.success("Yes! You stretched the robot in the left-right direction.")
            st.markdown("This move has a secret instruction card:")
            show_matrix(matrix)
            st.button("Next", on_click=next_step, use_container_width=True)
        else:
            st.warning("Not quite. Try a move that changes left-right distance.")


elif step == 2:
    st.markdown("## Puzzle 2: Make the robot taller")

    st.markdown("""
Now try to make the robot taller without making it wider.
""")

    move = move_buttons("puzzle2_move")
    transformed, matrix = apply_moves(robot_points, [move])

    col1, col2 = st.columns(2)

    with col1:
        draw_robot(robot_points, "Start")

    with col2:
        draw_robot(transformed, "Your robot")

    if st.button("Check", use_container_width=True):
        if move == "Stretch upward":
            st.success("Exactly! You stretched the robot in the up-down direction.")
            st.markdown("This move has a secret instruction card:")
            show_matrix(matrix)
            st.button("Next", on_click=next_step, use_container_width=True)
        else:
            st.warning("Try a move that changes height.")


elif step == 3:
    st.markdown("## Now try two dance moves in a row")

    st.markdown("""
A dance is more than one move.

Choose a first move and a second move. Your robot will do them in order.
""")

    st.markdown("### First move")
    move1 = move_buttons("move1")

    st.markdown("### Second move")
    move2 = move_buttons("move2")

    transformed, combined = apply_moves(robot_points, [move1, move2])

    col1, col2 = st.columns(2)

    with col1:
        draw_robot(robot_points, "Start")

    with col2:
        draw_robot(transformed, "After two moves")

    st.markdown("The two moves can be combined into one secret instruction card:")

    show_matrix(combined)

    st.info("This is the beginning of matrix multiplication: combining transformations into one move.")

    if st.button("Next", use_container_width=True):
        next_step()


elif step == 4:
    st.markdown("## Does order matter?")

    st.markdown("""
Try these two sequences:

1. Stretch sideways, then rotate.
2. Rotate, then stretch sideways.

Do they make the same final robot?
""")

    col_a, col_b = st.columns(2)

    with col_a:
        if st.button("Stretch → Rotate", use_container_width=True):
            st.session_state.order_choice = "Stretch → Rotate"

    with col_b:
        if st.button("Rotate → Stretch", use_container_width=True):
            st.session_state.order_choice = "Rotate → Stretch"

    if st.session_state.order_choice == "Stretch → Rotate":
        history = ["Stretch sideways", "Rotate 90°"]
    elif st.session_state.order_choice == "Rotate → Stretch":
        history = ["Rotate 90°", "Stretch sideways"]
    else:
        history = ["Do nothing"]

    transformed, combined = apply_moves(robot_points, history)

    col1, col2 = st.columns(2)

    with col1:
        draw_robot(robot_points, "Start")

    with col2:
        if st.session_state.order_choice == "Do nothing":
            draw_robot(robot_points, "Choose a sequence")
        else:
            draw_robot(transformed, st.session_state.order_choice)

    if st.session_state.order_choice != "Do nothing":
        st.markdown("Combined instruction card:")
        show_matrix(combined)

        st.warning("Changing the order can change the final robot.")

        st.markdown("""
That is why matrix multiplication is special.

Usually,

$$A \\times B \\neq B \\times A$$

Doing move A then move B is not always the same as doing move B then move A.
""")

        if st.button("Next", use_container_width=True):
            next_step()


elif step == 5:
    st.markdown("## 🤫 The Robot's Secret Instruction Cards")

    st.markdown("""
Remember all of the dance moves your robot learned?

Each dance move had a **secret instruction card**.

These instruction cards tell every point on the robot where to move.
""")

    st.latex(r"""
    \begin{bmatrix}
    a & b\\
    c & d
    \end{bmatrix}
    """)

    st.markdown("""
Every point on the robot has a pair of coordinates, (x, y):

- **x** tells where the point is left or right.
- **y** tells where the point is up or down.

The instruction card changes each point into a new point.
""")

    st.latex(r"\text{new }x = ax + by")
    st.latex(r"\text{new }y = cx + dy")

    st.info("""
In the instruction card:
            
The **top row** controls the new x-coordinate.
            
The **bottom row** controls the new y-coordinate.
""")

    st.markdown("So in this card:")

    st.latex(r"""
    \begin{bmatrix}
    a & b\\
    c & d
    \end{bmatrix}
    """)

    st.markdown("""
- **a** tells how much old **x** goes into new **x**.
- **b** tells how much old **y** goes into new **x**.
- **c** tells how much old **x** goes into new **y**.
- **d** tells how much old **y** goes into new **y**.
""")

    st.success("You are learning how to decode the robot's instruction cards.")

    if st.button("Next", use_container_width=True):
        next_step()


elif step == 6:
    st.markdown("## 🔍 What do the numbers mean?")

    st.markdown("""
The numbers inside the instruction card tell the robot how to stretch, shrink, or flip.
""")

    st.markdown("### 2 means stretch")

    st.latex(r"""
    \begin{bmatrix}
    2 & 0\\
    0 & 1
    \end{bmatrix}
    """)

    st.markdown("""
This makes:

- new x = 2x
- new y = y

So the robot becomes twice as wide.
""")

    st.divider()

    st.markdown("### 1/2 means shrink")

    st.latex(r"""
    \begin{bmatrix}
    \frac{1}{2} & 0\\
    0 & 1
    \end{bmatrix}
    """)

    st.markdown("""
This makes:

- new x = 1/2 x
- new y = y

So the robot becomes half as wide.
""")

    st.divider()

    st.markdown("### −1 means flip")

    st.latex(r"""
    \begin{bmatrix}
    -1 & 0\\
    0 & 1
    \end{bmatrix}
    """)

    st.markdown("""
This makes:

- new x = −x
- new y = y

So every point on the left moves to the right, and every point on the right moves to the left.
""")

    st.info("""
Quick memory trick:

- **2** means stretch.
- **1** means leave it alone.
- **1/2** means shrink.
- **−1** means flip.
- **0** often means “do not use that coordinate here.”
""")

    if st.button("Next", use_container_width=True):
        next_step()


elif step == 7:
    st.markdown("## 🧩 Can you read the instruction card?")

    instruction_questions = [
        {
            "matrix": r"\begin{bmatrix}2 & 0\\0 & 1\end{bmatrix}",
            "correct": "Stretch Sideways",
            "explanation": """
The top row says:

- new x = 2x

The bottom row says:

- new y = y

So every point moves twice as far left or right, while keeping the same height.
""",
        },
        {
            "matrix": r"\begin{bmatrix}1 & 0\\0 & 2\end{bmatrix}",
            "correct": "Stretch Upward",
            "explanation": """
The top row says:

- new x = x

The bottom row says:

- new y = 2y

So the robot keeps the same width, but becomes twice as tall.
""",
        },
        {
            "matrix": r"\begin{bmatrix}1 & 0\\0 & -1\end{bmatrix}",
            "correct": "Flip Up-Down",
            "explanation": """
The top row says:

- new x = x

The bottom row says:

- new y = −y

So the robot keeps its left-right position, but flips upside down.
""",
        },
    ]

    if "instruction_q" not in st.session_state:
        st.session_state.instruction_q = 0

    if "instruction_correct" not in st.session_state:
        st.session_state.instruction_correct = False

    q = instruction_questions[st.session_state.instruction_q]

    st.markdown("What dance move will this instruction card make?")
    st.latex(q["matrix"])

    answer = st.radio(
        "Choose one:",
        [
            "No Change",
            "Stretch Sideways",
            "Stretch Upward",
            "Flip Left-Right",
            "Flip Up-Down",
            "Rotate 90°",
        ],
        key=f"instruction_answer_{st.session_state.instruction_q}",
    )

    if st.button("Check", use_container_width=True):
        if answer == q["correct"]:
            st.session_state.instruction_correct = True
        else:
            st.warning("Look carefully at which coordinate is changing.")

    if st.session_state.instruction_correct:
        st.success("Exactly!")
        st.markdown(q["explanation"])

        if st.session_state.instruction_q < len(instruction_questions) - 1:
            if st.button("Next question", use_container_width=True):
                st.session_state.instruction_q += 1
                st.session_state.instruction_correct = False
                st.rerun()
        else:
            if st.button("Next", use_container_width=True):
                st.session_state.instruction_correct = False
                next_step()

elif step == 8:
    st.markdown("## 🎨 Now YOU build the instruction card!")

    build_questions = [
        {
            "question": "Which matrix would stretch the robot upward?",
            "correct": "B",
            "explanation": """
This instruction card says:

- new x = x
- new y = 2y

So the robot keeps the same width, but becomes twice as tall.
""",
        },
        {
            "question": "Which matrix would stretch the robot sideways?",
            "correct": "A",
            "explanation": """
This instruction card says:

- new x = 2x
- new y = y

So the robot becomes twice as wide, but keeps the same height.
""",
        },
        {
            "question": "Which matrix would flip the robot upside down?",
            "correct": "E",
            "explanation": """
This instruction card says:

- new x = x
- new y = −y

So the robot keeps its left-right position, but flips upside down.
""",
        },
    ]

    if "build_q" not in st.session_state:
        st.session_state.build_q = 0

    if "build_correct" not in st.session_state:
        st.session_state.build_correct = False

    q = build_questions[st.session_state.build_q]

    st.markdown(q["question"])

    choices = {
        "A": r"\begin{bmatrix}2&0\\0&1\end{bmatrix}",
        "B": r"\begin{bmatrix}1&0\\0&2\end{bmatrix}",
        "C": r"\begin{bmatrix}-1&0\\0&1\end{bmatrix}",
        "D": r"\begin{bmatrix}0&-1\\1&0\end{bmatrix}",
        "E": r"\begin{bmatrix}1&0\\0&-1\end{bmatrix}",
    }

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### Option A")
        st.latex(choices["A"])
        if st.button("Choose A", use_container_width=True, key=f"build_A_{st.session_state.build_q}"):
            st.session_state.matrix_choice = "A"
            st.session_state.build_correct = False

        st.markdown("### Option C")
        st.latex(choices["C"])
        if st.button("Choose C", use_container_width=True, key=f"build_C_{st.session_state.build_q}"):
            st.session_state.matrix_choice = "C"
            st.session_state.build_correct = False

        st.markdown("### Option E")
        st.latex(choices["E"])
        if st.button("Choose E", use_container_width=True, key=f"build_E_{st.session_state.build_q}"):
            st.session_state.matrix_choice = "E"
            st.session_state.build_correct = False

    with col2:
        st.markdown("### Option B")
        st.latex(choices["B"])
        if st.button("Choose B", use_container_width=True, key=f"build_B_{st.session_state.build_q}"):
            st.session_state.matrix_choice = "B"
            st.session_state.build_correct = False

        st.markdown("### Option D")
        st.latex(choices["D"])
        if st.button("Choose D", use_container_width=True, key=f"build_D_{st.session_state.build_q}"):
            st.session_state.matrix_choice = "D"
            st.session_state.build_correct = False

    if "matrix_choice" in st.session_state and st.session_state.matrix_choice is not None:
        st.caption(f"You chose Option {st.session_state.matrix_choice}")

        if st.button("Check", use_container_width=True, key=f"check_build_{st.session_state.build_q}"):
            if st.session_state.matrix_choice == q["correct"]:
                st.session_state.build_correct = True
            else:
                st.warning("Think about which coordinate should change, and whether it should stretch or flip.")

    if st.session_state.build_correct:
        st.success("Perfect!")
        st.markdown(q["explanation"])

        if st.session_state.build_q < len(build_questions) - 1:
            if st.button("Next question", use_container_width=True, key=f"next_build_{st.session_state.build_q}"):
                st.session_state.build_q += 1
                st.session_state.matrix_choice = None
                st.session_state.build_correct = False
                st.rerun()
        else:
            if st.button("Next", use_container_width=True, key="finish_build"):
                st.session_state.matrix_choice = None
                st.session_state.build_correct = False
                next_step()

elif step == 9:
    st.markdown("## Wow — you just discovered matrix multiplication.")

    st.markdown("""
You did not start by memorizing rows and columns.

You started by moving a robot.

Then you discovered:

- A matrix can transform a shape.
- Two matrices can be combined.
- The order of moves can matter.
- Matrix multiplication means combining transformations.
""")

    st.success("Final big idea: matrices are not just tables of numbers. They can be instructions for movement.")

    if st.button("Restart lesson", use_container_width=True):
        st.session_state.step = 0
        st.rerun()