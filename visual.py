import tkinter as tk
from collections import deque

# WaslNet - Network Visualization

connections = {
    "Node A": ["Node B", "Node C"],
    "Node B": ["Node A", "Node D"],
    "Node C": ["Node A", "Node D"],
    "Node D": ["Node B", "Node C"]
}

positions = {
    "Node A": (120, 100),
    "Node B": (350, 100),
    "Node C": (120, 290),
    "Node D": (350, 290)
}

failed_nodes = set()
current_path = []

def find_path(start, destination):

    if start in failed_nodes or destination in failed_nodes:
        return None

    queue = deque([[start]])
    visited = set()

    while queue:
        path = queue.popleft()
        node = path[-1]

        if node == destination:
            return path

        if node in visited:
            continue

        visited.add(node)

        for neighbor in connections[node]:
            if neighbor not in visited and neighbor not in failed_nodes:
                queue.append(path + [neighbor])

    return None

def automatic_failure_detection():
    failed = []

    for node in connections:
        if node in failed_nodes:
            failed.append(node)

    if failed:
        message = "Failed Nodes: " + ", ".join(failed)
    else:
        message = "All network nodes are active!"

    status.config(text=message)
    draw_network()
def draw_network():
    canvas.delete("all")

    # Draw connections
    for node, neighbors in connections.items():
        for neighbor in neighbors:
            if node < neighbor:
                x1, y1 = positions[node]
                x2, y2 = positions[neighbor]

                color = "gray"

                if any(
                    node in failed_nodes or neighbor in failed_nodes
                    for _ in [0]
                ):
                    color = "#bbbbbb"

                if any(
                    current_path[i] == node and
                    current_path[i + 1] == neighbor or
                    current_path[i] == neighbor and
                    current_path[i + 1] == node
                    for i in range(len(current_path) - 1)
                ):
                    color = "blue"

                canvas.create_line(
                    x1, y1, x2, y2,
                    fill=color, width=4
                )

    # Draw network nodes
    for node, (x, y) in positions.items():

        color = "#e74c3c" if node in failed_nodes else "#2ecc71"

        canvas.create_oval(
            x-35, y-35, x+35, y+35,
            fill=color, outline="white", width=2
        )

        canvas.create_text(
            x, y, text=node,
            fill="white", font=("Arial", 10, "bold")
        )


def fail_node():
    node = selected_node.get()
    failed_nodes.add(node)
    current_path.clear()

    status.config(text=node + " has FAILED!", fg="red")
    draw_network()


def recover_node():
    node = selected_node.get()
    failed_nodes.discard(node)
    current_path.clear()

    status.config(text=node + " is ACTIVE again!", fg="green")
    draw_network()


def test_route():
    current_path.clear()

    print("Failed Nodes:", failed_nodes)

    path = find_path("Node A", "Node D")

    print("Found path:", path)

    if path is None:
        status.config(
            text="No available route!",
            fg="red"
        )
    else:
        current_path.extend(path)
        status.config(
            text="Route: " + " -> ".join(path),
            fg="blue"
        )

    draw_network()

# Create application window
root = tk.Tk()
root.title("WaslNet - Decentralized Network")
root.geometry("750x800")
root.configure(bg="#f2f5f9")

title = tk.Label(
    root,
    text="WaslNet Network Simulator",
    font=("Arial", 20, "bold"),
    bg="#f2f5f9",
    fg="#174a8b"
)
title.pack(pady=15)

canvas = tk.Canvas(
    root,
    width=500,
    height=400,
    bg="white",
    highlightthickness=0
)
canvas.pack(pady=10)

selected_node = tk.StringVar(value="Node B")

menu = tk.OptionMenu(
    root, selected_node,
    "Node A", "Node B", "Node C", "Node D"
)
menu.pack(pady=5)

tk.Button(
    root, text="Disable Node",
    command=fail_node,
    bg="#e74c3c", fg="white",
    width=20
).pack(pady=4)

tk.Button(
    root, text="Recover Node",
    command=recover_node,
    bg="#27ae60", fg="white",
    width=20
).pack(pady=4)

tk.Button(
    root, text="Find Alternative Route",
    command=test_route,
    bg="#2471a3", fg="white",
    width=25
).pack(pady=8)

status = tk.Label(
    root,
    text="Network is ready!",
    font=("Arial", 12, "bold"),
    bg="#f2f5f9"
)
status.pack(pady=10)

draw_network()
root.mainloop()
