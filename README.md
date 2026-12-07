# oss-starter

A tiny, zero-dependency Python CLI that makes any folder "open-source ready" in one command.
Built for **MLH Global Hack Week: Open Source (Dec 4–10, 2026)**.

It generates the community files every good open-source repo should have:

- `README.md`
- `LICENSE` (MIT or Unlicense)
- `CONTRIBUTING.md`
- `CODE_OF_CONDUCT.md`
- `.github/ISSUE_TEMPLATE/` (bug report + feature request)
- `.github/pull_request_template.md`

## Usage

```bash
git clone https://github.com/zhaotan005-dotcom/oss-starter-.git
cd oss-starter-
pip install .

oss-starter my-project -a "Your Name" -d "What my project does" -o ../my-project
```

Or run it without installing:

```bash
python -m oss_starter my-project -o ../my-project
```

Options:

| Flag | Meaning |
| --- | --- |
| `-a, --author` | copyright holder |
| `-d, --description` | one-line project description |
| `-l, --license` | `MIT` (default) or `Unlicense` |
| `-o, --out` | target folder (default: current) |
| `-f, --force` | overwrite existing files |

Existing files are never overwritten unless you pass `--force`.

## Tests

```bash
python -m unittest discover -s tests -v
```

## Contributing

PRs welcome! See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

MIT, see [LICENSE](LICENSE).
