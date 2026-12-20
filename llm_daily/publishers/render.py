"""Markdown to HTML for the web archive and for email bodies."""

import re

import markdown as _markdown
import nh3

# The Highlights prompt asks for "•" bullets, which Markdown does not treat as a list.
_BULLET_DOT = re.compile(r"^(\s*)•\s+", re.MULTILINE)


def to_html(md: str) -> str:
    """Render newsletter Markdown to an HTML fragment."""
    md = _BULLET_DOT.sub(r"\1- ", md)
    # A list needs a blank line before it to be recognised after a paragraph or heading.
    md = re.sub(r"(?m)^(?!\s*$)(?![-*+]\s|\d+\.\s|\s)(.+)\n(- )", r"\1\n\n\2", md)
    html = _markdown.markdown(md, extensions=["extra", "sane_lists"], output_format="html")
    return nh3.clean(
        html,
        tags={"p", "br", "hr", "strong", "em", "a", "code", "pre", "blockquote",
              "ul", "ol", "li", "h1", "h2", "h3", "h4", "h5", "h6",
              "table", "thead", "tbody", "tr", "th", "td"},
        attributes={"a": {"href", "title"}},
        url_schemes={"http", "https"},
    )
