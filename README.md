# LOTR SDK Consumer

A CLI for testing the LOTR SDK.

## Setup

```bash
pip install ../sumili-py-lotr-sdk
export LOTR_API_KEY=your-api-key
```

## Commands

### Movies

**List all movies**

```bash
python main.py movies list
```

**List with pagination and sorting**

```bash
python main.py movies list --limit 5 --page 1 --sort name:asc
```

**List with filtering**

```bash
# Movies with Academy Award wins
python main.py movies list --filter "academyAwardWins>0"

# Long, award-winning movies
python main.py movies list --filter "academyAwardWins>0" --filter "runtimeInMinutes>=160"

# Movies whose name contains "rings" (case-insensitive)
python main.py movies list --filter "name=/rings/i"

# Movies under budget
python main.py movies list --filter "budgetInMillions<100"
```

**Get a specific movie**

```bash
python main.py movies get <movie-id>
```

**List quotes for a movie**

```bash
python main.py movies list-quotes <movie-id>
```

**List quotes for a movie with filtering**

```bash
# Quotes where dialog exists
python main.py movies list-quotes <movie-id> --filter "dialog"

# Quotes whose dialog contains "ring"
python main.py movies list-quotes <movie-id> --filter "dialog=/ring/i"
```

### Quotes

**List all quotes**

```bash
python main.py quotes list
```

**List with pagination and sorting**

```bash
python main.py quotes list --limit 10 --page 2 --sort dialog:asc
```

**List with filtering**

```bash
# Quotes that have dialog
python main.py quotes list --filter "dialog"

# Quotes whose dialog contains "shall"
python main.py quotes list --filter "dialog=/shall/i"

# Quotes excluding a specific value
python main.py quotes list --filter "dialog!=."
```

**Get a specific quote**

```bash
python main.py quotes get <quote-id>
```
