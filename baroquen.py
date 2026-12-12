from pathlib import Path
import argparse
import subprocess
import shutil
import re

script_dir = Path(__file__).resolve().parent

parser = argparse.ArgumentParser(description="Compile a folder of markdown into a static site.")
parser.add_argument("-u", "--url", required=True, help="the site's public url, e.g. https://example.com")
parser.add_argument("-s", "--source-dir", required=True, type=Path, help="the folder of markdown and assets to compile")
parser.add_argument("-o", "--output-dir", default=Path("build"), type=Path, help="where to write the site (default: ./build)")
parser.add_argument("-t", "--html-template", default=script_dir / "default_template.html", type=Path, help="the pandoc html template (default: default_template.html next to this script)")
args = parser.parse_args()

src_dir = args.source_dir
out_dir = args.output_dir
template = args.html_template

# no trailing slash, since site_link adds one
site_url = args.url.rstrip("/")

# These regexes match the first header and image within an article,
# and page_title and page_image use those for thumbnails if a
# page is ever linked as an embed, like on discord or something.
heading_pattern = re.compile(r"^#\s+(.+?)\s*#*$", re.MULTILINE)
image_pattern = re.compile(r"!\[[^\]]*\]\(([^)\s]+)")


def page_title(text, relative):
    """The page's first H1, for the <title> and link preview cards."""
    heading = heading_pattern.search(text)
    if heading:
        return heading.group(1)

    # no H1, so fall back to the folder name, or "Home" at the root
    folder = relative.parent.name
    return folder.replace("_", " ").title() if folder else "Home"


def page_image(text, relative):
    """The page's first image, or None so the card falls back to plain text."""
    image = image_pattern.search(text)
    if image:
        return site_link(relative.parent / image.group(1))

    return None


def site_link(relative):
    """The public url of something in src, e.g. .../spool_generation/lizard.png"""
    return site_url + "/" + relative.as_posix()


def page_url(relative):
    """The page's canonical url, dropping the implicit "index" filename."""
    path = relative.parent if relative.stem == "index" else relative.with_suffix("")
    return site_url if path == Path(".") else site_link(path)


shutil.rmtree(out_dir, ignore_errors=True)

for src_item in src_dir.rglob("*"):
    relative = src_item.relative_to(src_dir)
    output_item = out_dir / relative

    if src_item.is_dir():
        output_item.mkdir(parents=True, exist_ok=True)

    elif src_item.suffix == ".md":
        output_item = output_item.with_suffix(".html")
        output_item.parent.mkdir(parents=True, exist_ok=True)

        text = src_item.read_text(encoding="utf-8")

        command = [
            "pandoc",
            str(src_item),
            "-o",
            str(output_item),
            # keep alt text on the img, but don't repeat it as a visible caption
            "-f",
            "markdown-implicit_figures",
            # stop long titles being wrapped in half inside a meta tag
            "--wrap=none",
            "--metadata",
            "title=" + page_title(text, relative),
            "--metadata",
            "page-url=" + page_url(relative),
            "--template=" + str(template)
        ]

        image = page_image(text, relative)
        if image:
            command += ["--metadata", "page-image=" + image]

        subprocess.run(command)

    else:
        # copy images, gifs, etc
        output_item.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src_item, output_item)
