# Rank03 (Python) learning plan

14 exercises, levels 1-6. Subjects are in `subjects/`, my reference solutions are the `lvl*.py` files.
All 90 subject examples pass with the reference solutions (checked 2026-11-27).

## Method for every exercise

1. **Read the subject**: list the rules and the edge cases in the examples.
2. **Explain**: go through the idea and why each line of the solution is there.
3. **Predict**: guess the output of 3-4 tricky inputs before running them.
4. **Rewrite blind**: blank file, no peeking, then test it against the subject examples.
5. **Say it in one sentence**: explain the trick out loud (see the "Key idea" column).

An exercise counts as done when I can rewrite it blind in under 10 minutes and it passes all examples.

## Sessions (grouped by technique, not by level)

| # | Session | Exercises | Technique |
|---|---|---|---|
| 1 | Stack | bracket_validator (lvl1) | push openers, pop on closers |
| 2 | Walk a string and build a result | mirror_matrix (lvl2), inter (lvl3), string_sculptor (lvl5), echo_validator (lvl2) | loop + accumulator, slicing `[::-1]` |
| 3 | Index / state tracking | hidenp (lvl3), pattern_tracker (lvl3), shadow_merge (lvl4) | two pointers, `prev` variable |
| 4 | Consume characters | anagram (lvl4), string_permutation_checker (lvl4) | `b = b.replace(c, "", 1)` |
| 5 | Modulo wrap-around | twist_sequence (lvl5), whisper_cipher (lvl6), number_base_converter (lvl3) | `%` keeps an index in range |
| 6 | Sorting by hand | cryptic_sorter (lvl1) | bubble sort with a tuple key |
| 7 | Mock exam | random exercise per level, 1 to 6, timed, blind | exam conditions |

## Schedule to the 10 December exam

Retakes are possible until the end of February, but each attempt means travelling to another city.
Each day: the new exercises + blind rewrites of the earlier ones in `self/`.

| Day | New | Blind rewrites |
|---|---|---|
| Thu 4 Dec | echo_validator, mirror_matrix | bracket_validator, cryptic_sorter |
| Fri 5 Dec | inter, hidenp, string_sculptor, twist_sequence | echo_validator, mirror_matrix, cryptic_sorter |
| Sat 6 Dec | anagram, string_permutation_checker, pattern_tracker, whisper_cipher | Friday's four + bracket_validator |
| Sun 7 Dec | shadow_merge, number_base_converter | Saturday's four |
| Mon 8 Dec | **Mock exam**, one random exercise per level, timed, no notes, then fix weak spots | weakest ones |
| Tue 9 Dec | travel: read the tracker's trap column and the exam-day checklist only | |
| Wed 10 Dec | **exam** | |

**Go / no-go check on Mon 8 Dec evening:** if the mock exam goes well (most levels written blind and passing on the first run), go.
If not, postponing costs nothing but a trip: book a later date and keep the same method with a calmer pace.

## Exercise tracker

Status: `todo` / `started` / `done`

| Lvl | Exercise | Status | Trap to remember | Key idea (one sentence) |
|---|---|---|---|---|
| 1 | bracket_validator | started | check `stack == []` **before** `pop()`; `"(("` must be False; a typo in `pairs` breaks every check silently | The stack holds the opening brackets still waiting; the last one added is the innermost and must close first. |
| 1 | cryptic_sorter | started | `sorted()` and `list.sort()` are **forbidden**; use strict `>` so equal strings keep input order | Compare tuples `(len, lower, vowels)`: Python compares them element by element. |
| 2 | echo_validator | todo | only letters count; `""` returns **False** | Clean the string first, then compare it with its reverse. |
| 2 | mirror_matrix | todo | return a **new** matrix | `row[::-1]` is a reversed copy of each row. |
| 3 | hidenp | todo | `""` is True; `"aaaa"` in `"aaa"` is False | Advance the index in `small` only when the characters match. |
| 3 | inter | todo | no duplicates, order of the first string | Add `c` if it is in `s2` and not already in the result. |
| 3 | number_base_converter | todo | bases 2-36, empty string, digit >= base gives "ERROR"; value 0 gives "0" | Build the value with `value * base + digit`, then rebuild with `% to_base` and `// to_base`. |
| 3 | pattern_tracker | todo | `"90"` is not a pair; `"112233"` gives 2 | A 2-char string is a valid pair exactly when it is a substring of `"0123456789"`. |
| 4 | anagram | todo | ignore case **and spaces**, nothing else | Remove each letter of `a` once from `b`; anagram if `b` ends empty. |
| 4 | shadow_merge | todo | append the leftovers of both lists | Two indexes, always take the smaller front element. |
| 4 | string_permutation_checker | todo | case-sensitive, spaces count | Same as anagram, without the normalization step. |
| 5 | string_sculptor | todo | non-letters do **not** advance the counter | Count only letters; even index is lower, odd is upper. |
| 5 | twist_sequence | todo | empty list first (else `% 0` crashes); k larger than len | `k % n`, then `arr[n-k:] + arr[:n-k]`. |
| 6 | whisper_cipher | todo | negative shift; keep upper and lower separate | `(index + shift) % 26` wraps both ways in Python. |

## Exam-day checklist

- File name as in the subject: `py_<name>.py` (for example `py_bracket_validator.py`), not `lvl1_...`.
- Function name and signature exactly as in the subject.
- No forbidden functions (cryptic_sorter: no `sorted()`, no `.sort()`).
- Any test code goes under `if __name__ == "__main__":` or gets removed.
- Run each subject example once before submitting.

## Cleanup to do

- Delete `lvl5_py_string_sculptor_copy.py` (broken scratch copy, not a real solution).
- Add a `.gitignore` with `__pycache__/` and `.mypy_cache/`.

## Where we stopped

- 2026-11-27: Session 1, bracket_validator. Open questions: predict `")("`, `"([]"`, `"]"`, `"a{b[c]d}e"`, and explain why `not stack` must come before `stack.pop()`.
- 2026-11-30: bracket_validator still **started**. Code in `self/` passes 10/10 (style: dictionary + `c in ")]}"` + `stack == []` + `top = stack.pop()`), but `top = stack.pop()` and the partner check after it are not clear yet. Keep practicing that part before moving on. echo_validator: line-by-line walkthrough done, blind rewrite later.
- 2026-12-04: all python modules passed, only the exam is left. bracket_validator: reference rewritten by hand (uses `openbracket = stack.pop()`), `#` comments instead of `"""`. cryptic_sorter: kept `sort_key` + bubble sort with simple loop (no `swapped`, `range(n - 1)`, `temp` swap); line-14 bracket bug found; blind rewrite in `self/` still to do. echo_validator: goal explained, user to describe the cleaning step in their own words.
