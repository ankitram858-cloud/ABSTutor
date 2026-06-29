# ABSTutor (Automate the Boring Stuff Tutor)

ABSTutor is an interactive, beautiful, web-based Python tutoring companion designed for beginners. It follows the syllabus and practical philosophy of Al Sweigart's book **"Automate the Boring Stuff with Python, 3rd Edition"**.

This project provides interactive chapter reviews, custom learning objectives, concept summaries, flashcards, quizzes, coding exercises with validation checks, and a safe code playground—all running 100% offline.

---

## Key Features

1. **Dashboard & Gamification**: Track your daily learning streak, total points, unlocked badges, and overall mastery rate. Check out the Daily Challenge and use the concept search to find topics.
2. **Interactive Chapters**: Access all 27 chapters (Introduction, Chapters 1–24, and Appendices A & B) containing custom objectives and summaries.
3. **Practice Quizzes**: Test your knowledge with 6 interactive questions per chapter, including multiple-choice, fill-in-the-blanks, and code debugging. Get immediate feedback and explanations.
4. **Code Playground**: Run Python scripts in a safe, isolated local sandbox (with a 3-second timeout protection).
5. **Practice Exercises**: Complete guided mini-projects and verify your script accuracy using the built-in "Test My Solution" validation framework.
6. **Flashcards**: Review terms and definitions with simple flip cards.
7. **Tutor Helper Chat**: Get quick answers to common Python errors (`SyntaxError`, `NameError`, etc.) and concepts (loops, lists, files).

---

## Getting Started

### Prerequisites

You only need Python 3.8+ installed on your computer.

### Installation

1. Clone or copy this repository to your computer:
   ```bash
   git clone <repository-url>
   cd abstutor
   ```

2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Launch the Streamlit application:
   ```bash
   streamlit run app.py
   ```

4. Open your browser and navigate to the address shown in the terminal (usually `http://localhost:8501`).

---

## File Structure

- `app.py`: Main Streamlit app containing the interactive pages, layouts, and views.
- `chapters_data.py`: Comprehensive content database containing learning objectives, code examples, quizzes, exercises, and flashcards for all 27 chapters.
- `utils.py`: Contains helper modules including `ProgressManager` (saves to `progress.json`), `safe_exec` (subprocess-based sandboxed execution), and `TutorHelper` (the keyword tutoring lookup system).
- `requirements.txt`: Project dependencies list.
- `README.md`: Setup, overview, and roadmap documentation.

---

## Future Roadmap

- **LLM Integration**: Expand the "Ask the Tutor" page using a local LLM (e.g. Ollama or local Llamafile) to provide interactive, contextual debugging support.
- **Progress Export**: Add a settings option to download a learning certificate once a user reaches 100% mastery.
- **More Advanced Projects**: Build out additional custom test suites for larger file sorting, web scraping, and spreadsheet manipulation exercises.
- **Audio TTS Reader**: Enable the browser text-to-speech engine to read lesson summaries aloud for auditory learners.

---

## Disclaimer & Credits

This tool is a companion application and does not replace reading the original book. You can read the official book for free at [automatetheboringstuff.com/3e/](https://automatetheboringstuff.com/3e/). All learning materials, questions, and examples are 100% original educational content inspired by the book's curriculum.
