# WarZone 1.0 - Required Topic Knowledge
---

## **Core Fundamentals (Required for All Problems)**

### 1. **Input/Output**
- `input()` function to read data
- Reading multiple inputs on separate lines
- Reading space-separated values on one line: `input().split()`
- Converting input strings to integers: `int(input())`
- Printing output with `print()`
- Printing without newlines: `print(var, end=' ')`

### 2. **Data Types**
- **Strings**: Creation, indexing, slicing
- **Integers**: Arithmetic operations, comparisons
- **Lists**: Creation, indexing, appending, iterating
- **Type conversion**: `int()`, `str()`, `list()`

---

## **Control Flow**

### 3. **Conditionals**
- `if`, `elif`, `else` statements
- Comparison operators: `==`, `!=`, `<`, `>`, `<=`, `>=`
- Logical operators: `and`, `or`, `not`
- Nested conditionals
- Multiple condition checks (used in problems 8, 9, 10)

### 4. **Loops**
- **For loops**:
  - `for i in range(n):`
  - `for item in list:`
  - `for char in string:`
  - Iterating with index: `for i in range(len(list)):`
- **While loops** (optional but helpful for problem 8)
- Loop control: `break`, `continue` (helpful but not required)

---

## **String Manipulation** (Required for Problems 1, 3, 5, 7)

### 5. **String Operations**
- String concatenation: `s1 + s2`
- String repetition: `char * n`
- String slicing: `s[start:end]`
- String indexing: `s[0]`, `s[-1]`
- String length: `len(s)`
- String methods:
  - `.lower()`, `.upper()`
  - `.split()` and `.split(delimiter)`
  - `.strip()`, `.replace(old, new)`
  - `.count(substring)`
  - `.startswith()`, `.endswith()`
  - `.find()`, `.index()` (helpful but not required)

### 6. **Character-Level Processing**
- Iterating through characters: `for char in string:`
- Checking character properties (can use comparisons or `.isalpha()`, `.isdigit()`)
- Building strings character by character

---

## **List Operations** (Required for Problems 2, 4, 6, 9, 10)

### 7. **List Basics**
- Creating lists: `[]`, `list()`
- Accessing elements: `list[index]`
- List slicing: `list[start:end]`
- List length: `len(list)`
- Adding elements:
  - `.append(item)` - add to end
  - `.insert(index, item)` - add at position
  - `.extend(list2)` or `list1 + list2` - combine lists

### 8. **List Modification**
- Removing elements:
  - `.remove(value)` - remove first occurrence
  - `.pop()` - remove and return last item
  - `.pop(index)` - remove at index
  - `del list[index]`
- Sorting:
  - `.sort()` - in-place sorting
  - `sorted(list)` - returns new sorted list
- Reversing: `.reverse()`

### 9. **List Processing Patterns**
- Finding min/max: `min(list)`, `max(list)`
- Summing: `sum(list)`
- Counting occurrences: `.count(value)`
- Checking membership: `item in list`, `item not in list`
- List comprehensions (optional but very helpful):
  - `[x for x in list if condition]`
  - `[expression for x in list]`

---

## **Advanced List Techniques** (Used in Medium/Hard Problems)

### 10. **Frequency Counting** (Problems 5, 10)
- **Manual counting with lists**:
  ```python
  for item in data:
      if item not in seen:
          seen.append(item)
          count.append(1)
      else:
          index = seen.index(item)
          count[index] += 1
  ```
- **Using dictionaries** (if allowed - makes problem 5 and 10 much easier):
  ```python
  freq = {}
  for item in data:
      if item in freq:
          freq[item] += 1
      else:
          freq[item] = 1
  ```

### 11. **Parallel List Management** (Problems 6, 9, 10)
- Maintaining two or more related lists
- Keeping indices synchronized
- Example: `names[i]` corresponds to `scores[i]`

---

## **Mathematical & Logical Operations**

### 12. **Arithmetic**
- Basic operations: `+`, `-`, `*`, `/`, `//` (integer division), `%` (modulo)
- Comparison operations
- Calculating averages, sums, differences

### 13. **Boolean Logic**
- Combining conditions with `and`, `or`, `not`
- Short-circuit evaluation
- Complex conditional expressions (problem 9)

---

## **Pattern Recognition & Algorithm Design**

### 14. **Pattern Matching** (Problem 3)
- Repeating patterns
- String building based on indices
- Modulo operator for cycling: `index % pattern_length`

### 15. **Simulation** (Problem 8)
- Step-by-step state tracking
- Processing events in order
- Maintaining current state variables
- Conditional state updates

### 16. **Data Analysis Patterns** (Problem 10)
- Finding maximum values
- Filtering data based on conditions
- Calculating percentages
- Rounding: `round(value, decimals)`

---

## **Problem-Solving Strategies**

### 17. **Edge Case Handling**
- Empty inputs
- Single-element cases
- Boundary conditions (e.g., string length = 1, 2)
- Special values (zero, negative numbers if applicable)

### 18. **Multi-Step Logic**
- Breaking problems into smaller tasks
- Processing data in stages
- Intermediate storage of results

### 19. **Index Management**
- Understanding zero-based indexing
- Avoiding index out of range errors
- Using `range(len(list))` for indexed iteration

---

## **Problem-Specific Techniques**

| Problem | Primary Topics |
|---------|---------------|
| **01 - Badge Tap Logger** | Strings, conditionals, filtering, counting |
| **02 - Cooling Fan Threshold** | Lists, min/max, conditionals |
| **03 - Shift Pattern Banner** | String building, patterns, modulo, loops |
| **04 - Ticket Queue Cleanup** | Lists, removal operations, order preservation |
| **05 - Alert Deduplicator** | Frequency counting, list/dict management, order preservation |
| **06 - Inventory Delta** | Parallel lists, arithmetic, comparisons |
| **07 - Email Masker** | String slicing, conditionals, character replacement |
| **08 - Packet Replay Simulator** | State simulation, multiple conditions, priority logic |
| **09 - Access Matrix Audit** | 2D data (nested lists), complex boolean logic, pattern matching |
| **10 - Daily Usage Analyzer** | Data analysis, filtering, max finding, percentage calculation |

---

## **Optional but Helpful**

### 20. **Dictionary Usage** (Makes problems 5 and 10 much easier)
- Creating dictionaries: `{}`
- Adding/updating: `dict[key] = value`
- Checking membership: `key in dict`
- Iterating: `for key in dict:` or `for key, value in dict.items():`

### 21. **Built-in Functions**
- `len()`, `sum()`, `min()`, `max()`
- `sorted()`, `reversed()`
- `enumerate()` for index-value iteration
- `zip()` for parallel iteration (not required but helpful)

### 22. **String Formatting** (Nice to have)
- f-strings: `f"Value: {var}"`
- `.format()` method
- String concatenation alternatives

---
