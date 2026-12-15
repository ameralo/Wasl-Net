# WaslNet Project
# Decentralized Network Simulation

nodes = ["Node A", "Node B", "Node C", "Node D"]

connections = {
    "Node A": ["Node B", "Node C"],
    "Node B": ["Node A", "Node D"],
    "Node C": ["Node A", "Node D"],
    "Node D": ["Node B", "Node C"]
}

print("===== WaslNet Network =====")

for node in nodes:
    print(node, "connected to:", connections[node])


    # Fault Tolerance Test

failed_node = "Node B"

print("\n===== Failure Simulation =====")
print(f"{failed_node} has failed!")

print("\nRemaining Network:")

for node in nodes:
    if node != failed_node:
        active_connections = [
            connection
            for connection in connections[node]
            if connection != failed_node
        ]

        print(node, "connected to:", active_connections)

        # Automatic Node Failure Detection

print("\n===== Node Health Check =====")

failed_nodes = ["Node B"]

for node in nodes:
    if node in failed_nodes:
        print(node, "STATUS: FAILED")
    else:
        print(node, "STATUS: ACTIVE")

        # Alternative Path Detection

from collections import deque

def find_path(start, destination, failed_nodes):
    queue = deque([[start]])
    visited = set()

    while queue:
        path = queue.popleft()
        current_node = path[-1]

        if current_node == destination:
            return path

        if current_node in visited:
            continue

        visited.add(current_node)

        for neighbor in connections[current_node]:
            if neighbor not in visited and neighbor not in failed_nodes:
                queue.append(path + [neighbor])

    return None


print("\n===== Alternative Path Test =====")

start = "Node A"
destination = "Node D"

path = find_path(start, destination, failed_nodes)

if path:
    print("Alternative path found:")
    print(" -> ".join(path))
else:
    print("No available path found.")

    # Automatic Failure Detection

def detect_failed_nodes():
    print("\n===== Automatic Failure Detection =====")

    for node in nodes:
        if node == failed_node:
            print(f"WARNING: {node} is DOWN!")
        else:
            print(f"{node} is ACTIVE")

    print("=======================================")


# Run automatic detection
detect_failed_nodes()