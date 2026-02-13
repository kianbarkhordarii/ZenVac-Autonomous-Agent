
---

# 🤖 ZenVac: Autonomous Cleaning Agent

### *A Stochastic Pathfinding & Environment Sanitation Simulator*

---

## ⚡ Project Concept

**ZenVac** is a Python-based simulation of an autonomous vacuum robot. It utilizes a **Stochastic Decision-Making** algorithm to navigate a contaminated  grid. The agent operates without a pre-defined path, making real-time decisions based on its current position and environmental state until total sanitation is achieved.

---

## 🚀 Key Intelligent Features

| Feature | Logic | Outcome |
| --- | --- | --- |
| **Random Initialization** | `random.randint` | Ensures every simulation start point is unique. |
| **Environmental Scanning** | `hame_tamiz_shod` | Real-time monitoring of the grid's "Dirty" state (`#`). |
| **Autonomous Navigation** | `random.choice` | Dynamic move generation (Up, Down, Left, Right). |
| **State Transformation** | `mtx[x][y] = '.'` | Instant feedback loop from "Dirty" to "Clean". |

---

## 🛠 Technical Deep-Dive

* **Grid System:** A  matrix representing a physical space.
* **Movement Logic:** The agent detects boundaries (0 or 2) to prevent out-of-bounds errors, demonstrating **Spatial Awareness**.
* **Termination Criteria:** The simulation only ends when the environment reaches a "Zero-Dirt" state, ensuring 100% efficiency.

---

## 🕹 Operation Guide

### 📂 1. Setup

```bash
# Clone the logic
git clone https://github.com/kianbarkhordarii/ZenVac-Autonomous-Agent.git

# Enter the lab
cd ZenVac-Autonomous-Agent

```

### ⚙️ 2. Run the Simulation

```bash
python "CLEAN DIRTY PLACE.py"

```

---

## 📊 Logic Visualization

1. **Input:** A randomized grid where `#` is dirt and `.` is clean space.
2. **Process:** Agent spawns at  and starts a recursive-style cleaning loop.
3. **Output:** A step-by-step visual log of the grid being purified.

> **Fun Fact:** This is the foundational logic used in early **Roomba** prototypes and basic robotics pathfinding!

---

## 👨‍💻 Developed By

**Kian Barkhordari**

---
