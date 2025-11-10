# General TODOs

1. Implement rotate command for selections and lines. ✅
2. Implement multi-line selection support for search query population. ✅
3. Implement multi-line selection highlighting for matching occurrences. ✅
4. When `editor: copy file location` is executed and a selection is present, copy the file path along with the selected text range (e.g., `/path/to/file:10-15`). ✅
5. Implement the 0..N, N..0, 1..N, N..1 commands for multiple cursors. ✅
   i. respect selection order when inserting numbers. ✅
6. Implement the increment and decrement commands for numbers in the editor (cursors and/or selections). ✅
7. Implement wrap with comments/indentation/etc for selections.
8. Sort selections alphabetically (ascending/descending). Should offer similar behavior to the sort lines command but for selections.

# Tasks

## Task 01

- Issue: [#123](https://github.com/zed-industries/zed/issues/5315)
- Status: Completed
- PR: [41236](https://github.com/zed-industries/zed/pull/41236)

### Description

Implement rotate command for selections and lines.

### Commit Message

```
editor: Add rotation commands for selections and lines

Introduces RotateForward and RotateBackward actions that rotate content
in a circular fashion across multiple cursors.

Behavior based on context:
- With selections: rotates the selected text at each cursor position
  (e.g., x=1, y=2, z=3 becomes x=3, y=1, z=2)
- With just cursors: rotates entire lines at cursor positions
  (e.g., three lines cycle to line3, line1, line2)

Selections are preserved after rotation, allowing repeated cycling.
Useful for quickly rearranging values, lines, or arguments.

Fixes #5315
```

## Task 02

- Issue:
- Status: In Progress
- PR:

### Description

When selecting text spanning multiple lines and pressing Cmd+E (buffer search), the search query was not populated with the multi-line selection. The search bar would either show the previous query or remain empty, ignoring the selected text.

### Commit Message

```
editor: Support multi-line selections in search query

Removes the newline check in query_suggestion() that was preventing
multi-line selections from populating the search bar. When selecting
text spanning multiple lines and pressing Cmd+E, the full selection
now appears in the search query.

Includes test to verify multi-line selections populate search query
correctly.
```

## Task 03

- Issue:
- Status: In Progress
- PR:

### Description

When selecting text spanning multiple lines, other matching occurrences in the file were not automatically highlighted with a background color. This highlighting worked for single-line selections but was disabled for multi-line selections.

### Commit Message

```
editor: Enable multi-line selection highlighting

Removes the row restriction in prepare_highlight_query_from_selection()
that was preventing multi-line selections from triggering automatic
highlighting of matching occurrences.

When selecting text across multiple lines, other matching multi-line
patterns in the file are now highlighted with the same background color,
consistent with single-line selection behavior.

Includes test to verify multi-line selections highlight matching
occurrences.
```

## Task 04

- Issue:
- Status: Completed
- PR:

### Description

The `CopyFileLocation` action currently copies the file path with only the start line of the selection (e.g., `/path/to/file:10`), even when multiple lines are selected. When a user selects lines 10-15 and copies the file location, they expect the range to be included (e.g., `/path/to/file:10-15`).

Current behavior:
- Cursor on line 10: `/path/to/file:10` ✓
- Selection spanning lines 10-15: `/path/to/file:10` ✗

Expected behavior:
- Cursor on line 10: `/path/to/file:10` ✓
- Selection spanning lines 10-15: `/path/to/file:10-15` ✓

It's a basic UX oversight - when you select lines 10-15 and copy the location, you clearly want to share that range, not just line 10.

### Commit Message

```
editor: Include line range in CopyFileLocation for multi-line selections

Modifies copy_file_location to include both start and end lines when
the selection spans multiple lines. Single-line selections continue
to show only the line number.

Examples:
- Cursor on line 10: path/to/file:10 (unchanged)
- Selection spanning lines 10-15: path/to/file:10-15 (new)

Includes comprehensive test verifying both single-line and multi-line
behavior with clipboard assertions.
```

## Task 05

- Issue:
- Status: Completed
- PR:

### Description

Implement commands to insert sequential numbers across multiple cursors. When you have N cursors, these commands insert numbers at each cursor position:

- **0..N**: Inserts 0-indexed sequence (0, 1, 2, ..., N-1)
- **N..0**: Inserts reverse 0-indexed sequence (N-1, N-2, ..., 1, 0)
- **1..N**: Inserts 1-indexed sequence (1, 2, 3, ..., N)
- **N..1**: Inserts reverse 1-indexed sequence (N, N-1, ..., 2, 1)

Example with 5 cursors:
```
Original:     item ˇ    item ˇ    item ˇ    item ˇ    item ˇ

After 0..N:   item 0    item 1    item 2    item 3    item 4
After N..0:   item 4    item 3    item 2    item 1    item 0
After 1..N:   item 1    item 2    item 3    item 4    item 5
After N..1:   item 5    item 4    item 3    item 2    item 1
```

Use cases:
- Numbering list items or steps
- Creating sequential IDs or labels
- Adding array indices
- Generating test data

### Commit Message

```
editor: Add sequential number insertion commands for multiple cursors

Introduces four actions for inserting number sequences across cursors:
- InsertNumbersZeroToN: 0, 1, 2, ..., N-1
- InsertNumbersNToZero: N-1, N-2, ..., 1, 0
- InsertNumbersOneToN: 1, 2, 3, ..., N
- InsertNumbersNToOne: N, N-1, ..., 2, 1

When invoked with N cursors, each cursor receives the corresponding
number in the sequence. Useful for numbering items, creating IDs,
or adding sequential values. The order in which cursors are selected is
respected.

Includes tests verifying correct sequence generation for all variants.
```

## Task 06

- Issue:
- Status: Completed
- PR:

### Description

Implement commands to increment and decrement numbers at cursors or within selections. When multiple cursors are present, each number is modified independently.

**Increment/Decrement behavior:**
- **Cursor on a number**: Increment/decrement that number
- **Selection containing a number**: Increment/decrement the number within the selection
- **Multiple cursors**: Each cursor's number is modified independently
- **Step size**: Default step is 1, but should support custom steps (e.g., increment by 10)

Examples:
```
Original:     value = 42ˇ
After increment:  value = 43ˇ
After decrement:  value = 41ˇ

Original:     x=1ˇ  y=5ˇ  z=10ˇ
After increment:  x=2ˇ  y=6ˇ  z=11ˇ
After decrement:  x=0ˇ  y=4ˇ  z=9ˇ
```

**Number format support:**
- Decimal integers: `42` → `43`
- Negative numbers: `-5` → `-4`
- Hexadecimal: `0xFF` → `0x100` (preserve format)
- Binary: `0b1010` → `0b1011` (preserve format)
- Octal: `0o77` → `0o100` (preserve format)

Use cases:
- Quick value adjustments during debugging
- Incrementing version numbers or IDs
- Adjusting numeric parameters
- Batch updating multiple values

### Commit Message

```
editor: Add increment and decrement commands for numbers

Introduces IncrementNumber and DecrementNumber actions that modify
numeric values at cursor positions or within selections.

Supports multiple number formats:
- Decimal integers (positive and negative)
- Hexadecimal (0x prefix)
- Binary (0b prefix)
- Octal (0o prefix)

When multiple cursors are present, each number is modified independently.
Number format and padding are preserved during increment/decrement.

Useful for quick value adjustments, version bumping, and parameter tuning.

Includes tests for all number formats and multiple cursor scenarios.
```

## Task 07

- Issue:
- Status: Not Started
- PR:

### Description

Implement commands to wrap selections with various delimiters and wrappers. Each selection should be wrapped individually when multiple selections are present.

**Wrap with delimiters:**
- Parentheses: `selection` → `(selection)`
- Brackets: `selection` → `[selection]`
- Braces: `selection` → `{selection}`
- Angle brackets: `selection` → `<selection>`
- Double quotes: `selection` → `"selection"`
- Single quotes: `selection` → `'selection'`
- Backticks: `selection` → `` `selection` ``

**Wrap with comments:**
- Block comment: `selection` → `/* selection */` (language-specific)
- Line comment prefix: Each line gets comment prefix

**Other wrappers:**
- Add indentation: Add one level of indentation to selection
- Custom prefix/suffix: Allow user to specify custom wrapper text

Example with 3 selections:
```
Original:  foo  bar  baz

After wrap with parentheses:  (foo)  (bar)  (baz)
After wrap with quotes:       "foo"  "bar"  "baz"
After wrap with block comment: /* foo */  /* bar */  /* baz */
```

Use cases:
- Quickly add brackets/quotes around text
- Comment out specific expressions
- Add function call syntax
- Format output/logging statements

### Commit Message

```
editor: Add commands to wrap selections with delimiters

Introduces actions for wrapping each selection with common delimiters:
- WrapWithParentheses: ( )
- WrapWithBrackets: [ ]
- WrapWithBraces: { }
- WrapWithAngleBrackets: < >
- WrapWithDoubleQuotes: " "
- WrapWithSingleQuotes: ' '
- WrapWithBackticks: ` `
- WrapWithBlockComment: /* */ (language-specific)

When multiple selections are present, each selection is wrapped
individually. Cursor position is adjusted to end of wrapped text.

Useful for quickly adding delimiters, quotes, or comments around
expressions without manual typing.

Includes tests for all wrapper types with single and multiple selections.
```
