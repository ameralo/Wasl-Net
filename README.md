WaslNet – Network Simulator

Overview

WaslNet is a Python-based network simulation project designed to demonstrate basic network connectivity, node failure, recovery, and alternative path discovery.

The project provides a graphical interface that allows users to simulate network failures and observe how the network responds.

Features

* Network Visualization: Displays four interconnected network nodes.
* Node Failure Simulation: Allows users to disable selected nodes.
* Node Recovery: Restores disabled nodes to active status.
* Alternative Path Discovery: Uses Breadth-First Search (BFS) to find an available route between Node A and Node D.
* Network Status: Displays active and failed nodes.
* Visual Feedback: Uses colors to represent node status and available routes.

Technologies Used

* Python
* Tkinter
* Collections (Deque)
* Breadth-First Search (BFS)

Network Topology

The simulated network consists of four nodes:

* Node A
* Node B
* Node C
* Node D

Each node is connected to two neighboring nodes, creating alternative paths between the source and destination.

How to Run

1. Install Python 3.
2. Clone this repository:

git clone https://github.com/ameralo/Wasl-Net.git

3. Navigate to the project folder:

cd Wasl-Net

4. Run the graphical simulator:

python visual.py

To run the command-line version:

python main.py

Project Structure

Wasl-Net/
│
├── main.py
├── visual.py
└── README.md

Purpose

This project demonstrates fundamental networking concepts, including network topology, node availability, failure simulation, and path discovery.

⸻

Project Name: WaslNet
Language: Python
Interface: Tkinter