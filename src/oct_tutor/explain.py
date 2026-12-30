"""An offline mechanism page with a direct answer and supporting evidence."""

from base64 import b64encode
from html import escape
from pathlib import Path
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, model_validator

from .chemistry import verify
from .layout import layout
from .render import Figure, destination, render, save


class Event(BaseModel):
    """One elementary event or one change of resonance contributor."""

    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)
    before: str = Field(min_length=1)
    after: str = Field(min_length=1)
    moves: list[str] = Field(min_length=1)
    notes: list[str] = Field(
        min_length=1,
        description="Explain the decisive evidence in the diagram. Group concerted moves and use as many lines as the question needs.",
    )
    left: str = Field(min_length=1)
    right: str = Field(min_length=1)
    reason: str = Field(
        default="",
        description="Optional short reason for an intermediate step. The final step uses answer.",
    )
    kind: Literal["reaction", "resonance"] = "reaction"

    @model_validator(mode="after")
    def validate_notes(self):
        if any(not text.strip() for text in self.notes):
            raise ValueError("Use nonempty notes that explain the result.")
        return self

    def diagrams(self, views=None):
        step = verify(self.before, self.after, self.moves)
        if self.kind == "resonance" and any(0 in (b["before"], b["after"]) for b in step.changes):
            raise ValueError("Resonance contributors must have the same sigma connections.")
        return layout(step.before, step.arrows, views=views), layout(step.after, views=views)


def _b64(data):
    return b64encode(data).decode("ascii")


def _picture(pic: Figure, label: str, width: int):
    return (
        f"<figure><figcaption><strong>{escape(label)}</strong></figcaption>"
        f'<div class="plate"><img width="{width}" alt="{escape(label)}" '
        f'src="data:image/png;base64,{_b64(pic.png)}"></div></figure>'
    )


def _panel(event, pair, cn, answer):
    a, b = pair
    sizes = [f.size for f in pair]
    width_a, width_b = a.size[0], b.size[0]
    high = max(h for w, h in sizes)
    stacked = width_a + width_b > 2600 or max(width_a, width_b) > 1600
    if stacked:
        scale = min(0.36, 850 / max(width_a, width_b), 480 / high)
        view = "stack"
        balance = ""
    else:
        ratio = width_a / width_b
        if ratio < 0.91:
            limits = (375, 465)
            balance = "wide-right"
        elif ratio > 1.1:
            limits = (465, 375)
            balance = "wide-left"
        else:
            limits = (420, 420)
            balance = ""
        scale = min(0.36, limits[0] / width_a, limits[1] / width_b, 390 / high)
        view = "row"
    left = _picture(a, event.left, round(scale * width_a))
    right = _picture(b, event.right, round(scale * width_b))
    arrow = "↔" if event.kind == "resonance" else "⟶"
    description = (
        ("共振式" if cn else "Resonance")
        if event.kind == "resonance"
        else ("生成" if cn else "Gives")
    )
    conclusion = answer.strip() or event.reason.strip()
    lines = [text for text in event.notes if text != conclusion]
    if conclusion:
        lines.append(conclusion)
    paragraphs = "".join(f"<p>{escape(text)}</p>" for text in lines)
    return (
        f'<section><div class="scheme {view} {balance}">{left}'
        f'<span class="change" aria-label="{description}">{arrow}</span>{right}</div>'
        f"{paragraphs}</section>"
    )


def explain_mechanism(
    title: str,
    answer: str,
    events: list[Event],
    output: str,
    language: Literal["zh", "en"] = "en",
    context: str = "",
    problem: str = "",
) -> dict[str, object]:
    """Create an offline page with electron-flow diagrams. Use a descriptive title. Write connected paragraphs in notes and put the chemical conclusion in answer. Do not invent a dialogue. Optional context is a short source label. If a student asks about a step in a longer problem, summarize the original task in problem, separately from the follow-up. Group concerted arrows together."""
    path = destination(output, ".html")
    if not title.strip() or not answer.strip() or not events:
        raise ValueError("Supply a title, conclusion and events to draw.")
    views = {}
    pairs = [event.diagrams(views) for event in events]
    cn = language == "zh"
    lang = "zh-Hans" if cn else "en"
    sections = []
    for i, (event, drawings) in enumerate(zip(events, pairs), 1):
        figures = [render(d) for d in drawings]
        sections.append(_panel(event, figures, cn, answer if i == len(events) else ""))
    base = Path(__file__).parent
    css = (base / "sheet.css").read_text(encoding="utf-8")
    logo = base / "oct.png"
    if not logo.is_file():
        logo = base.parent.parent / "skills/oct/assets/oct.png"
    brand = (
        f'<img class="brand" alt="" src="data:image/png;base64,{_b64(logo.read_bytes())}">'
        if logo.is_file()
        else ""
    )
    given = f'<p class="problem">{escape(problem.strip())}</p>' if problem.strip() else ""
    html = f"""<!doctype html><html lang="{lang}"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; img-src data:; style-src 'unsafe-inline'; base-uri 'none'; form-action 'none'">
<title>{escape(title)} · OCT · Organic Chemistry Tutor</title><style>{css}</style></head><body><main>
<header><div>{brand}<strong>OCT · Organic Chemistry Tutor</strong></div><b>{escape(context)}</b></header>
{given}<h1>{escape(title)}</h1>
{"".join(sections)}</main></body></html>"""
    save(path, html.encode("utf-8"))
    return {
        "file": str(path),
        "events": len(events),
        "figures": 2 * len(events),
        "preview_engine": figures[0].engine,
        "cdxml_graph_checked": True,
        "electron_pairs": sum(len(e.moves) for e in events),
    }
