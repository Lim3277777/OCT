"""Editable drawings, a cross-platform PNG preview, and an optional local PNG provider."""

from __future__ import annotations

import os
import struct
import subprocess
from dataclasses import dataclass
from pathlib import Path
from tempfile import TemporaryDirectory

from rdkit import Chem

from . import cdxml
from .layout import Drawing, unit


def _portable(d: Drawing) -> bytes:
    from rdkit.Chem.Draw import rdMolDraw2D as D
    from rdkit.Geometry import Point2D

    def point(z):
        return Point2D(z.real / 20, -z.imag / 20)

    marks = d.xy + d.plus + [c.at(i / 16) for c in d.curves for i in range(17)]
    x, y, u, v = cdxml._box(marks, 26)
    width, height = round(4 * (u - x)), round(4 * (v - y))
    if width * height > 16_000_000:
        raise ValueError("Use a smaller panel to keep labels readable.")
    pen = D.MolDraw2DCairo(width, height)
    opt = pen.drawOptions()
    opt.useBWAtomPalette()
    opt.prepareMolsBeforeDrawing = False
    opt.includeMetadata = False
    opt.padding = 0
    opt.fixedFontSize = 42
    opt.bondLineWidth = 3.2
    # An isolated ethene drawn as two parallel lines can be mistaken for
    # an equals sign, particularly when the other reactant is much larger.
    for group in Chem.GetMolFrags(d.mol):
        if len(group) != 2:
            continue
        for i in group:
            atom = d.mol.GetAtomWithIdx(i)
            if atom.GetAtomicNum() != 6 or atom.GetFormalCharge() or atom.GetIsotope():
                continue
            h = atom.GetTotalNumHs()
            if h:
                opt.atomLabels[i] = "CH" + (f"<sub>{h}</sub>" if h > 1 else "")
    pen.SetScale(width, height, point(complex(x, v)), point(complex(u, y)))
    pen.DrawMolecule(d.mol)
    pen.SetColour((0, 0, 0))
    pen.SetFillPolys(True)

    def line(a, b):
        pen.DrawLine(point(a), point(b))

    pen.SetLineWidth(3)
    for p in d.plus:
        line(p - 3, p + 3)
        line(p - 3j, p + 3j)
    for c in d.curves:
        pen.SetLineWidth(0.35)
        for p in c.dots:
            pen.DrawEllipse(point(p - 0.74 - 0.74j), point(p + 0.74 + 0.74j))
        pen.SetLineWidth(2.7)
        for i in range(48):
            line(c.at(i / 48), c.at((i + 1) / 48))
        z = unit(c.tip - c.c2)
        pen.SetLineWidth(0.4)
        pen.DrawTriangle(
            point(c.tip + 0.25 * z),
            point(c.tip + (-4.9 + 1.9j) * z),
            point(c.tip + (-4.9 - 1.9j) * z),
        )
    pen.FinishDrawing()
    return pen.GetDrawingText()


@dataclass
class Figure:
    cdxml: bytes
    png: bytes
    engine: str

    @property
    def size(self):
        return struct.unpack(">II", self.png[16:24])


def render(drawing: Drawing) -> Figure:
    """Choose the renderer once. A configured provider's failure is always surfaced."""
    xml = cdxml.write(drawing).encode("utf-8")
    provider = os.getenv("OCT_RENDERER")
    if provider is not None:
        exe = Path(provider)
        if not exe.is_absolute() or not exe.is_file():
            raise ValueError("Set OCT_RENDERER to an absolute path to a trusted local executable.")
        with TemporaryDirectory(prefix="oct-") as folder:
            src = Path(folder) / "figure.cdxml"
            out = Path(folder) / "figure.png"
            src.write_bytes(xml)
            try:
                subprocess.run(
                    [str(exe), str(src), str(out)],
                    cwd=folder,
                    capture_output=True,
                    stdin=subprocess.DEVNULL,
                    timeout=95,
                    check=True,
                )
                if out.is_symlink() or out.stat().st_size > 8_000_000:
                    raise ValueError("Invalid PNG output.")
                data = out.read_bytes()
            except (OSError, subprocess.SubprocessError):
                raise ValueError(
                    "The configured local renderer failed. No alternate image was used."
                ) from None
        engine = "local provider"
    else:
        data = _portable(drawing)
        engine = "RDKit"
    if (
        not data.startswith(b"\x89PNG\r\n\x1a\n")
        or data[12:16] != b"IHDR"
        or data[-8:-4] != b"IEND"
    ):
        raise ValueError("The renderer did not return a complete PNG.")
    fig = Figure(xml, data, engine)
    if not all(0 < n <= 20000 for n in fig.size):
        raise ValueError("Unexpected preview dimensions.")
    return fig


def destination(output: str, *extensions: str) -> Path:
    path = Path(output).expanduser()
    if not path.is_absolute() or path.suffix.lower() not in extensions:
        raise ValueError("Use an absolute output path ending in " + " or ".join(extensions) + ".")
    if path.is_symlink() or path.exists():
        raise ValueError("The output already exists. Choose a new name.")
    if not path.parent.is_dir():
        raise ValueError("Choose an existing output folder.")
    return path


def save(path: Path, content: bytes) -> None:
    with path.open("xb") as file:
        try:
            file.write(content)
            file.flush()
        except OSError:
            path.unlink(missing_ok=True)
            raise


def deliver(drawing: Drawing, output: str) -> dict[str, object]:
    path = destination(output, ".cdxml", ".png")
    figure = render(drawing)
    save(path, figure.cdxml if path.suffix.lower() == ".cdxml" else figure.png)
    return {
        "file": str(path),
        "preview_engine": figure.engine,
        "cdxml_graph_checked": True,
        "electron_pairs": len(drawing.curves),
        "components": len(Chem.GetMolFrags(drawing.mol)),
    }
