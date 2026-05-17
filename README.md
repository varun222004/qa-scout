# QA Scout 🔍

A command-line web quality analyzer and test case generator built for QA engineers.

Point it at any URL and it automatically scans the page, generates a structured QA report, and outputs a ready-to-import test case CSV — in seconds.

---

## What It Does

- ✅ Checks HTTP status code and page load time
- ✅ Detects broken links (checks up to 20 links per page)
- ✅ Finds images missing alt tags (accessibility)
- ✅ Validates meta title and description (SEO)
- ✅ Auto-generates test cases based on page elements detected
- ✅ Saves a JSON report and a CSV test case file to `/reports`

---

## Tech Stack

- Python 3.12
- requests
- BeautifulSoup4
- colorama

---

## Project Structure


QAScout/
├── qascout.py        # Entry point — runs the full flow
├── scanner.py        # Page fetching and all checks
├── testcase_gen.py   # Test case generation logic
├── reporter.py       # Terminal output + file saving
└── reports/          # Auto-generated reports (gitignored)

---

## Setup

```bash
git clone https://github.com/varun222004/qa-scout.git
cd qa-scout
pip install requests beautifulsoup4 colorama
python qascout.py
```

---

## Sample Output

[PASS]  Status Code       : 200
[PASS]  Load Time         : 1.04s
[FAIL]  Broken Links      : 3 found (checked 20 of 163)
[WARN]  Images            : 125 total, 65 missing alt tags
[PASS]  Meta Title        : F1 - The Official Home of Formula 1
[PASS]  Meta Description  : Present
GENERATED TEST CASES (16 total)
TC001  [Performance]  Verify page loads within 3 seconds
TC002  [Availability]  Verify page returns HTTP 200
TC003  [Navigation]  Verify all links on page are functional
...

---

## Note on 403 Errors

Some links may return 403 (e.g. store or ticketing subdomains) because they block automated requests. These are flagged as broken but may be functional in a real browser.

---

## Built By

Varun V — SDET Intern @ LYBL | Game Tester @ Ixie Gaming  
[LinkedIn](https://linkedin.com/in/varun-v-3448a6259) · [GitHub](https://github.com/varun222004)
