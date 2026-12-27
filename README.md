# The Century Dictionary and Cyclopedia (1897)

**Transcription and proofreading in progress.** The edition covers the
eight dictionary volumes, the *Cyclopedia of Names* and the *Atlas*.
All ten come from the University of California’s set, scanned at 300 ppi
and held by the Internet Archive. See [volume one](https://archive.org/details/centurydictionary01whit)
or the [full list of scan identifiers](src/century/__init__.py).

## Help with the edition

- **Proofread.** At the [proofreading desk](https://ahaspel.github.io/century-edition/),
  compare your assigned pages with the scans. Leave a comment on the strip
  if a reading is doubtful.
- **Transcribe more pages.** The [contributor guide](docs/contributing.md)
  explains how to set a budget, run the transcription and return the pages
  in a pull request. This uses your own Anthropic API key and incurs charges.
- **Improve the checks.** The [proofreading flags](src/century/flags.py)
  use evidence from the book itself. For instance, a first headword that
  disagrees with the running head deserves a second look.

## How the text is recovered

[Wikikit](https://github.com/ahaspel/wikikit) divides a scan into columns
and cuts each column into strips between lines. A vision model transcribes
the strips into Wikisource markup. Proofreaders compare those readings with
the printed page. The [transcribed pages](data/supplied/) and the
[Century’s notation rules](src/century/rules.py) live here.

## Run a first test

Use Git, [uv](https://docs.astral.sh/uv/) and Python 3.12 or later.
Clone both repositories into the same parent directory. Skip the first
clone if you already have `wikikit` there.

```sh
git clone https://github.com/ahaspel/wikikit.git
git clone https://github.com/ahaspel/century-edition.git
cd century-edition
uv sync
uv run pytest -q tests/unit/test_profile.py
```

Run commands from this directory so [book.env](book.env) selects the
correct profile. The [project configuration](pyproject.toml) installs `../wikikit` in editable mode.
The test checks the volume and scan mappings without making paid API calls.

## License

The code is [MIT licensed](LICENSE). See the Internet Archive records linked
above for the source scans.
