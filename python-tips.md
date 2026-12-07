# Python tips

A small reference to revisit while learning Python.

## Naming

- Use `snake_case` for variable and function names: `id_counts`, `parse_input`.
- Use uppercase names for values intended as constants, such as `WAYPOINTS`.
  Function parameters are usually lowercase, such as `waypoints`. Uppercase is
  an agreement with the reader, not protection against changing the value.
- Avoid naming variables after Python built-ins such as `id`, `list`, or `sum`.
- Choose names that describe what a value means, such as `current_index` and
  `next_index`.
- Give a function's result a different name from the function:

  ```python
  id_counts = count_container_ids(ids)
  ```

  Reusing the function name for its result replaces the function with that value.

## Lists and dictionaries

- Check whether a list contains a value with `value in items`.
- Check whether a dictionary contains a key with `key in scores`.
- Check dictionary values with `value in scores.values()`.
- Get a dictionary's key-value pairs with `scores.items()`.
- Sort dictionary keys by their values:

  ```python
  top_names = sorted(scores, key=scores.get, reverse=True)[:3]
  ```

  `reverse=True` sorts largest first; `[:3]` takes the first three. Get each
  score with `scores[name]`.
- The `key` argument to `sorted()` takes a function, not a dictionary. Python
  calls that function for each item and sorts by its result:

  ```python
  order = {'r': 0, 'g': 1, 'b': 2}
  colours = ['b', 'r', 'g']
  sorted_colours = sorted(colours, key=order.get)  # ['r', 'g', 'b']
  ```

  Pass `order.get` without parentheses. Make sure every item is in `order`;
  a missing key returns `None`, which can cause a sorting error.
- When a sorting order depends on puzzle logic, explain why it works in a
  short comment and check it against the examples.
- Assign items from a list to separate variables with unpacking:

  ```python
  first, second, third = top_names
  ```

  The list must contain exactly three items for this assignment.

## Counting and calculations

- Use `collections.Counter` to count how often values occur:

  ```python
  from collections import Counter

  counts = Counter(ids)
  ```

- If counting manually, `counts[value] = counts.get(value, 0) + 1` handles both
  new and already-seen values.
- Use `math.prod(numbers)` to multiply all numbers in an iterable.
- When sorting by frequency, consider whether ties at the selection boundary
  matter to the result.

### Modulo and circular movement

`%` is the modulo operator. With a positive divisor, it gives a remainder from
zero up to one less than the divisor:

```python
8 % 6    # 2: 8 is one group of 6, with 2 left over
-1 % 6   # 5
-10 % 100  # 90
```

For negative numbers, imagine a clock. On a clock with positions 0 through 5,
one step backwards from 0 wraps around to 5. So `-1 % 6` is 5.

Modulo can calculate forward distance around a cycle:

```python
distance = (next_index - current_index) % len(waypoints)
```

For example, `(4 - 5) % 6` is 5. If the positions are equal, modulo gives 0.
In day 2, the robot must travel a full cycle in that case, so use:

```python
if distance == 0:
    distance = len(waypoints)
```

## Input and paths

- Convert text to the type you need as you read it. For one integer per line:

  ```python
  ids = [int(line) for line in file]
  ```

  This is a list comprehension.
- A line read from a file may end in `'\n'`. If a puzzle has one line of
  instructions, you can remove surrounding whitespace before turning it into
  characters:

  ```python
  with open(input_path, 'r') as file:
      instructions = list(file.read().strip())
  ```

  `strip()` also removes other whitespace at both ends, so use it only when
  that whitespace isn't part of the input.
- Inside a loop, assigning `parsed_file = list(line)` replaces the previous
  value each time; after multiple lines, only the last line remains.
- Use `pathlib.Path` to build paths portably instead of joining strings with
  backslashes:

  ```python
  from pathlib import Path

  input_path = Path(__file__).parent / "input.txt"
  ```

## Functions and tests

- Keep functions focused: one can parse input, another can solve the problem.
- Make invalid choices explicit. If a function branches on an option, handle
  every valid option or raise a clear error for unsupported ones.
- Use `assert` to check known example answers while developing:

  ```python
  assert solve(test_ids) == expected_answer
  ```

- Test several examples stored in a dictionary with `.items()`:

  ```python
  for program, expected in examples.items():
      assert solve(program, waypoints) == expected
  ```

- Remove imports you no longer use.
- Prefer descriptive names such as `most_common` over cryptic flags or
  abbreviations.
