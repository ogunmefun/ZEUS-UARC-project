"""Round 5 (Claude): apply the five index.html edits reproducibly. Idempotent; --revert undoes them.
Usage: python merge_round5.py <path-to-site/index.html> [--revert]"""
import sys
from pathlib import Path

EDITION = "Round 5 review candidate · built on Round 4.5 · Dec 12, 2026"
EDITS = [
    ('<link rel="stylesheet" href="assets/round4/report.css">',
     '<link rel="stylesheet" href="assets/round4/report.css">\n<link rel="icon" type="image/svg+xml" href="assets/round5/favicon.svg">'),
    ('<link rel="stylesheet" href="assets/research.css"><script src="assets/research.js"></script></body>',
     '<link rel="stylesheet" href="assets/research.css"><script src="assets/research.js"></script>\n'
     '<link rel="stylesheet" href="assets/round5/polish.css"><script src="assets/round5/polish.js"></script></body>'),
    ('<span>Evidence is read from original NTSB reports. Generated answers are not presented as findings.</span></div></footer>',
     '<span>Evidence is read from original NTSB reports. Generated answers are not presented as findings.</span>'
     '<span class="r5-edition">RITA Research · ' + EDITION + '</span></div></footer>'),
    ('· Version 4.5 review candidate based on Unified II</p>',
     '· Version: ' + EDITION + '</p>'),
    (' <h2>About RITA</h2>',
     ' <h2>Display and keyboard</h2>\n'
     ' <form class="r5-settings" id="r5Settings" onsubmit="return false">\n'
     '  <fieldset><legend>Page spacing</legend>'
     '<label><input type="radio" name="r5density" value="comfortable"> Comfortable (default)</label>'
     '<label><input type="radio" name="r5density" value="compact"> Compact</label></fieldset>\n'
     '  <fieldset><legend>Keyboard</legend>'
     '<label><input type="checkbox" id="r5Slash"> Let the / key open All tools (Ctrl+K always works)</label></fieldset>\n'
     '  <p>These choices are kept in this browser only.</p>\n'
     ' </form>\n'
     ' <h2>About RITA</h2>'),
]

def main():
    p = Path(sys.argv[1]); revert = '--revert' in sys.argv
    with open(p, encoding='utf-8', newline='') as f:
        s = f.read()
    nl = '\r\n' if '\r\n' in s else '\n'
    for old, new in EDITS:
        old, new = old.replace('\n', nl), new.replace('\n', nl)
        if (new in s) != revert:
            continue                                  # already applied (or already reverted)
        a, b = (new, old) if revert else (old, new)
        if s.count(a) != 1:
            sys.exit(f'anchor not found exactly once: {a[:60]!r}')
        s = s.replace(a, b)
    with open(p, 'w', encoding='utf-8', newline='') as f:
        f.write(s)
    print('reverted' if revert else 'applied', len(EDITS), 'edits')

if __name__ == '__main__':
    main()
