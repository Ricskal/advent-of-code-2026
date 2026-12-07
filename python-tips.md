# Python tips

A small reference to revisit while learning Python.

## Naming

- Use `snake_case` for variable and function names: `id_counts`, `parse_input`.
- Avoid naming variables after Python built-ins such as `id`, `list`, or `sum`.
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

## Input and paths

- Convert text to the type you need as you read it. For one integer per line:

  ```python
  ids = [int(line) for line in file]
  ```

  This is a list comprehension.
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

- Prefer descriptive names such as `most_common` over cryptic flags or
  abbreviations.
