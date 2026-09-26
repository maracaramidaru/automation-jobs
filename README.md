# Smart Automation Assistant

A lightweight Python CLI utility that continuously monitors job boards for new listings, prevents duplicate notifications using a local SQLite database, and alerts you directly in the terminal.

It queries job APIs (default: Arbeitnow) based on configurable keywords, persists seen postings in SQLite to eliminate duplicate alerts, and supports automated background checks at custom time intervals.

## Project Structure

```text
smart_automation/
├── config.py        # Search parameters, intervals, and endpoints
├── scraper.py       # API fetching and parsing logic
├── database.py      # SQLite storage and schema handling
├── alerts.py        # Deduplication and comparison logic
├── notifier.py      # Terminal formatting
├── scheduler.py     # Background loop runner
├── main.py          # Entry point for single manual runs
└── requirements.txt # Project dependencies
```

## Quickstart

```bash
# Clone & enter repo
git clone https://github.com/your-username/smart-automation-assistant.git
cd smart-automation-assistant

# Setup virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: .\venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

## Usage

**Run once (Immediate check):**
```bash
python main.py
```

**Run continuously (Scheduler mode):**
```bash
python scheduler.py
```

## Configuration

Customize search keywords or polling frequency directly in `config.py`:

```python
KEYWORD = "python"
CHECK_INTERVAL_MINUTES = 30
```

## Tech Stack

- **Python 3**
- **SQLite3**
- **Requests**
- **Schedule**