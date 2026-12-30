"""Two-dimensional classroom sketches. Coordinates are points, y increasing downwards."""

from __future__ import annotations

import cmath
import math
from dataclasses import dataclass
from itertools import chain

from rdkit import Chem
from rdkit.Chem import rdDepictor

from .chemistry import Move


@dataclass(frozen=True)
class Curve:
    start: complex
    c1: complex
    c2: complex
    tip: complex
    dots: tuple[complex, ...]

    def at(self, t):
        u = 1 - t
        return (
            u**3 * self.start + 3 * u * u * t * self.c1 + 3 * u * t * t * self.c2 + t**3 * self.tip
        )


@dataclass
class Drawing:
    mol: Chem.Mol
    xy: list[complex]
    curves: list[Curve]
    plus: list[complex]


def unit(z):
    return z / abs(z) if abs(z) > 0.0001 else 1 + 0j


def _fold_diene(mol, ids, moves):
    """Show the s-cis arrangement in an acyclic [4+2] teaching diagram."""
    if len(moves) != 3 or len(Chem.GetMolFrags(mol)) != 2:
        return None
    if any(len(src) != 2 or len(dst) != 2 for src, dst in moves):
        return None
    partners = {}
    forming = {}
    middle = []
    for src, dst in moves:
        i, j = (ids[k] for k in src)
        bond = mol.GetBondBetweenAtoms(i, j)
        if (
            not bond
            or bond.GetBondTypeAsDouble() != 2
            or bond.IsInRing()
            or bond.GetStereo() != Chem.BondStereo.STEREONONE
        ):
            return None
        partners.update({i: j, j: i})
        a, b = (ids[k] for k in dst)
        if edge := mol.GetBondBetweenAtoms(a, b):
            if edge.IsInRing() or edge.GetBondTypeAsDouble() != 1:
                return None
            middle.append((a, b))
        else:
            forming.update({a: b, b: a})
    if len(middle) != 1 or len(partners) != 6 or len(forming) != 4:
        return None
    b, c = middle[0]
    if b not in partners or c not in partners:
        return None
    a, d = partners[b], partners[c]
    if a not in forming or d not in forming or partners.get(forming[a]) != forming[d]:
        return None
    # Pin only the six participating atoms. Let RDKit place substituents.
    from rdkit.Geometry import Point2D

    order = (a, b, c, d, forming[d], forming[a])
    diene = next(group for group in Chem.GetMolFrags(mol) if b in group)
    if len(set(order)) != 6 or forming[d] in diene:
        return None
    guide = [
        (0, 1),
        (-math.sqrt(0.75), 0.5),
        (-math.sqrt(0.75), -0.5),
        (0, -1),
        (2.8, -0.5),
        (2.8, 0.5),
    ]
    template = {i: Point2D(1.5 * x, 1.5 * y) for i, (x, y) in zip(order, guide)}
    rdDepictor.Compute2DCoords(mol, coordMap=template, canonOrient=False, bondLength=1.5)
    points = [complex(x, -y) * 20 for x, y, _ in mol.GetConformer().GetPositions()]
    # Avoid the unattached-fragment spacing RDKit may apply after fitting.
    for group in Chem.GetMolFrags(mol):
        fixed = [i for i in group if i in template]
        if not fixed:
            return None
        j = fixed[0]
        shift = complex(template[j].x, -template[j].y) * 20 - points[j]
        for i in group:
            points[i] += shift
    if any(abs(p - 42) < 19 for p in points) or any(
        abs(points[i] - points[j]) < 20 for i in diene for j in range(len(points)) if j not in diene
    ):
        return None
    origin = complex(50 - min(p.real for p in points), 88 - min(p.imag for p in points))
    return [z + origin for z in points], [origin + 42]


def _arrange(mol, ids, moves, *, alternative=False, turn=0):
    # Turn the two partners to face one another without reflecting a stereocenter.
    if alternative:
        from rdkit.Chem import rdCoordGen

        rdCoordGen.AddCoords(mol)
        scale = 30
    else:
        rdDepictor.Compute2DCoords(mol, bondLength=1.5)
        scale = 20
        # A drawn alpha H opposite the next carbon leaves no clear arc to the pi bond.
        for src, dst in moves:
            if len(src) != 2 or len(dst) != 2 or len(set(src) & set(dst)) != 1:
                continue
            h, c, other = (
                ids[next(iter(group))]
                for group in (set(src) - set(dst), set(src) & set(dst), set(dst) - set(src))
            )
            if (
                mol.GetAtomWithIdx(h).GetAtomicNum() == 1
                and mol.GetAtomWithIdx(c).GetAtomicNum() == 6
                and mol.GetAtomWithIdx(c).GetDegree() == 4
                and mol.GetBondBetweenAtoms(c, other) is not None
            ):
                from rdkit.Geometry import Point2D

                guide = {c: Point2D(0, 0), h: Point2D(1.5, 0), other: Point2D(0, 1.5)}
                rdDepictor.Compute2DCoords(mol, bondLength=1.5, coordMap=guide)
                break
    conf = mol.GetConformer()
    raw = [complex(p[0], -p[1]) * scale for p in conf.GetPositions()]
    groups = list(Chem.GetMolFrags(mol))
    anchor = {}
    for src, dest in moves:
        if len(dest) != 2:
            continue
        a, b = map(ids.get, dest)
        if not any(a in g and b in g for g in groups):
            anchor = {a, b}
            break
    # Keep spectator ions out of the gap that a transfer has to cross.
    if anchor:
        groups.sort(key=lambda group: anchor.isdisjoint(group))
    points = [0j] * len(raw)
    cursor = 50
    plus = []
    for k, g in enumerate(groups):
        center = sum(raw[i] for i in g) / len(g)
        focus = next((i for i in g if i in anchor), None)
        rotate = 1
        base = center
        if focus is not None:
            base = raw[focus]
            if abs(base - center) > 1:
                rotate = (1 if k == 0 else -1) / unit(base - center)
        if len(g) > 1:
            # Snap the first bond to a 30 degree increment without reflecting the graph.
            a = g[0]
            b = mol.GetAtomWithIdx(a).GetNeighbors()[0].GetIdx()
            angle = cmath.phase((raw[b] - raw[a]) * rotate)
            grid = math.pi / 6
            if not mol.GetBondBetweenAtoms(a, b).IsInRingSize(5):
                rotate *= cmath.exp(1j * (round(angle / grid) * grid - angle))
        if k == 1 and turn:
            rotate *= cmath.exp(1j * math.radians(turn))
        local = {i: (raw[i] - base) * rotate for i in g}
        x0 = min(p.real for p in local.values())
        if k:
            plus.append(complex(cursor - 28, 92))
        for i, p in local.items():
            points[i] = p + complex(cursor - x0, 92)
        cursor = max(points[i].real for i in g) + 56
    if len(groups) == 2 and len(groups[0]) == 1 and anchor:
        a = groups[0][0]
        b = next(i for i in anchor if i != a)
        if abs(points[b] - points[a]) > 110:
            near = points[b] - 44 - 59j
            if all(abs(points[i] - near) > 32 for i in groups[1]):
                points[a] = near
                plus.clear()
    # Leave a full bond length above the highest label and curve.
    shift = 1j * max(0, 88 - min(z.imag for z in points))
    return [p + shift for p in points], [p + shift for p in plus]


def _distance(z, a, b):
    d = b - a
    return abs(z - (a + d * max(0, min(1, ((z - a) / d).real)))) if d else abs(z - a)


def _clear_skeleton(mol, xy):
    """Reject crossings and atoms on unrelated bonds, even in arrow-free products."""

    def opposite(a, b, c, d):
        axis = (b - a).conjugate()
        return (axis * (c - a)).imag * (axis * (d - a)).imag < 0

    edges = [(b.GetBeginAtomIdx(), b.GetEndAtomIdx()) for b in mol.GetBonds()]
    for i, j in edges:
        a, b = xy[i], xy[j]
        if any(_distance(p, a, b) < 10 for k, p in enumerate(xy) if k != i and k != j):
            return False
        for k, h in edges:
            if i >= k or j == k or i == h or j == h:
                continue
            c, d = xy[k], xy[h]
            if opposite(a, b, c, d) and opposite(c, d, a, b):
                return False
    return all(abs(a - b) >= 13 for i, a in enumerate(xy) for b in xy[:i])


def _open_side(mol, points, ids, moves, *, substrate=None):
    """For a buried site, try a different view down one exocyclic single bond."""
    groups = Chem.GetMolFrags(mol)
    if len(groups) != 2:
        return
    left, right = groups
    if substrate is not None and substrate in right:
        left, right = right, left
    for _, dst in moves:
        sites = [ids[k] for k in dst]
        if len(sites) == 2 and sum(i in left for i in sites) == 1:
            break
    else:
        return
    focus = next(i for i in sites if i in left)
    origin = points[focus]
    for bond in mol.GetAtomWithIdx(focus).GetBonds():
        neighbor = bond.GetOtherAtomIdx(focus)
        if (
            bond.IsInRing()
            or bond.GetBondType() != Chem.BondType.SINGLE
            or mol.GetAtomWithIdx(neighbor).GetDegree() < 2
        ):
            continue
        cut = Chem.RWMol(mol)
        cut.RemoveBond(focus, neighbor)
        branch = next(g for g in Chem.GetMolFrags(cut) if neighbor in g)
        axis = unit(points[neighbor] - origin)
        local = {i: points[i] - origin for i in left}
        for i in branch:
            local[i] = axis**2 * local[i].conjugate()
        for angle in range(0, 360, 30):
            rotation = cmath.exp(1j * math.radians(angle))
            turned = {i: z * rotation for i, z in local.items()}
            if any(z.real > 31 and abs(z.imag) < 9 for z in turned.values()):
                continue
            edge = max(z.real for z in turned.values())
            shift = edge + 56 - min(points[i].real for i in right)
            xy = [
                turned[i] if i in turned else z + shift - 1j * origin.imag
                for i, z in enumerate(points)
            ]
            offset = complex(50 - min(z.real for z in xy), 88 - min(z.imag for z in xy))
            yield [z + offset for z in xy], [edge + 28 + offset]


def _oxygen_transfer(mol, ids, moves):
    """Match the four proposed bond shifts independently of atom numbering and order."""
    groups = Chem.GetMolFrags(mol)
    if (
        len(moves) != 4
        or len(groups) != 2
        or any(len(src) != 2 or len(dst) != 2 for src, dst in moves)
    ):
        return
    flow = {frozenset(ids[k] for k in src): frozenset(ids[k] for k in dst) for src, dst in moves}
    pattern = Chem.MolFromSmarts("[O;D1]=[C]-[O;D2]-[O;D2]-[#1]")
    for ox, carbon, inner, tip, h in mol.GetSubstructMatches(pattern):
        if flow.get(frozenset((ox, carbon))) != {ox, h} or flow.get(frozenset((inner, tip))) != {
            inner,
            carbon,
        }:
            continue
        acceptor = flow.get(frozenset((tip, h)), set()) - {tip}
        if len(acceptor) != 1:
            continue
        b = next(iter(acceptor))
        acid, alkene = sorted(groups, key=lambda g: tip not in g)
        if b not in alkene:
            continue
        for bond in mol.GetAtomWithIdx(b).GetBonds():
            a = bond.GetOtherAtomIdx(b)
            if bond.GetBondType() == Chem.BondType.DOUBLE and flow.get(frozenset((a, b))) == {
                a,
                tip,
            }:
                return acid, alkene, (a, b), (ox, carbon, inner, tip, h)


def _peracid_views(mol, ids, moves):
    """Place the peroxide O beside the alkene, with its H facing the carbonyl O."""
    match = _oxygen_transfer(mol, ids, moves)
    if not match:
        return
    acid, alkene, (a, b), (ox, carbon, inner, tip, h) = match
    # The chain is folded in bond-length units of 30 pt. Rotate the acyl group intact.
    tail = next(
        (
            i.GetIdx()
            for i in mol.GetAtomWithIdx(carbon).GetNeighbors()
            if i.GetIdx() not in (ox, inner)
        ),
        None,
    )
    order = sorted(moves, key=lambda pair: ids[pair[0][0]] not in alkene)
    for alternative in (False, True):
        raw, _ = _arrange(mol, ids, order, alternative=alternative)
        axis = unit(22 + 21j) / unit(raw[tail] - raw[carbon]) if tail is not None else 1
        local = {i: 51 + 12j + axis * (raw[i] - raw[carbon]) for i in acid}
        local.update({tip: 0j, h: 13 - 27j, inner: 22 + 21j, ox: 57 - 17j})
        # A slanted double bond leaves room for an arc on each side.
        base = -1j / unit(raw[b] - raw[a])
        turns = (base * cmath.exp(1j * math.radians(angle)) for angle in (60, -60, 120, -120))
        fronts = ([p * turn for p in raw] for turn in turns)
        sides = _open_side(mol, raw, ids, order, substrate=a)
        for points in chain(fronts, (xy for xy, _ in sides)):
            for flip in (False, True):
                xy = [p - points[a] for p in points]
                for i, z in local.items():
                    xy[i] = 112 + (z.conjugate() if flip else z)
                plus = 68 + 0j
                if any(
                    _distance(plus, xy[e.GetBeginAtomIdx()], xy[e.GetEndAtomIdx()]) < 13
                    for e in mol.GetBonds()
                ):
                    continue
                offset = complex(50 - min(z.real for z in xy), 88 - min(z.imag for z in xy))
                yield [z + offset for z in xy], [plus + offset]


def _arc(src, dst, pos, radius, side, reach, existing, inset, approach, charged):
    # A new bond is drawn toward the receiving atom. A pi shift aims at the existing bond.
    a = sum(pos[i] for i in src) / len(src)
    target = next(iter(set(dst) - set(src)), dst[0])
    b = sum(pos[i] for i in dst) / 2 if existing else pos[target]
    direct = unit(b - a)
    normal = direct * side * 1j
    start_dir = unit(direct * (0.24 if len(src) == 1 else 0.12) + normal)
    end_dir = unit(-direct * approach + normal)
    dots = ()
    if len(src) == 1:
        if charged and start_dir.real > 0.7 and start_dir.imag < 0:
            # Keep the lone pair clear of a charge superscript.
            start_dir = unit(0.18 - 1j)
        mid = a + start_dir * min(radius[src[0]], 6.8)
        dots = (mid - 1.65j * start_dir, mid + 1.65j * start_dir)
        start = mid + 2.6 * start_dir
    else:
        start = a + inset * start_dir
    gap = 3.5 if existing else radius[target] - 1
    tip = b + end_dir * gap
    height = reach * min(34, max(13, abs(b - a) * 0.31))
    return Curve(start, start + start_dir * height, tip + end_dir * height, tip, dots)


class _Crowded(ValueError):
    """The current spacing does not leave a clear arrow path."""


def _curves(mol, points, ids, moves, plus, *, cyclic=False):
    pos = {k: points[v] for k, v in ids.items()}
    small = {i for g in Chem.GetMolFrags(mol) if len(g) <= 2 for i in g}
    radius = {
        k: 9
        if mol.GetAtomWithIdx(v).GetAtomicNum() != 6
        or v in small
        or mol.GetAtomWithIdx(v).GetFormalCharge()
        else 5.8
        for k, v in ids.items()
    }
    bonds = [(points[b.GetBeginAtomIdx()], points[b.GetEndAtomIdx()]) for b in mol.GetBonds()]
    paths = []
    curves = []
    for src, dst in moves:
        existing = len(dst) == 2 and (
            cyclic or mol.GetBondBetweenAtoms(ids[dst[0]], ids[dst[1]]) is not None
        )
        options = []
        charged = mol.GetAtomWithIdx(ids[src[0]]).GetFormalCharge()
        inset = (
            4.45
            if len(src) == 2
            and mol.GetBondBetweenAtoms(ids[src[0]], ids[src[1]]).GetBondTypeAsDouble() > 1
            else 3.1
        )
        for side, approach in ((-1, 0.38), (1, 0.38), (-1, 1.15), (1, 1.15)):
            for reach in (1, 1.4, 1.85, 0.72, 0.45):
                c = _arc(src, dst, pos, radius, side, reach, existing, inset, approach, charged)
                # A cubic's speed is bounded by three times its longest control edge.
                # Keep successive points closer than the accepted bond clearance.
                longest = max(abs(c.c1 - c.start), abs(c.c2 - c.c1), abs(c.tip - c.c2))
                count = max(50, math.ceil(3 * longest / 2.8))
                samples = [c.at(i / count) for i in range(count + 1)]
                if any(
                    _distance(z, a, b) < 1.47
                    for a, b in bonds
                    for z in samples
                    if abs(z - (a + b) / 2) < 2 + abs(b - a) / 2
                ):
                    continue
                # Keep the curve off labels, the skeleton and earlier arrows.
                gap = min(
                    [abs(z - p) - radius[k] + 1.8 for z in samples for k, p in pos.items()]
                    + [_distance(z, a, b) - 2.25 for a, b in bonds for z in samples]
                    + [abs(z - p) - 5.6 for z in samples for p in paths + plus]
                    + [_distance(z, a, b) - 2 for a, b in bonds for z in c.dots]
                )
                score = (
                    max(0, -gap) * 100
                    + (reach if reach >= 1 else 2 - reach)
                    + approach * 0.28
                    + (0 if (c.c1 + c.c2).imag < (c.tip + c.start).imag else 0.15)
                )
                options.append((score, c, samples))
        if not options:
            raise _Crowded("An electron arrow would cross a bond.")
        score, c, samples = min(options, key=lambda option: option[0])
        if score > 78:
            raise _Crowded(
                "The arrows are too crowded for a reliable sketch. Show the structures separately."
            )
        paths.extend(samples + list(c.dots))
        curves.append(c)
    return curves


def _orient(xy, marks, ring, reference, groups):
    """Fit a shared ring before assigning wedges. Never copy stereo from another step."""
    center = sum(xy[i] for i in ring) / len(ring)
    offsets = [xy[i] - center for i in ring]
    fits = []
    for flip in (False, True):
        local = [p.conjugate() if flip else p for p in offsets]
        fit = sum(p.conjugate() * q for p, q in zip(local, reference))
        fits.append((abs(fit), flip, unit(fit)))
    _, flip, rotation = max(fits, key=lambda f: f[0])
    points = [(p.conjugate() if flip else p) * rotation for p in xy + marks]
    if len(groups) > 1:
        # Place spectators beside the scaffold, even when the scaffold turns.
        points = points[: len(xy)]
        cursor = 0
        for group in groups:
            if cursor:
                points.append(complex(cursor - 28, 0))
            local = points if ring[0] in group else xy
            start = min(local[i].real for i in group)
            middle = sum(local[i].imag for i in group) / len(group)
            for i in group:
                points[i] = local[i] + complex(cursor - start, -middle)
            cursor = max(points[i].real for i in group) + 56
    shift = complex(50 - min(z.real for z in points), 88 - min(z.imag for z in points))
    points = [z + shift for z in points]
    return points[: len(xy)], points[len(xy) :]


def layout(source: Chem.Mol, moves: list[Move] | None = None, *, views=None) -> Drawing:
    mol = Chem.Mol(source)
    acidic = [
        a.GetIdx()
        for a in mol.GetAtoms()
        if a.GetAtomicNum() == 8
        and a.GetFormalCharge() == 1
        and a.GetDegree() == 2
        and a.GetTotalNumHs() == 1
    ]
    if acidic:
        mol = Chem.AddHs(mol, onlyOnAtoms=acidic)
    ids = {a.GetAtomMapNum() or -(a.GetIdx() + 1): a.GetIdx() for a in mol.GetAtoms()}
    for a in mol.GetAtoms():
        a.SetAtomMapNum(0)
    Chem.Kekulize(mol, clearAromaticFlags=True)
    guide = _fold_diene(mol, ids, moves or [])
    groups = Chem.GetMolFrags(mol)
    rings = []
    if views is not None:
        labels = {v: k for k, v in ids.items()}
        main = max(groups, key=len)
        rings = [
            tuple(sorted(labels[i] for i in ring))
            for ring in mol.GetRingInfo().AtomRings()
            if ring[0] in main and len(ring) >= 5
        ]
    shared = next((key for key in (views or {}) if key in rings), None)
    if shared:
        owner = {i: n for n, group in enumerate(groups) for i in group}
        separate = all(len({owner[ids[k]] for k in src + dst}) == 1 for src, dst in moves or [])

    def candidates():
        if guide:
            yield guide
            return
        yield from _peracid_views(mol, ids, moves or [])
        turns = (0, 60, -60) if moves and len(groups) > 1 else (0,)
        for alternative in (False, True):
            for turn in turns:
                yield _arrange(mol, ids, moves or [], alternative=alternative, turn=turn)
        if moves:
            for turn in turns:
                points, _ = _arrange(mol, ids, moves, alternative=True, turn=turn)
                yield from _open_side(mol, points, ids, moves)

    problem = _Crowded("Overlapping atoms or bonds. Try a less crowded view of the structure.")
    for xy, marks in candidates():
        if not _clear_skeleton(mol, xy):
            continue
        if shared and not guide:
            aligned, signs = _orient(
                xy, marks, [ids[k] for k in shared], views[shared], groups if separate else ()
            )
            try:
                curves = _curves(mol, aligned, ids, moves or [], signs)
            except _Crowded:
                pass
            else:
                xy, marks = aligned, signs
                break
        try:
            curves = _curves(mol, xy, ids, moves or [], marks, cyclic=guide is not None)
        except _Crowded as error:
            problem = error
            continue
        break
    else:
        raise problem
    for key in rings:
        center = sum(xy[ids[k]] for k in key) / len(key)
        views.setdefault(key, [xy[ids[k]] - center for k in key])
    conf = mol.GetConformer()
    for i, z in enumerate(xy):
        conf.SetAtomPosition(i, (z.real / 20, -z.imag / 20, 0))
    Chem.WedgeMolBonds(mol, conf)
    return Drawing(mol, xy, curves, marks)
