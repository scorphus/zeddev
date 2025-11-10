# Rotate Selections/Lines Feature for Zed Editor

## Overview

Adds `RotateForward` and `RotateBackward` commands that rotate content in a circular fashion across multiple cursors/selections.

**Related Issue:** [zed-industries/zed#5315](https://github.com/zed-industries/zed/issues/5315) - "Support Transpose Selections"

## How It Works

The feature has two modes based on context:

### With Text Selected
Rotates the selected text at each cursor position:
- `x=1, y=2, z=3` → `x=3, y=1, z=2` → `x=2, y=3, z=1` → back to start

### With Just Cursors
Rotates entire lines at cursor positions:
- `line1\nline2\nline3` → `line3\nline1\nline2` → `line2\nline3\nline1` → back to start

Selections are preserved after rotation, allowing repeated cycling.

## Implementation

### Files Modified

1. **`crates/editor/src/actions.rs`**
   - Added `RotateForward` and `RotateBackward` action definitions

2. **`crates/editor/src/editor.rs`**
   - Implemented `rotate_forward()` and `rotate_backward()` public methods
   - Implemented `rotate()` private helper with dual-mode logic
   - Tracks cumulative offset delta for variable-length selections

3. **`crates/editor/src/element.rs`**
   - Registered both actions with the editor

4. **`crates/editor/src/editor_tests.rs`**
   - Added `test_rotate()` with comprehensive test cases covering:
     - Horizontal text rotation
     - Vertical text rotation
     - Variable-length selections
     - Whole line rotation
     - Both forward and reverse directions

## Configuration

Add to your Zed keymap configuration (`~/.config/zed/keymap.json`):

```json
[
  {
    "context": "Editor",
    "bindings": {
      "ctrl-t": "editor::RotateForward",
      "ctrl-shift-t": "editor::RotateBackward"
    }
  }
]
```

Or use the command palette:
- `RotateForward` - Rotates selections or lines forward
- `RotateBackward` - Rotates selections or lines backward

## Testing

```bash
# Run the test suite
cargo test --package editor test_rotate

# Build release version
cargo build --release --package zed
```

## Commit Message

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
```
