# Common Programming Mistakes

## 🧠 Logic & Conceptual Errors
- Forgetting to actually call a function after defining it
- Recursion without a proper base case (or base case never reached)
- Off-by-one errors (`<` vs `<=`)
- Assuming arrays/lists are always non-empty
- Accessing variables without null/None checks
- Using uninitialized variables
- Reusing variables for different purposes unintentionally
- Changing unused code and expecting results to change
- Writing everything in one large function (lack of modularity)

## 🧾 Syntax Errors
- Missing or misplaced semicolons
- Missing closing braces / parentheses / indentation errors
- Using `=` instead of `==`
- Using `==` instead of `===` (JavaScript)
- Incorrect indentation (especially in Python)

## 🔤 Naming & Typos
- Misspelled variable or function names
- Wrong file names
- Inconsistent or unclear file naming
- Mixing up variable names

## ⚙️ Environment & Setup Issues
- Forgetting to import required libraries/modules
- Using the wrong library version
- Not uploading/syncing latest code before testing (e.g., AFS issues)
- Failing linter checks

## 🧩 Code Structure & Maintainability
- Duplicated code instead of reusable functions
- Poor modularization
- Copy-pasting code without adapting variable names or logic
- Updating code in one place but not others

## 🧪 Testing & Debugging Mistakes
- Hardcoding solutions to visible test cases only
- Failing hidden test cases
- Assuming the test case is always correct (sometimes it isn't!)
- Not accounting for edge cases

## 🔢 Type & Data Issues
- Type mismatches (e.g., comparing string with integer)
- Incorrect type casting (signed vs unsigned)
- Floating point precision errors
- Pointer/reference errors (in lower-level languages)

## 🧵 Runtime & Scope Issues
- Calling functions that don’t exist
- Using variables/functions out of scope
- Forgetting to close scopes properly
- Infinite loops (e.g., misplaced loop boundaries)

## 🧹 Memory & Resource Management
- Forgetting to free memory (C/C++)
- Memory leaks

## 🔐 Security & Best Practices
- Committing API keys or secrets
- Committing generated/build files unnecessarily
- Pushing broken code to main branch

## 🧑‍💻 Workflow Mistakes
- Deleting important files accidentally
- Forgetting to save changes
- Not committing or pushing updates
- Working on wrong branch

## 🐍 Python-Specific Pitfalls
- Using falsy checks instead of `is not None`
- Indentation mistakes causing logic errors
- Writing code inside loops unintentionally due to indentation

---

## ✅ Tips to Avoid These Mistakes
- Use linters and formatters (e.g., ESLint, Black)
- Write small, modular functions
- Add logging or print statements when debugging
- Test edge cases explicitly
- Review code before committing
- Use version control effectively (branches, commits)
