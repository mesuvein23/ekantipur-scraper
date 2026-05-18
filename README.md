# Ekantipur Scraper

A Python web scraper built with **Playwright** that extracts entertainment articles and the cartoon of the day from [ekantipur.com](https://ekantipur.com).

---

## What it scrapes

- **Entertainment articles** — title, category, author, image URL (top 5)
- **Cartoon of the day** — title, image URL

All data is saved to `output.json`.

---

## Requirements

- Python 3.8+
- pip

---

## Installation

**1. Clone the repository**

```bash
git clone https://github.com/mesuvein23/ekantipur-scraper.git
cd ekantipur-scraper
```

**2. Create a virtual environment (recommended)**

```bash
python -m venv venv

# Activate it:
# On Windows:
venv\Scripts\activate

# On macOS/Linux:
source venv/bin/activate
```

**3. Install dependencies**

```bash
pip install playwright
```

**4. Install Playwright browsers**

```bash
playwright install chromium
```

---

## Running the scraper

```bash
python scraper.py
```

The browser will open (not headless), navigate to ekantipur.com, scrape 5 entertainment articles and the cartoon, then save everything to `output.json`.

---

## Output

Results are saved in `output.json` with this structure:

```json
{
    "articles": [
        {
            "title": "Article title in Nepali",
            "category": "entertainment",
            "author": "Author name",
            "image": "https://..."
        }
    ],
    "cartoon": {
        "title": "Cartoon title",
        "author": "Unknown",
        "image": "https://..."
    }
}
```

---

## Project structure

```
ekantipur-scraper/
│
├── scraper.py       # Main scraper script
├── output.json      # Generated output (created after running)
└── README.md        # This file
```

---

## How it works

| Method | Description |
|---|---|
| `navigate()` | Opens ekantipur.com homepage |
| `skip_popup()` | Closes advertisement popup if it appears |
| `open_entertainment()` | Navigates to the entertainment section |
| `scrape(limit=5)` | Scrapes top N entertainment articles |
| `navigate_to_cartoon()` | Navigates to the cartoon page |
| `scrape_cartoon()` | Scrapes the cartoon of the day |

---

## Notes

- The scraper runs in **headed mode** (browser is visible). To run silently, change `headless=False` to `headless=True` in `scraper.py`.
- If the page takes too long to load, the timeout is set to **60 seconds**.
- Popup detection is based on a `button.inter` selector — this may need updating if the site changes.

---

## .gitignore recommendation

Add this to your `.gitignore` to avoid pushing large or unnecessary files:

```
*.mp4
*.zip
output.json
venv/
__pycache__/
*.pyc
```
