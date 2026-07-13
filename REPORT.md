# Project Report: Password Strength Checker (CLI)
**Domain:** Python Development Internship  
**Task:** Password Strength Checker  

---

## 1. Objective
The objective of this application is to develop an interactive Command-Line Interface (CLI) security tool in Python that evaluates, scores, and provides constructive feedback on user-defined passwords. By running real-time structural tests and checking credentials against simple dictionary blacklists, the application helps prevent weak passwords from compromising system access.

## 2. Requirements & Constraints
The application performs comprehensive structural verification on every entry based on a 5-point evaluation system:
* **Common Password Blacklist:** Immediately flags and intercepts common low-security passwords (e.g., `123456`, `password`, `admin`, `abc123`) to prompt an auto-fail.
* **Length Metric (+1 Point):** Verifies that the input contains a minimum of 8 characters.
* **Uppercase Presence (+1 Point):** Scans the string to ensure it includes at least one uppercase letter (A-Z).
* **Lowercase Presence (+1 Point):** Checks for the presence of at least one lowercase letter (a-z).
* **Numerical Digit (+1 Point):** Scans to confirm the inclusion of at least one numeric digit (0-9).
* **Special Character (+1 Point):** References `string.punctuation` to check for special symbols (e.g., `!`, `@`, `#`, `$`, `%`).

## 3. Key Features & Technical Methodology
* **Vulnerability Interception:** Utilizes a case-insensitive lookup table (`weak_passwords`) to intercept high-risk, common credentials before running deeper parameter algorithms.
* **Generator Expression Scanning:** Integrates high-efficiency Python generator loops combined with the built-in `any()` function to verify individual character classification rules.
* **Dynamic Suggestion Tracker:** Implements an array-based accumulator (`feedback`) that tracks missed criteria. Instead of simply providing an arbitrary number, it prints clear, actionable steps showing the exact fixes required.
* **Continuous Evaluation Loop:** Structured within an interactive `while True` block, allowing users to safely test multiple credentials sequentially without needing a program restart.

## 4. System Output & Classification
The application maps the final integer score into clear visual indicators within the console interface:
* **Strong Password:** Attained only with a perfect score of `5/5`.
* **Medium Password:** Assigned when the score lands between `3` and `4`.
* **Weak Password:** Triggered if the score drops below `3` or if a blacklisted string match is encountered.

## 5. Conclusion
The Password Strength Checker successfully fulfills all execution parameters. It serves as a practical demonstration of basic Python skills including string array filtering, character tracking using generators, collection tracking, condition loops, and interactive terminal input/output behaviors.
