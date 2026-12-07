# Python Execution Flow

Source Code (.py)
↓
Tokenization
↓
Parsing
↓
AST Creation
↓
Bytecode Compilation
↓
Bytecode (.pyc)
↓
Python Virtual Machine
↓
Operating System
↓
CPU
↓
Output

## Bytecode

Intermediate code created by bytecode compilation.

Stored in:

__pycache__ as .pyc

## Python Virtual Machine (PVM)

The PVM executes the bytecode instruction by instruction.

It acts as an intermediary between Python code and the operating system.

### Responsibilities

- Reads bytecode
- Executes instructions
- Manages memory
- Handles objects and variables

The PVM is the actual runtime engine of Python.
