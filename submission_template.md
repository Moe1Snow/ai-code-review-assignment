# AI Code Review Assignment (Python)

## Candidate
- Name: Mohammed Aboubaida Almahadi Mohamed
- Approximate time spent: 65 minutes

---

# Task 1 — Average Order Value

## 1) Code Review Findings
### Critical bugs
- The code identifies if the cancelled orders, but it does not reduce them from the count, which will then divide the total amount of completed orders by the number of all orders, weather they are completed or cancelled. This is not what it is supposed to output.

### Edge cases & risks
- The risks of count being 0 and dividing by it due to all orders cancelled or no orders to count.

### Code quality / design issues
- The use of len(orders) before substracting cancelled orders reduces the overall clarity.

## 2) Proposed Fixes / Improvements
### Summary of changes
- Changed it so that it only counts completed orders.
- I also added return 0 if there are no valid orders to count avidint the program to crash.
- I also used .get to access the dictionary to avoid code error or crash if a key is missin.

### Corrected code
See `correct_task1.py`

> Note: The original AI-generated code is preserved in `task1.py`.

 ### Testing Considerations
If you were to test this function, what areas or scenarios would you focus on, and why?
I would check it in an emtpy set, a set with no completed orders, sets with completed and celcelled orders, and orders missing the "amoount"
- in the first check the output would be 0.
- In the second output the output would be 0.
- In the third check the output will only include completed orders.
- In the fourth check the output will default to 0.

## 3) Explanation Review & Rewrite
### AI-generated explanation (original)
> This function calculates average order value by summing the amounts of all non-cancelled orders and dividing by the number of orders. It correctly excludes cancelled orders from the calculation.

### Issues in original explanation
- The explaination is misleadin and incorrect. The code actually doesn not ignore cancelled orders in the count. It only ignores them when calculating the amount of completed orders.

### Rewritten explanation
- This code calculates the average order value through first summing up the amount value of only completed orders, calculate the number of completed orders, then divides the total value by the number of completed orders. It outputs "0" if the set is has no completed orders or any orders at all. 

## 4) Final Judgment
- Decision: Request Changes
- Justification: The original implementation produces incorrect averages and can crash on valid edge.
- Confidence & unknowns: Highly confident in the fix. Missing amounts immediately assumed to 0.

---

# Task 2 — Count Valid Emails

## 1) Code Review Findings
### Critical bugs
- This code treats any random strings containing "@" as a valid email.

### Edge cases & risks
- Inputs that are non-string are not handled properly which causes issues in the function.
- All strings like "@", "hello@", or any similer string that is not an actual email as a valid email.

### Code quality / design issues
- The email validation logic is overly simple and somewhat misleading given the function name.

## 2) Proposed Fixes / Improvements
### Summary of changes
- Made sure all inputs are strings. Also requires a non-empty local before the "@" and a domain after it.

### Corrected code
See `correct_task2.py`

> Note: The original AI-generated code is preserved in `task2.py`. 


### Testing Considerations
If you were to test this function, what areas or scenarios would you focus on, and why?
I test it with:
- Valid emails.
- Invalid strings.
- and empty input list.

## 3) Explanation Review & Rewrite
### AI-generated explanation (original)
> This function counts the number of valid email addresses in the input list. It safely ignores invalid entries and handles empty input correctly.

### Issues in original explanation
- It can neither validate email addresses or normal strings containing "@" in them giving a false count.

### Rewritten explanation
- This function counts the number of valid emails in a list. It validates entries by checking that each one has a non-empty local part and a domain part with the "@" in between them. It also safely ignores all non-string values, and can handle empty inputs.

## 4) Final Judgment
- Decision: Request Changes
- Justification: The funtion provided by AI does not generate the output that is meant to be found, while lacking basic input calidation.
- Confidence & unknowns: Confident in the fix provided. Full RFC-complaint email validation is intenionally out of the scope.

---

# Task 3 — Aggregate Valid Measurements

## 1) Code Review Findings
### Critical bugs
- The function divides by the total number of values without removing "none" values, which will lead to incorrect averages calculated and the possibility of division by 0.

### Edge cases & risks
- All values are "none".
- Non-numeric strings can cause a runtime exception.
- Mixed data types are not handled safely.

### Code quality / design issues
- Count of variables does not represent the number of valid values.

## 2) Proposed Fixes / Improvements
### Summary of changes
- Coutn only adds entries with numeric values, while ignoring "none" entries using try/except. It also returns 0 when no valid entries exist. 

### Corrected code
See `correct_task3.py`

> Note: The original AI-generated code is preserved in `task3.py`.

### Testing Considerations
If you were to test this function, what areas or scenarios would you focus on, and why?
I would definitely test it using:
- Lists with only numeric values.
- Lists containing "none".
- Entries in the list with mixed values.
- An empty list.

## 3) Explanation Review & Rewrite
### AI-generated explanation (original)
> This function calculates the average of valid measurements by ignoring missing values (None) and averaging the remaining values. It safely handles mixed input types and ensures an accurate average

### Issues in original explanation
- The original code can not handle mixed entries as stated safely.
- The average is incorrect when the denomenator has "none" entries in it.

### Rewritten explanation
- This function calculates the average of valid numeric mesurements by ignoring "none" values and any entries that can not be converted to floats. It safely handles mixed input types and returns "0" when no valid entries are found in the list.

## 4) Final Judgment
- Decision: Request Changes
- Justification: Original implementation produces incorrect averages.
- Confidence & unknowns: High confidence in the fix. The behaviour for invalid numeric values is explicitly defined.
