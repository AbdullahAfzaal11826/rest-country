# ANSWERS.md

## 1. How to Run

To run this project on a fresh machine, follow these steps:

### Requirements
*   **Python 3.10+** (Make sure Python is added to your system PATH)
*   An active internet connection.

### Steps
1.  Open your terminal or command prompt in the directory containing the project files.
2.  Install the required `requests` library by running:
    ```bash
    pip install -r requirements.txt
    ```
3.  Run the CLI using python:
    *   To get information for a single country:
        ```bash
        python main.py Pakistan
        ```
    *   To compare multiple countries:
        ```bash
        python main.py Pakistan Germany Nigeria
        ```

No API key or registration is needed to run the script.

---

## 2. Stack Choice

For this task, I picked **Python** along with the **requests** library.
*   **Why I chose it:** Python is incredibly simple and doesn't require a compilation step. I can run and test code changes instantly. The `requests` library is clean, readable, and handles HTTP network requests, timeouts, and JSON parsing with very few lines of code. It keeps the project lightweight and simple.
*   **What would have been a worse choice:** A worse choice would be **Java Spring Boot**. Spring Boot is complete overkill for a simple CLI HTTP utility. It requires setting up Maven/Gradle build configurations, creates massive directory structures, and generates hundreds of lines of boilerplate code and annotations just to make a basic GET request and print the output. It would take much longer to set up, build, and run on a fresh machine.

---

## 3. One Real Edge Case

*   **File:** [main.py](file:///c:/Users/a.afzaal/Desktop/Python/main.py)
*   **Line Numbers:** [Lines 34 to 36](file:///c:/Users/a.afzaal/Desktop/Python/main.py#L34-L36)

```python
if not country_list:
    print(f"Error: no data returned for '{name}'")
    return None
```

*   **What this handles:** The REST Countries API occasionally returns a successful HTTP `200 OK` response but with an empty list `[]` instead of an HTTP `404` status when a country name is extremely close to a valid query but matches nothing, or under specific query parameters.
*   **Without this handling:** The script would attempt to access `country_list[0]` on line 38. If the list is empty, this would raise an `IndexError: list index out of range` and crash the program with a traceback. Adding this check returns `None` gracefully and prints a clean error message, keeping the program running.

---

## 4. AI Usage

I used **Claude AI** to help me build this project.
*   **What I asked & what it gave:** I asked Claude to help me structure the initial code layout for requesting data from the REST Countries API. I also used Claude to help me track my project files, keep everything organized, and make sure I didn't lose progress while structuring my functions.
*   **What I changed & why:** 
    The initial code Claude suggested had `sys.exit(1)` inside the `get_country` function whenever a request failed, timed out, or a country wasn't found. This was a critical issue for multi-country comparison. For example, if I ran `python main.py Pakistan Unknown Germany`, the moment the program fetched `Unknown`, it would crash and exit entirely, never fetching or displaying the data for `Germany`. 
    
    I changed this behavior so that `get_country` prints a warning and returns `None` instead of exiting. In the `compare` loop on lines 59-66, I added a check to skip the country if `c` is `None` and print a separator, allowing the script to continue fetching the remaining valid countries in the argument list.

---

## 5. Honest Gap

*   **What isn't good enough:** The way the CLI outputs comparative data is currently vertical and sequential. When comparing three or four countries, you have to scroll up and down in the terminal to compare population, area, or region. It is hard to compare them side-by-side.
*   **How I would fix it with another day:** I would install a Python library like `rich` or `tabulate` and rewrite the comparison output to render a beautifully aligned horizontal table. Each country would be a column, and the metrics would be rows, allowing the user to compare all attributes at a glance.
