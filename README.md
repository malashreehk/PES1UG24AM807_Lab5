# Lab 5: Static Code Analysis - Inventory System

## Objective
In this lab, we used static code analysis tools (Pylint, Bandit, and Flake8) to identify and fix issues in the provided Python code (`inventory_system.py`). The goal was to improve the code quality, security, and adherence to best practices, and achieve a clean result in all static analysis reports.

## Known Issues and Fixes

| Issue Type                          | Tool       | Line No. | Description                                     | Fix Approach                                                       |
|-------------------------------------|------------|----------|-------------------------------------------------|--------------------------------------------------------------------|
| Missing module docstring            | Pylint     | 1        | No module-level docstring present               | Added a docstring at the top to explain what the script does       |
| Line too long (exceeds 79 chars)    | Flake8     | 51       | Line exceeds the PEP 8 limit for line length    | Split the long line into multiple shorter lines                    |
| Use of f-string in logging          | Pylint     | 34, 49, 51, 79, 86, 104 | Logging with f-strings instead of lazy % formatting | Replaced f-strings with lazy formatting for logging                |
| Use of `global` statement           | Pylint     | 61       | `global` used for modifying `stock_data`         | Avoided using `global` by returning values from functions instead |

## Reflection

### 1. Which issues were the easiest and hardest to fix? Why?
- **Easiest**: Fixing the **line too long** issue in Flake8 was very straightforward. I simply split the line into multiple parts to respect the 79-character limit.
- **Hardest**: The **global statement** issue was slightly more complicated because it required refactoring how I manage the `stock_data` variable. Instead of using `global`, I restructured the code to pass the data explicitly between functions.

### 2. Did the static analysis tools report any false positives? If so, describe one example.
- No false positives were encountered. All reported issues were valid and required fixes.

### 3. How would you use these tools in real projects (CI tools)?
- **Pylint**, **Flake8**, and **Bandit** should be integrated into a **CI/CD pipeline** for continuous code quality checks. I would set up automated checks in tools like **GitHub Actions** or **Jenkins**, ensuring that every pull request is reviewed for style violations, potential security vulnerabilities, and best practices.

### 4. What tangible improvements did you observe in the code quality, readability, or potential robustness after applying the fixes?
- The **readability** of the code improved significantly by breaking down long lines, using lazy formatting in logging, and removing the `global` statement. The code is now more **modular**, **secure**, and **maintainable**, which helps with future updates and debugging.

## Conclusion
This lab demonstrated how static code analysis can help catch errors early and enforce coding standards and security practices. Using tools like Pylint, Bandit, and Flake8 ensures the code is **secure**, **clean**, and **maintainable**.

---

## Files Included
- `inventory_system.py` - Original code
- `cleaned_inventory_system.py` - Improved version with fixes
- `pylint_report.txt` - Pylint analysis report
- `bandit_report.txt` - Bandit analysis report
- `flake8_report.txt` - Flake8 analysis report
- `README.md` - Reflection and known issues table

---

### How to Run the Code
1. Clone the repository:
   ```bash
   git clone https://github.com/your-username/Static_Code_Analysis_Lab.git
