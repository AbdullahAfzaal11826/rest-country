# Country Compare CLI

This is a simple Command-Line Interface (CLI) tool built in Python. It fetches demographic, geographic, and economic data for different countries directly from the public [REST Countries API](https://restcountries.com/).

You can search for a single country or compare multiple countries side-by-side (sequentially) by providing their names as command-line arguments.

---

## How to Run

### Requirements
* Python 3.10 or newer
* An active internet connection (to fetch data from the API)

### Step-by-Step Setup

1. **Clone or download the project** to your computer.
2. **Open a terminal/command prompt** in the project folder.
3. **Install the required packages**:
   ```bash
   pip install -r requirements.txt
   ```
4. **Run the CLI**:
   * **To search for a single country**:
     ```bash
     python main.py Pakistan
     ```
   * **To compare multiple countries**:
     ```bash
     python main.py Pakistan Germany Nigeria
     ```

---

## Project Documentation
All specific project questions, including edge cases, AI usage logs, stack choices, and honest gaps, are answered in the **[ANSWERS.md](ANSWERS.md)** file at the root of this project.
