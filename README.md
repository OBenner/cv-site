# omiagkov@prod:~$

Personal site of **Oleg Miagkov** — tech lead data engineer · high-load data platforms · fintech.

The home page is a terminal. Notes are ordinary HTML pages with permanent URLs.

```
omiagkov@prod:~$ whoami
oleg miagkov · tech lead data engineer
high-load data platforms · fintech · 8+ years
team & tech lead · java · scala · go · python
location: russia · remote-friendly
status: open to interesting projects ✓

omiagkov@prod:~$ help
whoami · about · cv · cat stack.txt · ls projects/ · ls notes/ · contact · sudo hire
```

## features

- **interactive shell** — command history (`↑`/`↓`), tab completion, fish-style ghost autosuggestions while typing
- **`cat stack.txt`** — draws an interactive iceberg of the stack right in the terminal: BI is the visible tip, everything that holds it is below the waterline (click a depth, the sonar reports)
- **`cv`** — renders a minimalist resume timeline inline + a downloadable pdf
- **clickable everything** — project folders in `ls`, contacts, hint chips
- **easter eggs** — quite a few. trust your muscle memory: type what you would type in a real shell
- **zero dependencies** — static HTML, vanilla JS, no frameworks, no build step

## structure

| path | what |
|---|---|
| `index.html` | terminal, latest note and commands |
| `notes/index.html` | engineering notes archive |
| `notes/<slug>/index.html` | one article per directory, styled by `notes/notes.css` |
| `cv.pdf` | resume, generated — do not edit by hand |

## run locally

```bash
python -m http.server 8000 --bind 127.0.0.1
```

Open http://127.0.0.1:8000/ and try `ls notes/`, `cat notes/synloq-review.md` or the direct links. No install or build step.

## add a note

1. Copy `notes/synloq-review/` to `notes/<slug>/`. Change the article, date, title, description, canonical and Open Graph fields.
2. Add the entry at the top of `notes/index.html` with a relative `<slug>/` link.
3. In the home page `.latest` row, give the previous `data-note` link the `hidden` attribute and prepend the new visible link: `<a data-note="some-slug" href="notes/some-slug/">Title →</a>`. The terminal reads all these links once, including hidden ones, for `ls notes/` and `cat` completion.
4. Add the URL to `sitemap.xml`, update changed dates and run `python tools/test_notes.py` before publishing.

`// © 2026 oleg miagkov · mrobenner@gmail.com`
