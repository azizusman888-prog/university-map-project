# 🗺️ GIKI Navigator – Shortest Path Finder

## 📌 Overview
GIKI Navigator is a Python-based graph navigation system that calculates the shortest path between locations inside a university campus. It uses **Dijkstra’s Algorithm** to find the minimum travel time between nodes (locations).

This project simulates a real-world routing system similar to Google Maps but on a smaller campus scale.

---

## ⚙️ Features
- Interactive command-line interface
- Displays all available campus locations
- User selects start and destination points
- Computes shortest path using **Dijkstra’s Algorithm**
- Outputs:
  - Optimal route
  - Total travel time in minutes

---

## 🧠 Concepts Used
- Graph Data Structures (Adjacency List)
- Dijkstra’s Shortest Path Algorithm
- User Input Validation
- Python Dictionaries & Loops
- Basic Algorithm Design

---

## 🏗️ Project Structure

Each location is treated as a node, and travel time between locations is treated as weighted edges in a graph.

---

## ▶️ How to Run
1. Clone the repository:
```bash
git clone https://github.com/your-username/giki-navigator.git
python main.py

EXAMPLE OUTPUT:
========== GIKI NAVIGATOR ==========
Select locations by number

Enter START location number: 1
Enter DESTINATION number: 5

🔍 Calculating shortest route...
✅ Shortest Path Found:
Main Gate → Gicafe → Faculty of CS and EE → Faculty of Basic Sciences
⏱️ Total Travel Time: 10 minutes
