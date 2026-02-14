# scoper - covert scope domains into burp regex scope

Yo, fellow hacker! Tired of manually converting that massive scope list into Burp’s janky regex format? Me too. So I whipped up this little script that does the dirty work for you.

Feed it a list of domains/URLs (with or without wildcards) and it spits out ready‑to‑paste regex patterns for Burp Suite’s **Advanced Scope**. No more escaping dots by hand, no more guessing the right format. Straight up.

---

## 🚀 What it does

- Reads a text file with one target per line (supports `*.example.com`, `https://site.com/path`, bare domains, even already escaped crap like `\*\.thx\.com`).
- Converts them into proper regex for Burp’s **Host** field (or full scope rules if you want).
- Three output modes:
  - **Default** – just the host regex (e.g., `.*\.example\.com`). Perfect for quick copy‑pasta.
  - **`--tsv`** – tab‑separated values with Protocol, Host, Port, and File. Import‑ready for spreadsheets or automation.
  - **`--verbose`** – human‑readable with comments, in case you like to see what’s happening.

---

## ⚙️ Installation

```bash
git clone https://github.com/a-mashhoor/burp-scope-converter.git
cd burp-scope-converter
chmod +x scope_converter.py
```

No dependencies – it’s pure Python 3, baby.

---

## 💥 Usage

```bash
# Just give me the host regexes (default)
python scope_converter.py my_targets.txt > host_patterns.txt

# I need the full TSV for Burp's advanced scope
python scope_converter.py --tsv my_targets.txt > burp_rules.tsv

# Explain it to me like I'm five
python scope_converter.py --verbose my_targets.txt
```

### Input file example (`targets.txt`)

```
https://fiuu.com
*.merchant.razer.com
*.molpay.com
*.onlinepayment.com.my
https://payment.molthailand.com
razerapi.com
*\.thx\.com
```

### Default output

```
^fiuu\.com$
^.*\.merchant\.razer\.com$
^.*\.molpay\.com$
^.*\.onlinepayment\.com\.my$
^payment\.molthailand\.com$
^.*\.razerapi\.com$
^.*\.thx\.com$
```

Boom. Paste that into Burp’s **Host** field (with advanced scope enabled) and you’re done.

---

## 📝 Why this exists

Because clicking “Add” 50 times and manually escaping dots is for script kiddies who don’t have a script. Real hackers automate the boring stuff. Now get back to breaking things.

---

## 👤 Author

**a-mashhoor**
GitHub: [@a-mashhoor](https://github.com/a-mashhoor)
Pull requests welcome, issues tolerated, snark appreciated.

---

**Happy hunting!** 🕵️‍♂️
