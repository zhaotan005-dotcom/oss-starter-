"""Command-line entry point for oss-starter."""
import argparse
import datetime
import os
import sys

from . import __version__
from .templates import TEMPLATES, LICENSES


def render(text, ctx):
    for key, value in ctx.items():
        text = text.replace("{{" + key + "}}", value)
    return text


def generate(target, ctx, license_id="MIT", force=False):
    """Write the community files into `target`. Returns the list of written paths."""
    os.makedirs(target, exist_ok=True)
    files = dict(TEMPLATES)
    files["LICENSE"] = LICENSES[license_id]
    written = []
    for name, body in files.items():
        path = os.path.join(target, name)
        if os.path.exists(path) and not force:
            print(f"skip   {name} (exists, use --force to overwrite)")
            continue
        os.makedirs(os.path.dirname(path) or target, exist_ok=True)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(render(body, ctx))
        print(f"write  {name}")
        written.append(path)
    return written


def main(argv=None):
    p = argparse.ArgumentParser(
        prog="oss-starter",
        description="Add README, LICENSE, CONTRIBUTING, CODE_OF_CONDUCT and issue templates to a project.",
    )
    p.add_argument("name", help="project name")
    p.add_argument("-a", "--author", default="Your Name", help="copyright holder")
    p.add_argument("-d", "--description", default="A new open-source project.", help="one-line description")
    p.add_argument("-l", "--license", default="MIT", choices=sorted(LICENSES), help="license (default: MIT)")
    p.add_argument("-o", "--out", default=".", help="target directory (default: current)")
    p.add_argument("-f", "--force", action="store_true", help="overwrite existing files")
    p.add_argument("-V", "--version", action="version", version=f"%(prog)s {__version__}")
    args = p.parse_args(argv)

    ctx = {
        "name": args.name,
        "author": args.author,
        "description": args.description,
        "license": args.license,
        "year": str(datetime.date.today().year),
    }
    written = generate(args.out, ctx, args.license, args.force)
    print(f"\nDone: {len(written)} file(s) written to {os.path.abspath(args.out)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
