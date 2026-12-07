"""File templates. Placeholders look like {{name}}."""

README = """# {{name}}

{{description}}

## Getting started

```bash
git clone <your-repo-url>
cd {{name}}
```

## Contributing

Contributions are welcome! Please read [CONTRIBUTING.md](CONTRIBUTING.md) and our
[Code of Conduct](CODE_OF_CONDUCT.md) before opening a pull request.

## License

Released under the {{license}} License. See [LICENSE](LICENSE).
"""

CONTRIBUTING = """# Contributing to {{name}}

Thanks for taking the time to contribute!

1. Fork the repository and create a branch: `git checkout -b my-change`
2. Make your change and add tests where it makes sense.
3. Commit with a clear message and push your branch.
4. Open a pull request describing what you changed and why.

Found a bug or have an idea? Open an issue first so we can discuss it.
"""

CODE_OF_CONDUCT = """# Code of Conduct

We want {{name}} to be a welcoming community for everyone.

- Be respectful and kind.
- Welcome newcomers and help them learn.
- Give and accept constructive feedback gracefully.
- No harassment, insults or discrimination of any kind.

Report unacceptable behavior to the maintainers ({{author}}).
Maintainers may remove comments, commits or contributors that break these rules.
"""

BUG_REPORT = """---
name: Bug report
about: Report something that is not working
labels: bug
---

**What happened?**

**Steps to reproduce**
1.
2.

**What did you expect?**

**Environment** (OS, version):
"""

FEATURE_REQUEST = """---
name: Feature request
about: Suggest an idea for {{name}}
labels: enhancement
---

**What problem would this solve?**

**Describe the solution you'd like**
"""

PR_TEMPLATE = """## What does this PR change?

## Checklist
- [ ] I read CONTRIBUTING.md
- [ ] Tests pass locally
"""

TEMPLATES = {
    "README.md": README,
    "CONTRIBUTING.md": CONTRIBUTING,
    "CODE_OF_CONDUCT.md": CODE_OF_CONDUCT,
    ".github/ISSUE_TEMPLATE/bug_report.md": BUG_REPORT,
    ".github/ISSUE_TEMPLATE/feature_request.md": FEATURE_REQUEST,
    ".github/pull_request_template.md": PR_TEMPLATE,
}

MIT = """MIT License

Copyright (c) {{year}} {{author}}

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
"""

UNLICENSE = """This is free and unencumbered software released into the public domain.

Anyone is free to copy, modify, publish, use, compile, sell, or distribute this
software, either in source code form or as a compiled binary, for any purpose,
commercial or non-commercial, and by any means.

For more information, please refer to <https://unlicense.org>
"""

LICENSES = {"MIT": MIT, "Unlicense": UNLICENSE}
