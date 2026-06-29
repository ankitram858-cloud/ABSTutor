import os
import json
import sys
import tempfile
import subprocess
from pathlib import Path
from datetime import datetime, date

# Path for the progress persistence file
PROGRESS_FILE = Path(__file__).parent / "progress.json"

class ProgressManager:
    def __init__(self):
        self.default_data = {
            "student_name": "Python Learner",
            "difficulty": "Beginner",
            "completed_chapters": {},  # "chapter_id": "Not started" | "In progress" | "Mastered"
            "quiz_scores": {},         # "chapter_id": score (0-100)
            "points": 0,
            "streak": 0,
            "last_active": "",         # "YYYY-MM-DD"
            "unlocked_badges": []      # list of unlocked badge strings
        }
        self.data = self.load_progress()

    def load_progress(self):
        if PROGRESS_FILE.exists():
            try:
                with open(PROGRESS_FILE, "r") as f:
                    data = json.load(f)
                    # Merge with defaults in case of missing keys
                    for k, v in self.default_data.items():
                        if k not in data:
                            data[k] = v
                    return data
            except Exception:
                return self.default_data.copy()
        return self.default_data.copy()

    def save_progress(self):
        try:
            with open(PROGRESS_FILE, "w") as f:
                json.dump(self.data, f, indent=4)
        except Exception as e:
            print(f"Error saving progress: {e}", file=sys.stderr)

    def reset_progress(self):
        self.data = self.default_data.copy()
        self.save_progress()

    def update_streak(self):
        today_str = str(date.today())
        last_active_str = self.data.get("last_active", "")
        
        if not last_active_str:
            self.data["streak"] = 1
        else:
            try:
                last_active = datetime.strptime(last_active_str, "%Y-%m-%d").date()
                delta = date.today() - last_active
                if delta.days == 1:
                    self.data["streak"] += 1
                elif delta.days > 1:
                    self.data["streak"] = 1
            except ValueError:
                self.data["streak"] = 1
                
        self.data["last_active"] = today_str
        self.check_badges()
        self.save_progress()

    def add_points(self, points):
        self.data["points"] = self.data.get("points", 0) + points
        self.check_badges()
        self.save_progress()

    def mark_chapter_status(self, chapter_id, status):
        self.data["completed_chapters"][chapter_id] = status
        self.check_badges()
        self.save_progress()

    def save_quiz_score(self, chapter_id, score_percent):
        current_best = self.data["quiz_scores"].get(chapter_id, 0)
        if score_percent > current_best:
            self.data["quiz_scores"][chapter_id] = score_percent
            
            # Auto master status if score >= 75%
            if score_percent >= 75:
                self.mark_chapter_status(chapter_id, "Mastered")
                self.add_points(100)  # Master bonus
            else:
                self.mark_chapter_status(chapter_id, "In progress")
                self.add_points(20)   # Practice bonus
                
        self.update_streak()
        self.save_progress()

    def check_badges(self):
        badges = set(self.data.get("unlocked_badges", []))
        
        # Streak Badges
        streak = self.data.get("streak", 0)
        if streak >= 3:
            badges.add("🔥 Consistent Coder (3 Day Streak)")
        if streak >= 7:
            badges.add("⚡ Automator (7 Day Streak)")
            
        # Point Badges
        points = self.data.get("points", 0)
        if points >= 500:
            badges.add("🌱 Python Sprout (500 pts)")
        if points >= 1500:
            badges.add("🚀 Script Wizard (1500 pts)")
        if points >= 4000:
            badges.add("👑 Boring Stuff Slayer (4000 pts)")
            
        # Completion Badges
        mastered_count = sum(1 for status in self.data["completed_chapters"].values() if status == "Mastered")
        if mastered_count >= 1:
            badges.add("🆕 First Steps (1st Mastered Chapter)")
        if mastered_count >= 5:
            badges.add("🔧 Toolmaker (5 Mastered Chapters)")
        if mastered_count >= 15:
            badges.add("🤖 Automation Master (15 Mastered Chapters)")
        if mastered_count >= 25:
            badges.add("🎓 Graduate (25 Mastered Chapters)")
            
        self.data["unlocked_badges"] = list(badges)


def safe_exec(code_str: str, timeout_seconds: float = 3.0) -> dict:
    """
    Executes code_str in a restricted, isolated subprocess.
    Returns dict: {'stdout': str, 'stderr': str, 'error': bool, 'timeout': bool}
    """
    # Simple block list to catch obvious safety issues in a student context
    blocked_keywords = [
        "subprocess", "shutil", "os.system", "os.popen", "os.spawn", 
        "os.fork", "os.kill", "os.exec", "sys.exit", "eval(", "exec(", 
        "__builtins__", "urllib", "requests"
    ]
    for kw in blocked_keywords:
        if kw in code_str:
            return {
                "stdout": "",
                "stderr": f"Security Block: Use of '{kw}' is restricted for safety reasons in the online playground.",
                "error": True,
                "timeout": False
            }

    # Write code to a temp file
    with tempfile.NamedTemporaryFile(suffix=".py", delete=False, mode="w", encoding="utf-8") as temp_file:
        temp_file.write(code_str)
        temp_file_path = temp_file.name

    try:
        # Run code as a separate process
        # We redirect stdin to DEVNULL and capture stdout/stderr
        result = subprocess.run(
            [sys.executable, temp_file_path],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            stdin=subprocess.DEVNULL,
            timeout=timeout_seconds,
            text=True,
            encoding="utf-8"
        )
        return {
            "stdout": result.stdout,
            "stderr": result.stderr,
            "error": result.returncode != 0,
            "timeout": False
        }
    except subprocess.TimeoutExpired:
        return {
            "stdout": "",
            "stderr": f"Execution Timed Out: Code exceeded the {timeout_seconds}s limit. Watch out for infinite loops!",
            "error": True,
            "timeout": True
        }
    except Exception as e:
        return {
            "stdout": "",
            "stderr": f"Execution Error: {str(e)}",
            "error": True,
            "timeout": False
        }
    finally:
        # Clean up temp file
        if os.path.exists(temp_file_path):
            try:
                os.remove(temp_file_path)
            except Exception:
                pass


class TutorHelper:
    @staticmethod
    def ask(query: str) -> str:
        query_lower = query.lower()
        
        # FAQ Database
        faqs = {
            "syntaxerror": (
                "### Understanding SyntaxError\n\n"
                "A **SyntaxError** is like a grammar mistake in English. It means Python doesn't understand "
                "the structure of your code. Common causes include:\n"
                "- Missing parentheses `()` on function calls like `print()`.\n"
                "- Missing colons `:` at the end of `if`, `for`, `while`, or `def` statements.\n"
                "- Mismatched or unclosed quotes (`'hello\"` or `'hello`).\n\n"
                "**Tip:** Look at the line number mentioned in the error. The mistake is almost always on that line "
                "or the line immediately preceding it."
            ),
            "indentationerror": (
                "### Indentation Errors\n\n"
                "Python uses indentation (blank spaces at the start of a line) to group blocks of code. "
                "An **IndentationError** occurs if you:\n"
                "- Forget to indent code inside a loop, `if` statement, or function.\n"
                "- Mix spaces and tabs (stick to using the TAB key or spaces consistently; Streamlit's editor uses spaces).\n"
                "- Indent code that shouldn't be indented."
            ),
            "nameerror": (
                "### Understanding NameError\n\n"
                "A **NameError** means you are trying to use a variable or function name that has not been defined yet.\n"
                "- **Did you spell it correctly?** Python is case-sensitive: `myVar` and `myvar` are different.\n"
                "- **Did you define it after using it?** Variables must be assigned a value *before* you read them.\n"
                "- **Is it a missing quote?** If you meant a string text, make sure it is in quotes. For example, "
                "`print(hello)` will raise a NameError, but `print('hello')` works!"
            ),
            "typeerror": (
                "### Understanding TypeError\n\n"
                "A **TypeError** happens when an operation is applied to an object of an inappropriate type.\n"
                "- **Adding string and integer:** `print('I am ' + 29 + ' years old')` fails. Use str(29) to convert it first: "
                "`print('I am ' + str(29) + ' years old')`.\n"
                "- **Calling a non-function:** If you reassign `print = 5`, you can no longer call `print()`!"
            ),
            "difference between = and ==": (
                "### The Difference Between `=` and `==`\n\n"
                "- `=` is the **Assignment Operator**. It is used to store a value inside a variable. "
                "For example: `spam = 42` (stores 42 in spam).\n"
                "- `==` is the **Comparison Operator** (equal to). It checks if two values are equal and evaluates to `True` or `False`. "
                "For example: `spam == 42` checks if spam is 42."
            ),
            "loop": (
                "### Loops in Python (`for` and `while`)\n\n"
                "- Use a **`while` loop** if you want to repeat code as long as a condition is `True`. Make sure the condition eventually becomes `False`, or you'll get an infinite loop!\n"
                "- Use a **`for` loop** (usually with `range()`) when you want to repeat code a specific number of times. For example:\n"
                "```python\n"
                "for i in range(5):\n"
                "    print(f'Iteration {i}')\n"
                "```"
            ),
            "list": (
                "### Working with Lists\n\n"
                "Lists are ordered, mutable collections of values. They are defined using square brackets `[]`:\n"
                "```python\n"
                "my_list = ['apples', 'bananas', 'cherries']\n"
                "```\n"
                "- Access items by index: `my_list[0]` is `'apples'` (indexes start at 0).\n"
                "- Negative index: `my_list[-1]` gets the last item.\n"
                "- Modify: `my_list[1] = 'blueberries'`\n"
                "- Add: `my_list.append('date')`"
            ),
            "regex": (
                "### Regular Expressions (Chapter 9)\n\n"
                "Regular expressions (regex) let you search for text patterns rather than exact words. In Python, use the `re` module:\n"
                "```python\n"
                "import re\n"
                "phone_regex = re.compile(r'\\d{3}-\\d{3}-\\d{4}')\n"
                "match = phone_regex.search('Call me at 415-555-4242.')\n"
                "if match:\n"
                "    print(f'Found phone number: {match.group()}')\n"
                "```\n"
                "- `\\d` represents a digit (0-9).\n"
                "- `{3}` means exactly three times."
            ),
            "file": (
                "### Reading and Writing Files (Chapter 10 & 11)\n\n"
                "Use python's `pathlib` module for modern, cross-platform file path management:\n"
                "```python\n"
                "from pathlib import Path\n"
                "my_file = Path('my_data.txt')\n"
                "# Writing\n"
                "my_file.write_text('Hello, files!')\n"
                "# Reading\n"
                "content = my_file.read_text()\n"
                "print(content)\n"
                "```"
            )
        }
        
        # Simple keyword matching logic
        matches = []
        for kw, ans in faqs.items():
            if kw in query_lower:
                matches.append(ans)
                
        if matches:
            return "\n\n---\n\n".join(matches)
        else:
            return (
                "### I'm here to help!\n\n"
                "I couldn't find a direct match for your question. Try asking about:\n"
                "- **SyntaxError**, **NameError**, **TypeError**, or **IndentationError**\n"
                "- **loops**, **lists**, **regex** (regular expressions), or **files**\n"
                "- **difference between = and ==**\n\n"
                "Or, consult the official book at [automatetheboringstuff.com/3e/](https://automatetheboringstuff.com/3e/) for deep explanations."
            )
