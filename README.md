# 🔐 Mystery Escape Game

A simple, interactive text-based escape room game built with Python. You wake up in a locked room and must find the hidden key to escape.

## 📖 Description

In this terminal-based escape room, you are trapped in a locked room. By exploring your surroundings, you must find a hidden key and use it to unlock the door. You interact with the game by typing numbers in the terminal, and the game runs in a loop until you escape or choose to quit.

## ✨ Features

- **Command-Line Interface:** Play by typing `1`, `2`, or `3` in the terminal.
- **Simple Puzzle Solving:** Search the room, find the hidden key, and use it on the door.
- **Game State Tracking:** The game remembers whether you have found the key (`has_key`) and changes the result of your actions accordingly.
- **Input Validation:** Invalid choices show an error message and let you try again. Extra spaces around your input are ignored.
- **Replay Option:** After escaping, you can choose to play again or exit.
- **Graceful Exit:** Pressing `Ctrl+C` exits the game with a friendly message instead of showing an error.
- **Clean Code Structure:** Game logic is split into separate functions (`show_intro`, `show_menu`, `play_room`, `ask_play_again`, `main`).
- **No External Dependencies:** Uses only the Python standard library.
- **Score System (v1.1):** You start with 100 points. Each valid move costs 5 points, and finding the key gives a 20-point bonus. A final score and rank are shown after you escape.

## 🚀 How to Run

### Prerequisites

- **Python 3.x** installed on your system.

Check if Python is installed by opening your terminal (or Command Prompt on Windows) and typing:

```bash
python --version
```

If you see a version number like `Python 3.10.4`, you are good to go. If you get an error, follow the installation steps below.

### Installing Python (if not installed)

1. Go to the official Python website: [python.org/downloads](https://www.python.org/downloads/)
2. Download the latest version for your operating system (Windows, macOS, or Linux).
3. ⚠️ **Important for Windows users:** During installation, check the box **"Add Python to PATH"** at the bottom of the installer window. This is required to run Python from the terminal.

### Step-by-Step Execution

1. **Download the project**

   If you have Git installed, clone the repository:

   ```bash
   git clone https://github.com/Ilia-ID59/mystery_escape_game.git
   ```

   Or download the ZIP file and extract it.

2. **Open your terminal**

   - **Windows:** Press `Win + R`, type `cmd`, and press Enter (or search for "Command Prompt").
   - **macOS:** Press `Cmd + Space`, type `Terminal`, and press Enter.
   - **Linux:** Press `Ctrl + Alt + T`.

3. **Navigate to the project folder**

   ```bash
   cd path/to/your/project-folder
   ```

   > 💡 **Tip:** Type `cd ` and then drag and drop the folder into the terminal window to auto-fill the path.

4. **Run the game**

   ```bash
   python starter.py
   ```

   > **Note:** If `python` doesn't work, try `python3 starter.py`.

## 🎮 How to Play

1. When the game starts, you will see a menu of actions:
   - `1` - Check the door
   - `2` - Look under the table
   - `3` - Look at the window
2. Type the number of your choice and press Enter.
3. Search under the table to find the key. The door stays locked until you have it.
4. Once you have the key, choose **Check the door** to escape.
5. After escaping, type `y` to play again or `n` to exit.

> The window is just part of the room. It is too high to reach and does not help you escape.

## 📸 Screenshots

> Replace the image path below with your own screenshot of the game running in the terminal.

![Game Screenshot](image_and_video/screenshots_2.jpg)

Example of the game output:

```text
==============================
     MYSTERY ESCAPE GAME
==============================

You wake up in a locked room.
You need to find a way to escape.
You start with 100 points. Every move costs 5 points.

What do you want to do?
1. Check the door
2. Look under the table
3. Look at the window
Choose 1, 2, or 3: 2

You found a small key! (+20 points)
Score: 115

What do you want to do?
1. Check the door
2. Look under the table
3. Look at the window
Choose 1, 2, or 3: 1

You use the key.
The door opens!
 Congratulations for Your good escaped!

--------- RESULT ---------
Moves used : 2
Final score: 110
Rank       : Master Escaper
--------------------------

Play again? (y/n): n
Thank you for playing!
```

## 🛠️ Technologies Used

- Python 3 (Standard Library only)

## 👥 Contributors

- **Your Name** - [GitHub Profile](https://github.com/Ilia-ID59)