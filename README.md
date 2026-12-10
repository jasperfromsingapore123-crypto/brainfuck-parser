\Brainfuck is an esoteric programming language created by Urban Müller in 1993 to see how small a compiler could be. It is Turing-complete, meaning it can compute anything a standard computer can, but its extreme minimalism makes real-world programs long and notoriously hard to read.

How It Works

Brainfuck operates on a one-dimensional array (or "tape") of memory cells—traditionally 30,000 byte-sized cells initialized to zero—and a movable data pointer. Any character outside its eight commands is treated as a comment and ignored.

```
• > — Move the data pointer right one cell.
• < — Move the data pointer left one cell.
• + — Increment (add 1 to) the byte at the current cell.
• - — Decrement (subtract 1 from) the byte at the current cell.
• . — Output the byte at the current cell (typically as an ASCII character).
• , — Read one byte of input and store it in the current cell.
• [ — Jump past the matching ] if the current cell is 0.
• ] — Jump back to the matching [ if the current cell is non-zero
```

Written this program to help you in decompilation (Hopefully)
