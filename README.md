# 🔐 Mystery Escape Game

A simple, interactive text-based adventure game built with Python. You wake up in a locked room and must find a way to escape by exploring your surroundings and finding hidden items.

## 📖 Description
In this terminal-based escape room, you are trapped in a locked room. You need to figure out how to get out. By interacting with the environment (checking the door, looking under the table, and inspecting the window), you must find the hidden key to unlock the door and escape. The game handles your choices through a simple command-line interface.

## ✨ Features
- **Command-Line Interface:** Interact with the game simply by typing numbers in the terminal.
- **Simple Puzzle Solving:** Explore the room and find hidden items to progress.
- **Logic & Loops:** Uses Python `while` loops and `if/else` conditions to manage game state and player choices.
- **Game Over State:** The game ends if you make an invalid choice, adding a bit of challenge.

## 🚀 How to Run
### Prerequisites
- **Python 3.x** installed on your system.

**Check if Python is installed:**

Open your terminal (or Command Prompt on Windows) and type:

```bash
python --version
```

If you see a version number like `Python 3.10.4`, you are good to go. If you get an error, follow the installation steps below.

### Installing Python (if not installed)
1. Go to the official Python website: [python.org/downloads](https://www.python.org/downloads/)
2. Download the latest version for your OS (Windows, macOS, or Linux).
3. ⚠️ **Important for Windows users:** During installation, check the box that says **"Add Python to PATH"** at the bottom of the installer window. This is crucial for running Python from the terminal.

### Step-by-Step Execution
1. **Download the project**

If you have Git installed, clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
```

Or simply download the ZIP file and extract it.

2. **Open your terminal**
   
- **Windows:** Press `Win + R`, type `cmd`, and press Enter (or search for "Command Prompt").
- **macOS:** Press `Cmd + Space`, type `Terminal`, and press Enter.
- **Linux:** Press `Ctrl + Alt + T`.

1. **Navigate to the project folder**

Use the `cd` command to go to the folder where the game file is located:

```bash
cd path/to/your/project-folder
```

> 💡 **Tip:** Type `cd ` and then drag and drop the folder into the terminal window to auto-fill the path.

2. **Run the game**

```bash
python starter.py
```

> **Note:** If `python` doesn't work, try `python3 starter.py`.

## 🎮 How to Play

1. Once the game starts, you will see a list of actions in the terminal.
2. Type the number corresponding to your choice (e.g., `1`, `2`, or `3`) and press Enter.
3. Explore different options to find hidden items. If you make a wrong choice, the game might end, so choose wisely!
4. Your main goal is to **find the key and open the door**.

## 🛠️ Technologies Used
- Python 3 (Standard Library only)