# Task 4 – Scripting

Two command-line programs written in Bash and Python that accept a name and display a greeting with the current date and time, including the local timezone and UTC offset.

## Requirements

- Bash and the `date` command (Linux, macOS, or WSL)
- Python 3 (no external packages required)

## Bash script

Bash is an interpreted scripting language. The script is executed by the Bash interpreter without a separate compilation step.

From the repository directory, run:

```bash
bash hello.sh <name>
```

Alternatively, make it executable and run it directly:

```bash
chmod +x hello.sh
./hello.sh <name>
```

## Python script

Python is generally described as an interpreted language. CPython compiles source code to bytecode internally and executes it using its virtual machine; no manual compilation is required.

From the repository directory, run:

```bash
python3 hello.py <name>
```

## Example output

Both scripts use the system's local timezone by default. The following is an illustrative output; the actual date and time will vary.

```text
Hello <name>, right now the time is 2026-12-16 13:14:00 IST (+0530)
```

To use Indian Standard Time explicitly on Linux or macOS with timezone data installed:

```bash
TZ=Asia/Kolkata bash hello.sh <name>
TZ=Asia/Kolkata python3 hello.py <name>
```

For names containing spaces, use quotation marks:

```bash
bash hello.sh "<name>"
python3 hello.py "<name>"
```

Both scripts display a usage message and exit with a nonzero status if a single nonempty name is not provided.
