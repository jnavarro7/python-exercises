# Python Exercises

A collection of Python exercises to practice programming chops and learn best practices.

## License

MIT License - Copyright (c) 2024 jnavarro

## Structure

```
python-exercises/
├── LICENSE              # MIT license
├── README.md            # This file
├── tests/               # Test templates (triangle.py, fizzlebuzz.py, etc.)
│   └── *.py             # Example test implementations
├── average/             # Mean calculation from list of numbers
├── fibonacci-sequence/   # Fibonacci sequence generator
├── poker/               # Poker hand ranking challenge
└── tribonacci-sequence/ # Tribonacci sequence exercise
```

## Exercises

### Average from List

Calculate the mean of a list of numbers. Includes both function-based and CLI implementations.

**Files:** `average/average_from_list.py`

**Example usage:**
```python
find_average([2, 2, 2, 4, 6, 8, 20])  # Returns: 6.714...
```

### Fibonacci Sequence

Generate the Fibonacci sequence up to a limit using iterative approach with flowchart visualization.

**Files:** `fibonacci-sequence/fibonacci_sequence.py`

Includes visual documentation of the algorithm flow.

**Example output (limit=200):**
```
0
1
1
2
3
5
8
13
21
...
```

### Poker Hand Ranking

Implement poker hand evaluation with full hierarchy from High Card to Royal Flush. Uses `collections` and `statistics` modules for card counting and mode detection.

**Files:** `poker/poker.py`

**Scenario variables included:** Hand rankings, suit occurrences, repeated cards, sorted cards analysis.

### Tribonacci Sequence

Generate the Tribonacci sequence where each number equals the sum of the previous three numbers, starting with 0, 1, 1.

**Files:** `tribonacci-sequence/tribonacci.py`

**Example (max_value=1000):**
```python
(0, 1, 1, 2, 4, 7, 13, 24, 44, 81, 149, 274, 504, 927)
```

## Testing

Run test suite to verify implementations:

```bash
python3 tests/template.py  # Run all exercises against their templates
```

**Test Files:** `triangle.py`, `fizzbuzz.py`, `class.py`, `images.py`, `template.py`

### Running from any exercise folder

```bash
python3 <exercise_name>.py
```

## Developer Guidelines

- Use LF line endings automatically via `.gitattributes`
- Keep READMEs consistent across subfolders
- Document expected output and edge cases
- Show both CLI and function-based approaches where applicable

---
*Generated to replace current bare-bones README*
