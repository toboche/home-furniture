"""Garderoba: wizualna książeczka montażowa 2D w stylu IKEA (HTML + SVG, bez CDN).
Czyta bezpośrednio garderoba/model.js, wyniki/otwory.json, wyniki/formatki.csv, wyniki/formatki_16mm.csv i podsumowanie.json.
Uruchom z katalogu głównego: python3 garderoba/montaz/instrukcja_ikea.py"""
import csv
import html
import json
import math
import os
import re
import subprocess

TU = os.path.dirname(os.path.abspath(__file__))
KAT = os.path.normpath(os.path.join(TU, '..'))
MODEL_JS = os.path.join(KAT, 'model.js')
OTWORY_JSON = os.path.join(KAT, 'wyniki', 'otwory.json')
FORMATKI_CSV = os.path.join(KAT, 'wyniki', 'formatki.csv')
FORMATKI16_CSV = os.path.join(KAT, 'wyniki', 'formatki_16mm.csv')
PODSUM_JSON = os.path.join(KAT, 'wyniki', 'podsumowanie.json')
WYJ = os.path.join(TU, 'instrukcja_ikea.html')


def esc(s):
    return html.escape(str(s), quote=True)


def load_model():
    js = (
        "const fs=require('fs'),vm=require('vm');"
        "const c=fs.readFileSync(process.argv[1],'utf8');"
        "const ctx={};vm.runInNewContext(c,ctx);"
        "process.stdout.write(JSON.stringify(ctx.HF_MODEL));"
    )
    out = subprocess.run(['node', '-e', js, MODEL_JS], check=True, capture_output=True, text=True).stdout
    return json.loads(out)


def load_otwory():
    with open(OTWORY_JSON, encoding='utf-8') as f:
        return json.load(f)


def load_csv(path):
    with open(path, encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f, delimiter=';'))


def load_podsumowanie():
    with open(PODSUM_JSON, encoding='utf-8') as f:
        return json.load(f)


def git_stamp():
    try:
        out = subprocess.run(
            ['git', 'log', '-1', '--format=%cs %h', '--', MODEL_JS],
            capture_output=True, text=True, cwd=TU, check=False
        ).stdout.strip()
        return out or '2026-12-29'
    except Exception:
        return '2026-12-29'


TOOL_ICONS = {
    'wkretarka': ('Wkrętarka (futerko 10 mm)', '<svg viewBox="0 0 36 36"><path d="M5 13h15l3 3v4l-3 2h-4l-1 8h-5l1-8H5z" fill="#fff" stroke="#141413" stroke-width="1.8" stroke-linejoin="round"/><path d="M23 16h5v4h-5zM28 18h5" fill="none" stroke="#141413" stroke-width="1.8" stroke-linecap="round"/><circle cx="10" cy="17" r="1.4" fill="#141413"/></svg>'),
    'sds_bez_udaru': ('Młotowiertarka SDS+ (Ø127 BEZ UDARU!)', '<svg viewBox="0 0 36 36"><path d="M4 12h16l3 2v5l-3 2h-3l-1 9h-4l1-9H4z" fill="#fff" stroke="#141413" stroke-width="1.8" stroke-linejoin="round"/><circle cx="29" cy="17" r="5" fill="#ffe299" stroke="#141413" stroke-width="1.8"/><path d="M18 21v7" stroke="#141413" stroke-width="2" stroke-linecap="round"/></svg>'),
    'wyrzynarka': ('Wyrzynarka + brzeszczot Bosch', '<svg viewBox="0 0 36 36"><path d="M6 22h24v4H6z" fill="#fff" stroke="#141413" stroke-width="1.8"/><path d="M9 22V12c0-2 2-3 5-3h10c2 0 3 2 3 4v9" fill="#ffe299" stroke="#141413" stroke-width="1.8"/><line x1="25" y1="26" x2="25" y2="33" stroke="#141413" stroke-width="2" stroke-linecap="round"/></svg>'),
    'hex': ('Bity HEX 4 / TX30 / PZ2', '<svg viewBox="0 0 36 36"><path d="M11 30V11l4-4h12" fill="none" stroke="#141413" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/><circle cx="27" cy="7" r="2" fill="#141413"/></svg>'),
    'katowa': ('Adapter kątowy 90° (6.11a)', '<svg viewBox="0 0 36 36"><path d="M8 26V14a4 4 0 0 1 4-4h14" fill="none" stroke="#141413" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/><circle cx="12" cy="14" r="3" fill="#ffe299" stroke="#141413" stroke-width="1.4"/></svg>'),
    'poziomica': ('Poziomica / laser', '<svg viewBox="0 0 36 36"><rect x="3" y="13" width="30" height="10" rx="2" fill="#fff" stroke="#141413" stroke-width="1.8"/><rect x="14" y="15" width="8" height="6" rx="1" fill="#ffe299" stroke="#141413" stroke-width="1.4"/><circle cx="18" cy="18" r="1.6" fill="#141413"/></svg>'),
    'sciski': ('Ściski 90° + jednoręczne', '<svg viewBox="0 0 36 36"><path d="M7 7v22h22" fill="none" stroke="#141413" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/><path d="M14 14l12 12M23 11l3 3" stroke="#141413" stroke-width="1.8" stroke-linecap="round"/><rect x="12" y="11" width="6" height="6" fill="#ffe299" stroke="#141413" stroke-width="1.5"/></svg>'),
    'mlotek': ('Młotek gumowy (biały obuch)', '<svg viewBox="0 0 36 36"><path d="M17 15v16" stroke="#141413" stroke-width="2.6" stroke-linecap="round"/><rect x="8" y="6" width="18" height="9" rx="2" fill="#fff" stroke="#141413" stroke-width="1.8"/><line x1="17" y1="6" x2="17" y2="15" stroke="#141413" stroke-width="1.4"/></svg>'),
    'pila': ('Piła do metalu / szlifierka', '<svg viewBox="0 0 36 36"><path d="M5 24h26M6 24V12c0-2 2-3 4-3h16c2 0 4 1 4 3v12" fill="none" stroke="#141413" stroke-width="1.8" stroke-linejoin="round"/><path d="M8 24l2 2 2-2 2 2 2-2 2 2 2-2 2 2 2-2 2 2" fill="none" stroke="#141413" stroke-width="1.3"/></svg>'),
    'druk3d': ('Wzorniki / podkładki 3D PET-G', '<svg viewBox="0 0 36 36"><rect x="6" y="7" width="24" height="22" rx="2" fill="#fff" stroke="#141413" stroke-width="1.8"/><path d="M6 23h24M18 11v6l-2 2h4l-2-2" fill="none" stroke="#141413" stroke-width="1.6" stroke-linejoin="round"/></svg>'),
    'miarka': ('Miarka + kątownik + ołówek', '<svg viewBox="0 0 36 36"><rect x="4" y="12" width="28" height="12" rx="1.5" fill="#ffe299" stroke="#141413" stroke-width="1.8"/><path d="M9 12v5M14 12v4M19 12v5M24 12v4M29 12v5" stroke="#141413" stroke-width="1.5"/></svg>'),
    'elektryk': ('Osprzęt (podłącza elektryk)', '<svg viewBox="0 0 36 36"><circle cx="18" cy="18" r="11" fill="#fff" stroke="#141413" stroke-width="1.8"/><path d="M19 9l-5 10h5l-2 8 6-11h-5z" fill="#ffe299" stroke="#141413" stroke-width="1.3" stroke-linejoin="round"/></svg>'),
}


def render_tool_pill(key):
    label, svg = TOOL_ICONS[key]
    return '<span class="tool-pill">%s<span>%s</span></span>' % (svg, esc(label))


class IsoSvg:
    def __init__(self, az_deg=38.0, el_deg=22.0, width=680, height=420, pad=42):
        self.az = math.radians(az_deg)
        self.el = math.radians(el_deg)
        self.width = width
        self.height = height
        self.pad = pad
        ca, sa = math.cos(self.az), math.sin(self.az)
        ce, se = math.cos(self.el), math.sin(self.el)
        self.view_dir = (ce * sa, se, ce * ca)
        self.right = (ca, 0.0, -sa)
        self.up = (-se * sa, ce, -se * ca)
        self.light = self._norm((0.38, 0.78, 0.50))
        self.polys = []
        self.lines = []
        self.overlays = []
        self.all_pts = []

    @staticmethod
    def _dot(a, b):
        return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]

    @staticmethod
    def _norm(v):
        l = math.sqrt(v[0] * v[0] + v[1] * v[1] + v[2] * v[2])
        return (v[0] / l, v[1] / l, v[2] / l) if l > 1e-12 else (0.0, 1.0, 0.0)

    def proj_raw(self, p):
        u = self._dot(p, self.right)
        v = -self._dot(p, self.up)
        d = self._dot(p, self.view_dir)
        return u, v, d

    def _shade(self, base_hex, nrm, is_ghost=False):
        if is_ghost:
            return '#f2efe9'
        r = (base_hex >> 16) & 255
        g = (base_hex >> 8) & 255
        b = base_hex & 255
        nd = max(0.0, self._dot(nrm, self.light))
        f = 0.80 + 0.22 * nd
        return '#%02x%02x%02x' % (
            min(255, max(0, int(round(r * f)))),
            min(255, max(0, int(round(g * f)))),
            min(255, max(0, int(round(b * f)))),
        )

    def add_box(self, it, style='installed', shift=(0.0, 0.0, 0.0), track_bounds=True):
        x0 = float(it['x']) + shift[0]
        y0 = float(it['y']) + shift[1]
        z0 = float(it['z']) + shift[2]
        w, h, d = float(it['w']), float(it['h']), float(it['d'])

        palette = {
            'ghost': (0xf0ede6, '#b0aaa0', 0.7, 0.45, '3,2'),
            'room': (0xe8e4dc, '#8e887e', 0.9, 0.82, ''),
            'installed': (0xebe6dd, '#2b2926', 1.05, 0.96, ''),
            'box16': (0xffffff, '#1f2937', 1.25, 0.98, ''),
            'new': (0xffe39a, '#141413', 1.65, 0.98, ''),
            'front': (0xd8efe9, '#141413', 1.55, 0.76, ''),
            'cut': (0xfecaca, '#b91c1c', 1.5, 0.55, '4,2'),
            'accent': (0xf59e0b, '#92400e', 1.4, 0.96, ''),
            'water': (0x60a5fa, '#1d4ed8', 1.2, 0.95, ''),
        }
        base_hex, edge_col, edge_w, opacity, dash = palette.get(style, palette['installed'])
        is_ghost = (style == 'ghost')

        step = 420.0
        nx = max(1, min(4, int(math.ceil(w / step))))
        ny = max(1, min(4, int(math.ceil(h / step))))
        nz = max(1, min(4, int(math.ceil(d / step))))

        defs = [
            (0, (x0, y0, z0 + d), (w, 0, 0), (0, h, 0), nx, ny, (0, 0, 1)),
            (1, (x0 + w, y0, z0), (-w, 0, 0), (0, h, 0), nx, ny, (0, 0, -1)),
            (2, (x0 + w, y0, z0 + d), (0, 0, -d), (0, h, 0), nz, ny, (1, 0, 0)),
            (3, (x0, y0, z0), (0, 0, d), (0, h, 0), nz, ny, (-1, 0, 0)),
            (4, (x0, y0 + h, z0 + d), (w, 0, 0), (0, 0, -d), nx, nz, (0, 1, 0)),
            (5, (x0, y0, z0), (w, 0, 0), (0, 0, d), nx, nz, (0, -1, 0)),
        ]
        front_ids = set()
        for fid, o, uv, vv, nu, nv, nrm in defs:
            if self._dot(nrm, self.view_dir) > 1e-6:
                front_ids.add(fid)
                fill = self._shade(base_hex, nrm, is_ghost)
                for i in range(nu):
                    u0, u1 = i / nu, (i + 1) / nu
                    for j in range(nv):
                        v0, v1 = j / nv, (j + 1) / nv
                        pts3 = [
                            (o[0] + uv[0] * u0 + vv[0] * v0, o[1] + uv[1] * u0 + vv[1] * v0, o[2] + uv[2] * u0 + vv[2] * v0),
                            (o[0] + uv[0] * u1 + vv[0] * v0, o[1] + uv[1] * u1 + vv[1] * v0, o[2] + uv[2] * u1 + vv[2] * v0),
                            (o[0] + uv[0] * u1 + vv[0] * v1, o[1] + uv[1] * u1 + vv[1] * v1, o[2] + uv[2] * u1 + vv[2] * v1),
                            (o[0] + uv[0] * u0 + vv[0] * v1, o[1] + uv[1] * u0 + vv[1] * v1, o[2] + uv[2] * u0 + vv[2] * v1),
                        ]
                        pr = [self.proj_raw(p) for p in pts3]
                        depth = sum(q[2] for q in pr) / 4.0
                        if style == 'room':
                            depth -= 45.0
                        if track_bounds:
                            for q in pr:
                                self.all_pts.append((q[0], q[1]))
                        self.polys.append((depth, [(q[0], q[1]) for q in pr], fill, opacity))

        verts = [
            (x0, y0, z0), (x0 + w, y0, z0), (x0 + w, y0 + h, z0), (x0, y0 + h, z0),
            (x0, y0, z0 + d), (x0 + w, y0, z0 + d), (x0 + w, y0 + h, z0 + d), (x0, y0 + h, z0 + d),
        ]
        raw_edges = [
            (0, 1, 1, 5), (1, 2, 1, 2), (2, 3, 1, 4), (3, 0, 1, 3),
            (4, 5, 0, 5), (5, 6, 0, 2), (6, 7, 0, 4), (7, 4, 0, 3),
            (0, 4, 3, 5), (1, 5, 2, 5), (2, 6, 2, 4), (3, 7, 3, 4),
        ]
        for a, b, f1, f2 in raw_edges:
            if (f1 not in front_ids) and (f2 not in front_ids):
                continue
            va, vb = verts[a], verts[b]
            seg_len = math.sqrt((vb[0] - va[0]) ** 2 + (vb[1] - va[1]) ** 2 + (vb[2] - va[2]) ** 2)
            nseg = max(1, min(4, int(math.ceil(seg_len / step))))
            for s in range(nseg):
                t0, t1 = s / nseg, (s + 1) / nseg
                pa = (va[0] + (vb[0] - va[0]) * t0, va[1] + (vb[1] - va[1]) * t0, va[2] + (vb[2] - va[2]) * t0)
                pb = (va[0] + (vb[0] - va[0]) * t1, va[1] + (vb[1] - va[1]) * t1, va[2] + (vb[2] - va[2]) * t1)
                qa, qb = self.proj_raw(pa), self.proj_raw(pb)
                dm = 0.5 * (qa[2] + qb[2]) + 2.5 - (45.0 if style == 'room' else 0.0)
                self.lines.append((dm, (qa[0], qa[1]), (qb[0], qb[1]), edge_col, edge_w, dash))

    def add_cyl(self, it, style='pipe', shift=(0.0, 0.0, 0.0), track_bounds=True):
        r = float(it['r'])
        length = float(it['len'])
        half = length * 0.5
        if it.get('t') == 'cyl':
            cx, cy, cz = float(it['cx']) + shift[0], float(it['cy']) + shift[1], float(it['z']) + half + shift[2]
            rot = 'z'
        else:
            cx, cy, cz = float(it['px']) + shift[0], float(it['py']) + shift[1], float(it['pz']) + shift[2]
            ax = it.get('ax', 'y')
            rot = 'x' if ax == 'x' else ('z' if ax == 'z' else 'y')

        def xf(p):
            x, y, z = p
            if rot == 'x':
                return (-y + cx, x + cy, z + cz)
            if rot == 'z':
                return (x + cx, -z + cy, y + cz)
            return (x + cx, y + cy, z + cz)

        def xn(n):
            x, y, z = n
            if rot == 'x':
                return self._norm((-y, x, z))
            if rot == 'z':
                return self._norm((x, -z, y))
            return self._norm((x, y, z))

        pal = {
            'pipe': (0xcbd5e1, '#1f2937', 1.25),
            'new': (0xffe08a, '#141413', 1.6),
            'rod': (0x94a3b8, '#141413', 1.2),
        }
        base_hex, edge_col, edge_w = pal.get(style, pal['pipe'])
        nseg = 12
        nlen = max(1, min(3, int(math.ceil(length / 320.0))))
        rings = []
        for li in range(nlen + 1):
            yl = -half + length * (li / nlen)
            ring = []
            for si in range(nseg):
                ang = 2.0 * math.pi * si / nseg
                ring.append(xf((r * math.cos(ang), yl, r * math.sin(ang))))
            rings.append(ring)

        for li in range(nlen):
            for si in range(nseg):
                s1 = (si + 1) % nseg
                ang = (si + 0.5) * 2.0 * math.pi / nseg
                nrm = xn((math.cos(ang), 0.0, math.sin(ang)))
                if self._dot(nrm, self.view_dir) < -0.05:
                    continue
                pts3 = [rings[li][si], rings[li][s1], rings[li + 1][s1], rings[li + 1][si]]
                pr = [self.proj_raw(p) for p in pts3]
                if track_bounds:
                    for q in pr:
                        self.all_pts.append((q[0], q[1]))
                depth = sum(q[2] for q in pr) / 4.0
                self.polys.append((depth, [(q[0], q[1]) for q in pr], self._shade(base_hex, nrm), 0.96))

        for end_idx, n_local in ((0, (0, -1, 0)), (nlen, (0, 1, 0))):
            nrm = xn(n_local)
            if self._dot(nrm, self.view_dir) > 0:
                pr = [self.proj_raw(p) for p in rings[end_idx]]
                depth = sum(q[2] for q in pr) / len(pr)
                self.polys.append((depth, [(q[0], q[1]) for q in pr], self._shade(base_hex, nrm), 0.96))
            for si in range(nseg):
                s1 = (si + 1) % nseg
                qa, qb = self.proj_raw(rings[end_idx][si]), self.proj_raw(rings[end_idx][s1])
                self.lines.append((0.5 * (qa[2] + qb[2]) + 2.5, (qa[0], qa[1]), (qb[0], qb[1]), edge_col, edge_w, ''))

    def add_cutout_poly(self, pts3, stroke='#b91c1c', fill='rgba(220,38,38,0.18)', dash='4,3'):
        pr = [self.proj_raw(p) for p in pts3]
        self.overlays.append(('poly', [(q[0], q[1]) for q in pr], fill, stroke, dash))

    def add_arrow_3d(self, p0, p1, label='', color='#b45309'):
        q0, q1 = self.proj_raw(p0), self.proj_raw(p1)
        self.all_pts.append((q0[0], q0[1]))
        self.all_pts.append((q1[0], q1[1]))
        self.overlays.append(('arrow', (q0[0], q0[1]), (q1[0], q1[1]), label, color))

    def add_callout_3d(self, p3, text, offset=(38, -22), color='#141413'):
        q = self.proj_raw(p3)
        self.overlays.append(('callout', (q[0], q[1]), offset, text, color))

    def render(self):
        if not self.all_pts:
            return '<svg viewBox="0 0 %d %d" class="iso-svg"></svg>' % (self.width, self.height)
        xs = [p[0] for p in self.all_pts]
        ys = [p[1] for p in self.all_pts]
        min_x, max_x = min(xs), max(xs)
        min_y, max_y = min(ys), max(ys)
        span_x = max(1.0, max_x - min_x)
        span_y = max(1.0, max_y - min_y)
        pad_l, pad_r, pad_t, pad_b = self.pad + 42, self.pad + 42, self.pad + 4, self.pad + 12
        avail_w = self.width - pad_l - pad_r
        avail_h = self.height - pad_t - pad_b
        scale = min(avail_w / span_x, avail_h / span_y)
        off_x = pad_l + (avail_w - span_x * scale) * 0.5 - min_x * scale
        off_y = pad_t + (avail_h - span_y * scale) * 0.5 - min_y * scale

        def to_px(pt):
            return (pt[0] * scale + off_x, pt[1] * scale + off_y)

        draw_items = []
        for depth, pts, fill, op in self.polys:
            draw_items.append((depth, 0, pts, fill, op))
        for depth, pa, pb, col, sw, dash in self.lines:
            draw_items.append((depth, 1, pa, pb, col, sw, dash))
        draw_items.sort(key=lambda item: (item[0], item[1]))

        out = [
            '<svg viewBox="0 0 %d %d" class="iso-svg" role="img" aria-label="Rysunek izometryczny kroku">' % (self.width, self.height),
            '<defs>',
            '<marker id="arr-k" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,1 L9,5 L0,9 z" fill="#b45309"/></marker>',
            '<marker id="arr-r" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,1 L9,5 L0,9 z" fill="#b91c1c"/></marker>',
            '<marker id="arr-b" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,1 L9,5 L0,9 z" fill="#141413"/></marker>',
            '</defs>',
        ]

        for it in draw_items:
            if it[1] == 0:
                _, _, pts, fill, op = it
                pstr = ' '.join('%.1f,%.1f' % to_px(p) for p in pts)
                if op < 0.99:
                    out.append('<polygon points="%s" fill="%s" fill-opacity="%.2f" stroke="%s" stroke-width="0.4"/>' % (pstr, fill, op, fill))
                else:
                    out.append('<polygon points="%s" fill="%s" stroke="%s" stroke-width="0.4"/>' % (pstr, fill, fill))
            else:
                _, _, pa, pb, col, sw, dash = it
                x1, y1 = to_px(pa)
                x2, y2 = to_px(pb)
                da = ' stroke-dasharray="%s"' % dash if dash else ''
                out.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%.2f" stroke-linecap="round"%s/>' % (x1, y1, x2, y2, col, sw, da))

        placed_boxes = []
        for ov in self.overlays:
            kind = ov[0]
            if kind == 'poly':
                _, pts, fill, stroke, dash = ov
                pstr = ' '.join('%.1f,%.1f' % to_px(p) for p in pts)
                out.append('<polygon points="%s" fill="%s" stroke="%s" stroke-width="1.8" stroke-dasharray="%s"/>' % (pstr, fill, stroke, dash))
            elif kind == 'arrow':
                _, pa, pb, lbl, col = ov
                x1, y1 = to_px(pa)
                x2, y2 = to_px(pb)
                mid_x, mid_y = 0.5 * (x1 + x2), 0.5 * (y1 + y2)
                mk = 'url(#arr-r)' if col == '#b91c1c' else ('url(#arr-b)' if col == '#141413' else 'url(#arr-k)')
                out.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#ffffff" stroke-width="5.5" stroke-linecap="round"/>' % (x1, y1, x2, y2))
                out.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="2.8" stroke-linecap="round" marker-end="%s"/>' % (x1, y1, x2, y2, col, mk))
                if lbl:
                    est = len(lbl) * 6.8 * 0.5 + 10.0
                    lx = max(est, min(self.width - est, mid_x))
                    out.append('<text x="%.1f" y="%.1f" text-anchor="middle" font-size="11" font-weight="800" fill="%s" stroke="#ffffff" stroke-width="3.6" paint-order="stroke">%s</text>' % (lx, mid_y - 8, col, esc(lbl)))
            elif kind == 'callout':
                _, pa, offset, text, col = ov
                x1, y1 = to_px(pa)
                est_w = len(text) * 7.6 + 14.0
                if offset[0] >= 0:
                    anc = 'start'
                    tx = max(12.0, min(self.width - est_w - 10.0, x1 + offset[0]))
                    text_x = tx + 4.0
                    bx0, bx1 = text_x, text_x + est_w
                else:
                    anc = 'end'
                    tx = max(est_w + 10.0, min(self.width - 12.0, x1 + offset[0]))
                    text_x = tx - 4.0
                    bx0, bx1 = text_x - est_w, text_x
                ty = max(18.0, min(self.height - 10.0, y1 + offset[1]))
                for _ in range(6):
                    hit = False
                    for obx0, obx1, oty in placed_boxes:
                        if bx0 < obx1 and bx1 > obx0 and abs(ty - oty) < 16.0:
                            ty = min(self.height - 10.0, oty + 17.0)
                            hit = True
                    if not hit:
                        break
                placed_boxes.append((bx0, bx1, ty))
                out.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#ffffff" stroke-width="3.2"/>' % (x1, y1, tx, ty - 3))
                out.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="1.2"/>' % (x1, y1, tx, ty - 3, col))
                out.append('<circle cx="%.1f" cy="%.1f" r="2.8" fill="%s" stroke="#ffffff" stroke-width="1"/>' % (x1, y1, col))
                out.append('<text x="%.1f" y="%.1f" text-anchor="%s" font-size="10.5" font-weight="700" fill="%s" stroke="#ffffff" stroke-width="3.6" paint-order="stroke">%s</text>' % (text_x, ty, anc, col, esc(text)))

        out.append('</svg>')
        return '\n'.join(out)


def circle_pts_xy(cx, cy, z_const, r, n=24):
    return [(cx + r * math.cos(2 * math.pi * i / n), cy + r * math.sin(2 * math.pi * i / n), z_const) for i in range(n)]


def starts(name, prefixes):
    return any(name.startswith(p) for p in prefixes)


def build_garderoba_iso(model, step_idx):
    items = model['items']
    P_N = ['NB-1:', 'NB-2:', 'NP:', 'NT:', 'NW:', 'NS-', 'NK:']
    P_GN = ['GNB-1:', 'GNB-2:', 'GND:', 'GNG:', 'GNP:', 'GNT:']
    P_L = ['LB1:', 'LB2:', 'LT:', 'LW:', 'LK:', 'LS-']
    P_GL = ['GLD:', 'GLB1:', 'GLB2:', 'GLT:', 'GLG:']
    P_S = ['S1B-', 'S1D:', 'S1C-', 'S2B-', 'S2D:', 'S2C-']
    P_NO = ['NO-1:', 'NO-2:', 'Kątownik osłony', 'Zatrzask magnetyczny']

    if step_idx == 0:
        iso = IsoSvg(az_deg=38, el_deg=22, width=680, height=400)
        for it in items:
            n = it['n']
            if it.get('layer') == 'Pion i gzyms':
                iso.add_box(it, 'room')
            elif n.startswith('Przewód wentylacyjny'):
                iso.add_cyl(it, 'new')
            elif n.startswith('Przewód wodny'):
                iso.add_box(it, 'water')
            elif n.startswith('Gniazdko'):
                iso.add_box(it, 'accent')
            elif n.startswith('Lampa'):
                iso.add_cyl(it, 'new')
            elif starts(n, ['LB1:', 'LB2:', 'GLB1:']):
                iso.add_box(it, 'new')
            elif n.startswith('Wycięcie w LB'):
                iso.add_box(it, 'cut')
        iso.add_cutout_poly(circle_pts_xy(317, 2415, 594, 63.5))
        iso.add_callout_3d((317, 2415, 594), 'GLB1: Ø127 (SDS+ BEZ UDARU!)', (45, -35), '#b91c1c')
        iso.add_callout_3d((120, 220, 585), 'LB1: WYCIĘCIE 184×335', (55, -20), '#b91c1c')
        iso.add_callout_3d((100, 195, 1480), 'LB2: 129×335 + Ø66–68 (PO PRZYMIARCE!)', (45, 22), '#141413')
        iso.add_callout_3d((1000, 2583, 1131), 'OSŁOŃ OCZKO (L1=1131, L2=1000)', (15, -28), '#b45309')
        return iso.render()

    if step_idx == 1:
        iso = IsoSvg(az_deg=38, el_deg=26, width=680, height=400)
        for it in items:
            if starts(it['n'], P_S):
                iso.add_box(it, 'new')
        iso.add_callout_3d((990, 990, 340), 'GD-SZ1 (16 MM W960, NL=500)', (35, -45), '#141413')
        iso.add_callout_3d((380, 990, 1020), 'GD-SZ2 (16 MM W960, NL=600)', (-35, 45), '#141413')
        iso.add_callout_3d((990, 910, 76), 'TYŁ DNA: 2× Ø6×10 (7 MM OD SPODU)', (45, -18), '#b91c1c')
        iso.add_callout_3d((380, 910, 700), 'KONFIRMATY 5×40 (5.15) — NIE 7×50!', (35, 36), '#b91c1c')
        return iso.render()

    if step_idx in (2, 3):
        iso = IsoSvg(az_deg=34, el_deg=20, width=680, height=400)
        for it in items:
            n = it['n']
            if it.get('layer') == 'Pion i gzyms':
                iso.add_box(it, 'room')
            elif n.startswith('Przewód wodny'):
                iso.add_box(it, 'water')
            elif starts(n, P_N):
                iso.add_box(it, 'new' if step_idx == 2 else 'installed')
            elif step_idx == 3 and starts(n, P_GN):
                iso.add_box(it, 'new', shift=(0.0, 70.0, 0.0))
        if step_idx == 2:
            iso.add_arrow_3d((1260, 1100, 980), (1260, 1100, 620), 'DOSUŃ DO ŚCIANY (ODS=5 MM)', '#b45309')
            iso.add_callout_3d((1264, 1090, 560), 'NP: 6× ZAŚLEPKA U702 (1D.6)', (45, 20), '#141413')
            iso.add_callout_3d((1550, 1750, 23), 'NT: KOTWY PRZEZ PODKŁADKI 5 MM', (35, -35), '#b91c1c')
        else:
            iso.add_arrow_3d((1260, 2500, 780), (1260, 2240, 480), 'PODNIEŚ GN NA N (PRZED L!)', '#b45309')
            iso.add_callout_3d((1260, 2190, 300), '6× Ø4,0×30 (5.6a) GND → NW', (40, 28), '#141413')
            iso.add_callout_3d((1500, 2400, 23), 'GNT: KOTWY PRZEZ PODKŁADKI 5 MM', (30, -35), '#141413')
        return iso.render()

    if step_idx in (4, 5):
        iso = IsoSvg(az_deg=44, el_deg=21, width=680, height=400)
        for it in items:
            n = it['n']
            if it.get('layer') == 'Pion i gzyms':
                iso.add_box(it, 'room')
            elif starts(n, P_N + P_GN):
                iso.add_box(it, 'ghost')
            elif starts(n, P_L):
                iso.add_box(it, 'new' if step_idx == 4 else 'installed')
            elif step_idx == 4 and n.startswith('Wycięcie w LB'):
                iso.add_box(it, 'cut')
            elif step_idx == 5 and starts(n, P_GL):
                iso.add_box(it, 'new')
        if step_idx == 4:
            iso.add_callout_3d((350, 1102, 1020), 'LK: 6× ŁĄCZNIK NA GÓRZE LK!', (55, -26), '#b91c1c')
            iso.add_callout_3d((350, 353, 1020), 'LS-1↔LT NA GÓRZE | POD BOKAMI X ≥ 189', (55, 22), '#b91c1c')
            iso.add_callout_3d((350, 2102, 1020), 'LW: Z DALA OD X=363 (DRĄŻEK)', (55, -28), '#141413')
            iso.add_callout_3d((180, 195, 1480), 'LB2: WYTRASUJ Ø66–68 NA SUCHO', (40, 36), '#141413')
        else:
            iso.add_callout_3d((350, 2138, 1020), '(a) GLD NA LW + 4× Ø4×30', (55, 32), '#141413')
            iso.add_callout_3d((350, 2350, 594), '(b) GLB1/GLB2 NA GÓRZE GLD', (55, -18), '#141413')
            iso.add_callout_3d((23, 2360, 1020), '(c) GLT + KOTWY 5 MM', (-30, -35), '#b91c1c')
            iso.add_callout_3d((350, 2564, 1020), '(d) GLG (ŁĄCZNIKI POD GLG!)', (55, -32), '#b91c1c')
        return iso.render()

    if step_idx in (6, 7):
        iso = IsoSvg(az_deg=38, el_deg=20 if step_idx == 6 else 18, width=680, height=400)
        for it in items:
            n = it['n']
            if it.get('layer') == 'Pion i gzyms':
                iso.add_box(it, 'room')
            elif starts(n, P_N + P_GN + P_L + P_GL):
                iso.add_box(it, 'ghost' if step_idx == 7 and starts(n, P_L + P_GL + P_GN) else 'installed')
            elif n.startswith('Przewód wentylacyjny'):
                iso.add_cyl(it, 'pipe')
            elif n.startswith('Przewód wodny'):
                iso.add_box(it, 'water')
            elif n.startswith('Gniazdko'):
                iso.add_box(it, 'new' if step_idx == 6 else 'accent')
            elif step_idx >= 6 and starts(n, ['Tuleja Ø125', 'Kratka wentylacyjna']):
                if it.get('t') in ('cyl', 'cyl3'):
                    iso.add_cyl(it, 'new' if step_idx == 6 else 'pipe')
                else:
                    iso.add_box(it, 'new' if step_idx == 6 else 'accent')
            elif step_idx == 7 and starts(n, P_NO):
                iso.add_box(it, 'new')
        if step_idx == 6:
            iso.add_callout_3d((317, 2415, 600), 'TULEJA Ø125 (60–80 MM) + KRATKA', (48, -32), '#b91c1c')
            iso.add_callout_3d((210, 195, 1480), 'SIMET PD60 (~21 MM) + SIMET W40 (NIE M3!)', (45, 24), '#b91c1c')
        else:
            iso.add_callout_3d((990, 290, 75), 'U GÓRY: 2× KĄTOWNIK 20×20 (5.13c)', (45, -36), '#141413')
            iso.add_callout_3d((1530, 80, 75), 'NA DOLE: 2× MAGNES (1D.13) + BLASZKA', (35, 32), '#141413')
        return iso.render()

    # Kroki 9 (MOVENTO + SZ1/SZ2 + F3/F4), 10 (Drążki), 11 (Fronty F1/F2)
    iso = IsoSvg(az_deg=38, el_deg=21, width=680, height=400)
    for it in items:
        n = it['n']
        if it.get('layer') == 'Pion i gzyms':
            iso.add_box(it, 'room')
        elif starts(n, P_N + P_GN + P_L + P_GL + P_NO):
            iso.add_box(it, 'installed')
        elif starts(n, ['Tuleja Ø125', 'Kratka wentylacyjna']):
            if it.get('t') in ('cyl', 'cyl3'):
                iso.add_cyl(it, 'pipe')
            else:
                iso.add_box(it, 'accent')
        elif step_idx >= 8 and starts(n, P_S):
            iso.add_box(it, 'box16' if step_idx > 8 else 'new')
        elif step_idx >= 8 and starts(n, ['F3:', 'F4:']):
            iso.add_box(it, 'new' if step_idx == 8 else 'front')
        elif step_idx >= 9 and n.startswith('Drążek na'):
            iso.add_cyl(it, 'new' if step_idx == 9 else 'rod')
        elif step_idx >= 10 and starts(n, ['F1:', 'F2:', 'Zawias wpuszczany']):
            iso.add_box(it, 'new' if step_idx == 10 else 'front')

    if step_idx == 8:
        iso.add_callout_3d((990, 980, 576), 'F3 (SZ1): 38,5 × 58,5 MM + 5.6b + M4 DIN 9021', (42, -32), '#b91c1c')
        iso.add_callout_3d((703, 980, 1020), 'F4 (SZ2): WAŁEK 609 MM | NIE OTWIERAĆ RAZEM!', (32, 36), '#b91c1c')
    elif step_idx == 9:
        iso.add_callout_3d((1000, 2037, 300), '2× 534 MM (N) — OŚ Y=2037', (45, -35), '#141413')
        iso.add_callout_3d((363, 2037, 1020), '876 MM (L) — ROZETY Ø3,5×16 (5.5a!)', (45, 25), '#b91c1c')
    else:
        iso.add_callout_3d((730, 2350, 576), 'F1 + F2: 173H7100 (1B.5) + 4× 86° (1B.2)', (-30, -45), '#b91c1c')
        iso.add_callout_3d((1264, 2350, 576), 'GNP: TIP-ON 956A1004 (ΔY ≥ 30 MM!)', (42, 28), '#b91c1c')
    return iso.render()


def lupka_wrap(title, body_svg, vb='0 0 360 280'):
    return (
        '<div class="lupka-box">'
        '<div class="lupka-head"><span class="lupka-ico" aria-hidden="true">&#9906;</span> %s</div>'
        '<svg viewBox="%s" class="lupka-svg">%s</svg>'
        '</div>'
    ) % (esc(title), vb, body_svg)


def garderoba_lupka(step_idx):
    if step_idx == 0:
        return lupka_wrap(
            'KROK 01: 18 MM U702 vs 16 MM W960 + Ø127 BEZ UDARU',
            '''
            <rect x="14" y="14" width="160" height="122" rx="6" fill="#ecfdf3" stroke="#166534" stroke-width="1.6"/>
            <text x="94" y="32" text-anchor="middle" font-size="10.2" font-weight="800" fill="#166534">36× KASZMIR 18 MM</text>
            <rect x="28" y="42" width="132" height="36" rx="4" fill="#d8cfc2" stroke="#141413" stroke-width="1.6"/>
            <text x="94" y="57" text-anchor="middle" font-size="9.2" font-weight="800">U702 ST9</text>
            <text x="94" y="71" text-anchor="middle" font-size="8.4" font-weight="700">KORPUSY + F1–F4</text>
            <text x="94" y="95" text-anchor="middle" font-size="8.8" font-weight="700" fill="#141413">Tylko w N i GN:</text>
            <text x="94" y="110" text-anchor="middle" font-size="8.8" fill="#166534" font-weight="800">Ø5 → Ø7 (Maro 6.5a)</text>
            <text x="94" y="124" text-anchor="middle" font-size="8.4" fill="#141413">+ fazownik 10,4 (6.5b)</text>

            <rect x="186" y="14" width="160" height="122" rx="6" fill="#fef2f2" stroke="#b91c1c" stroke-width="1.6"/>
            <text x="266" y="32" text-anchor="middle" font-size="10.2" font-weight="800" fill="#b91c1c">10× BIAŁA 16 MM</text>
            <rect x="200" y="42" width="132" height="36" rx="4" fill="#ffffff" stroke="#141413" stroke-width="1.6"/>
            <text x="266" y="57" text-anchor="middle" font-size="9.2" font-weight="800">W960 SM</text>
            <text x="266" y="71" text-anchor="middle" font-size="8.4" font-weight="700">TYLKO SZ1 + SZ2</text>
            <text x="266" y="95" text-anchor="middle" font-size="9.2" font-weight="800" fill="#b91c1c">NIE POSZERZAĆ Ø5!</text>
            <text x="266" y="110" text-anchor="middle" font-size="8.6" fill="#141413">Tylko stożkowo pogłębić</text>
            <text x="266" y="124" text-anchor="middle" font-size="8.6" font-weight="700" fill="#141413">pod konfirmaty 5×40 (5.15)</text>

            <rect x="14" y="148" width="332" height="118" rx="6" fill="#fffdf7" stroke="#141413" stroke-width="1.5"/>
            <text x="180" y="168" text-anchor="middle" font-size="10.2" font-weight="800" fill="#b91c1c">GLB1 Ø127 MM — UWAGA NA TRZPIEŃ HEX 11 MM!</text>
            <text x="180" y="189" text-anchor="middle" font-size="9.2" fill="#141413">Futerko wkrętarki = 10 mm → HEX 11 mm NIE WEJDZIE!</text>
            <text x="180" y="209" text-anchor="middle" font-size="9.4" font-weight="800" fill="#166534">Młotowiertarka z uchwytem SDS+ 13 mm BEZ UDARU!</text>
            <text x="180" y="230" text-anchor="middle" font-size="8.9" fill="#141413">Przewód wentylacyjny dociąć na 573 mm od tyłu (3 mm przed GLB1).</text>
            <text x="180" y="249" text-anchor="middle" font-size="8.8" font-weight="700" fill="#b45309">Otwór Ø66–68 w LB2 trasować dopiero po przymiarce na sucho!</text>
            '''
        )
    if step_idx == 1:
        return lupka_wrap(
            'KROK 02: SKRZYNKI 16 MM (5×40 + Ø6×10 + T51.7601)',
            '''
            <rect x="14" y="14" width="160" height="128" rx="6" fill="#fffdf7" stroke="#141413" stroke-width="1.5"/>
            <text x="94" y="32" text-anchor="middle" font-size="10.2" font-weight="800" fill="#141413">TYŁ DNA (BEZ PODCIĘĆ)</text>
            <rect x="30" y="48" width="16" height="72" fill="#ffffff" stroke="#141413" stroke-width="1.5"/>
            <rect x="46" y="88" width="112" height="18" fill="#ffe39a" stroke="#141413" stroke-width="1.6"/>
            <circle cx="62" cy="97" r="4.5" fill="#b91c1c"/>
            <text x="108" y="80" text-anchor="middle" font-size="9" font-weight="800" fill="#b91c1c">Ø6×10 (T65.1000.02)</text>
            <text x="108" y="120" text-anchor="middle" font-size="8.6" font-weight="700" fill="#141413">7 mm od spodu dna</text>
            <text x="108" y="133" text-anchor="middle" font-size="8.6" fill="#4b5563">11 mm od lica boku</text>

            <rect x="186" y="14" width="160" height="128" rx="6" fill="#fef2f2" stroke="#b91c1c" stroke-width="1.6"/>
            <text x="266" y="30" text-anchor="middle" font-size="10" font-weight="800" fill="#b91c1c">SPRZĘGŁA T51.7601</text>
            <text x="266" y="45" text-anchor="middle" font-size="8.6" font-weight="700" fill="#141413">DNO 16 MM (S1D / S2D)</text>
            <rect x="202" y="51" width="128" height="20" fill="#ffffff" stroke="#141413" stroke-width="1.5"/>
            <rect x="220" y="71" width="92" height="16" rx="2" fill="#ffe39a" stroke="#141413" stroke-width="1.4"/>
            <line x1="245" y1="87" x2="245" y2="57" stroke="#166534" stroke-width="2.6"/>
            <line x1="287" y1="87" x2="287" y2="57" stroke="#166534" stroke-width="2.6"/>
            <text x="266" y="108" text-anchor="middle" font-size="9.4" font-weight="800" fill="#166534">TAK ✓: Ø3,5×15 (5.5b)</text>
            <text x="266" y="124" text-anchor="middle" font-size="8.8" font-weight="800" fill="#b91c1c">NIE ✗: 3,5×16 ani 4×16!</text>

            <rect x="14" y="152" width="332" height="112" rx="6" fill="#ecfdf3" stroke="#166534" stroke-width="1.5"/>
            <text x="180" y="172" text-anchor="middle" font-size="10.2" font-weight="800" fill="#166534">DOCIĘCIE WAŁKA SYNCHRONIZACJI T60.1125W (1B.3)</text>
            <rect x="30" y="190" width="92" height="20" rx="3" fill="#ffe39a" stroke="#141413" stroke-width="1.5"/>
            <text x="76" y="204" text-anchor="middle" font-size="9.2" font-weight="800">SZ1: 267 MM</text>
            <rect x="128" y="190" width="166" height="20" rx="3" fill="#ffe39a" stroke="#141413" stroke-width="1.5"/>
            <text x="211" y="204" text-anchor="middle" font-size="9.2" font-weight="800">SZ2: 609 MM</text>
            <rect x="298" y="190" width="34" height="20" rx="3" fill="#e5e2dc" stroke="#9ca3af" stroke-dasharray="3,2"/>
            <text x="180" y="232" text-anchor="middle" font-size="9.2" font-weight="700" fill="#141413">267 + 609 = 876 mm ≤ 1125 mm (1 wałek!)</text>
            <text x="180" y="250" text-anchor="middle" font-size="8.8" font-weight="800" fill="#b91c1c">Łby konfirmatów 5×40 (5.15) licować na równo z płytą!</text>
            '''
        )
    if step_idx == 2:
        return lupka_wrap(
            'KROK 03: PODKŁADKA 5 MM (ODS) + 6× ZAŚLEPKA NP',
            '''
            <rect x="14" y="14" width="332" height="134" rx="6" fill="#fffdf7" stroke="#141413" stroke-width="1.5"/>
            <text x="180" y="33" text-anchor="middle" font-size="10.2" font-weight="800" fill="#141413">KOTWIENIE NT PRZEZ PODKŁADKĘ 5 MM PET-G</text>
            <rect x="28" y="50" width="108" height="74" fill="#e5e2dc" stroke="#141413" stroke-width="1.5"/>
            <text x="82" y="114" text-anchor="middle" font-size="8.8" font-weight="700">ŚCIANA TYLNA</text>
            <rect x="136" y="64" width="14" height="46" fill="#ffe39a" stroke="#b45309" stroke-width="1.6"/>
            <rect x="150" y="50" width="26" height="74" fill="#ebe6dd" stroke="#141413" stroke-width="1.6"/>
            <text x="163" y="136" text-anchor="middle" font-size="8.8" font-weight="700">NT 18</text>
            <rect x="64" y="80" width="72" height="14" rx="2" fill="#dc2626" fill-opacity="0.35" stroke="#b91c1c" stroke-width="1.3"/>
            <line x1="56" y1="87" x2="196" y2="87" stroke="#141413" stroke-width="3.2"/>
            <rect x="177" y="74" width="6" height="26" fill="#166534"/>
            <text x="266" y="68" text-anchor="middle" font-size="9.2" font-weight="800" fill="#b45309">PODKŁADKA U 5 MM PET-G</text>
            <text x="266" y="86" text-anchor="middle" font-size="9" font-weight="700">5.1 DuoPower 8×65</text>
            <text x="266" y="102" text-anchor="middle" font-size="9" font-weight="700">5.2a CPW 6,0×100 TX30</text>
            <text x="266" y="118" text-anchor="middle" font-size="9" font-weight="700" fill="#166534">5.2b M6 DIN 9021</text>

            <rect x="14" y="158" width="332" height="106" rx="6" fill="#ecfdf3" stroke="#166534" stroke-width="1.5"/>
            <text x="180" y="178" text-anchor="middle" font-size="10.2" font-weight="800" fill="#166534">POSTAWIENIE N + 6× ZAŚLEPKA KASZMIR U702</text>
            <text x="180" y="199" text-anchor="middle" font-size="9.2" fill="#141413">Przekątna boku NB: √(2120² + 571²) = 2197 mm &lt; sufit 2586 mm</text>
            <text x="180" y="218" text-anchor="middle" font-size="9.0" fill="#141413">79× konfirmat 7×50 (1D.4) + 4–6× komandorek 1D.9 (NS-4/5 przy NP)</text>
            <text x="180" y="238" text-anchor="middle" font-size="9" font-weight="800" fill="#166534">6× zaślepka 14 mm Kaszmir 5981 BS (1D.6) na łby w NP</text>
            '''
        )
    if step_idx == 3:
        return lupka_wrap(
            'KROK 04: GN PRZEZ DRZWI (694) + PRZED KORPUSEM L!',
            '''
            <rect x="14" y="14" width="332" height="122" rx="6" fill="#ecfdf3" stroke="#166534" stroke-width="1.6"/>
            <text x="180" y="34" text-anchor="middle" font-size="10.4" font-weight="800" fill="#166534">ZŁOŻYĆ POZA GARDEROBĄ → WNIEŚĆ PRZEZ DRZWI</text>
            <rect x="44" y="48" width="96" height="76" fill="#fff" stroke="#141413" stroke-width="2" stroke-dasharray="5,3"/>
            <text x="92" y="68" text-anchor="middle" font-size="9.2" font-weight="800">DRZWI 694 MM</text>
            <rect x="56" y="76" width="72" height="44" fill="#ffe39a" stroke="#141413" stroke-width="1.6"/>
            <text x="92" y="102" text-anchor="middle" font-size="8.8" font-weight="800">GN: 462×571</text>
            <text x="242" y="74" text-anchor="middle" font-size="9.8" font-weight="800" fill="#166534">MIEŚCI SIĘ Z LUZEM!</text>
            <text x="242" y="92" text-anchor="middle" font-size="9" fill="#141413">Podnieść na NW ZANIM</text>
            <text x="242" y="107" text-anchor="middle" font-size="9" font-weight="800" fill="#b91c1c">powstanie korpus L!</text>

            <rect x="14" y="148" width="332" height="116" rx="6" fill="#fffdf7" stroke="#141413" stroke-width="1.5"/>
            <text x="180" y="168" text-anchor="middle" font-size="10.2" font-weight="800" fill="#141413">SPIĘCIE GND → NW (6× Ø4,0×30 = 5.6a)</text>
            <rect x="48" y="186" width="264" height="22" fill="#ffe39a" stroke="#141413" stroke-width="1.5"/>
            <text x="180" y="201" text-anchor="middle" font-size="9.2" font-weight="800">GND (18 MM)</text>
            <rect x="48" y="208" width="264" height="22" fill="#ebe6dd" stroke="#141413" stroke-width="1.5"/>
            <text x="180" y="223" text-anchor="middle" font-size="9.2" font-weight="800">NW (18 MM)</text>
            <line x1="76" y1="184" x2="76" y2="225" stroke="#b91c1c" stroke-width="2.6"/>
            <line x1="118" y1="184" x2="118" y2="225" stroke="#b91c1c" stroke-width="2.6"/>
            <line x1="242" y1="184" x2="242" y2="225" stroke="#b91c1c" stroke-width="2.6"/>
            <line x1="284" y1="184" x2="284" y2="225" stroke="#b91c1c" stroke-width="2.6"/>
            <text x="180" y="248" text-anchor="middle" font-size="9" font-weight="700" fill="#141413">Wkręcać z dala od konfirmatów + zakotwić GNT przez 5 mm</text>
            '''
        )
    if step_idx == 4:
        return lupka_wrap(
            'KROK 05: POŁOŻENIE ~38 ŁĄCZNIKÓW NAROŻNYCH W L',
            '''
            <rect x="14" y="14" width="332" height="250" rx="6" fill="#fffdf7" stroke="#141413" stroke-width="1.5"/>
            <text x="180" y="33" text-anchor="middle" font-size="10.2" font-weight="800" fill="#141413">PRZEKRÓJ PIONOWY KORPUSU L (BEZ KONFIRMATÓW!)</text>
            <rect x="28" y="48" width="20" height="162" fill="#ebe6dd" stroke="#141413" stroke-width="1.4"/>
            <text x="38" y="130" text-anchor="middle" font-size="8.2" font-weight="800" transform="rotate(-90 38 130)">LT (OD 335)</text>
            <rect x="28" y="210" width="42" height="36" fill="#d4cfc4" stroke="#141413" stroke-width="1.4"/>
            <text x="49" y="232" text-anchor="middle" font-size="8.2" font-weight="800">GZYMS</text>

            <rect x="48" y="48" width="134" height="12" fill="#ffe39a" stroke="#141413" stroke-width="1.4"/>
            <text x="190" y="57" font-size="8.6" font-weight="700">LW (z dala od X=363)</text>

            <rect x="48" y="106" width="134" height="12" fill="#ffe39a" stroke="#141413" stroke-width="1.4"/>
            <rect x="50" y="96" width="14" height="10" fill="#b91c1c"/>
            <rect x="114" y="96" width="14" height="10" fill="#b91c1c"/>
            <text x="190" y="108" font-size="8.6" font-weight="800" fill="#b91c1c">LK: 6× NA GÓRZE LK!</text>
            <text x="190" y="120" font-size="8" fill="#b91c1c">(pod LK pracuje SZ2/F4)</text>

            <rect x="48" y="146" width="134" height="12" fill="#f3efe6" stroke="#141413" stroke-width="1.3"/>
            <rect x="48" y="176" width="134" height="12" fill="#f3efe6" stroke="#141413" stroke-width="1.3"/>
            <text x="190" y="162" font-size="8.3" fill="#141413">LS-3, LS-2: przykręć do półki</text>
            <text x="190" y="174" font-size="8.3" fill="#141413">PRZED wsunięciem (243 mm)</text>

            <rect x="48" y="204" width="134" height="12" fill="#ffe39a" stroke="#141413" stroke-width="1.4"/>
            <rect x="50" y="194" width="14" height="10" fill="#b91c1c"/>
            <rect x="130" y="216" width="14" height="10" fill="#166534"/>
            <text x="190" y="206" font-size="8.6" font-weight="800" fill="#b91c1c">LS-1↔LT: 2× NA GÓRZE!</text>
            <text x="190" y="219" font-size="8.2" font-weight="700" fill="#166534">Pod LS-1 (boki): X ≥ 189</text>
            <text x="180" y="256" text-anchor="middle" font-size="8.3" font-weight="700" fill="#141413">~38× 1D.9 Kaszmir + Ø3,5×15 (5.5b) + adapter 90° (6.11a)</text>
            '''
        )
    if step_idx == 5:
        return lupka_wrap(
            'KROK 06: ŚCISŁA KOLEJNOŚĆ SKŁADANIA GL (a → b → c → d)',
            '''
            <rect x="14" y="14" width="332" height="250" rx="6" fill="#fffdf7" stroke="#141413" stroke-width="1.5"/>
            <rect x="28" y="28" width="146" height="104" rx="6" fill="#ecfdf3" stroke="#166534" stroke-width="1.5"/>
            <text x="101" y="47" text-anchor="middle" font-size="10.2" font-weight="800" fill="#166534">(a) GLD NA LW</text>
            <rect x="44" y="72" width="114" height="18" fill="#ffe39a" stroke="#141413" stroke-width="1.4"/>
            <rect x="44" y="90" width="114" height="18" fill="#ebe6dd" stroke="#141413" stroke-width="1.4"/>
            <text x="101" y="122" text-anchor="middle" font-size="8.6" font-weight="700">4× Ø4,0×30 (5.6a) w LW</text>

            <rect x="186" y="28" width="146" height="104" rx="6" fill="#ecfdf3" stroke="#166534" stroke-width="1.5"/>
            <text x="259" y="47" text-anchor="middle" font-size="10.2" font-weight="800" fill="#166534">(b) GLB1 + GLB2</text>
            <rect x="206" y="56" width="14" height="50" fill="#ffe39a" stroke="#141413" stroke-width="1.4"/>
            <rect x="298" y="56" width="14" height="50" fill="#ffe39a" stroke="#141413" stroke-width="1.4"/>
            <rect x="220" y="92" width="78" height="14" fill="#ebe6dd" stroke="#141413" stroke-width="1.3"/>
            <rect x="221" y="82" width="10" height="10" fill="#b91c1c"/>
            <rect x="287" y="82" width="10" height="10" fill="#b91c1c"/>
            <text x="259" y="122" text-anchor="middle" font-size="8.6" font-weight="800" fill="#b91c1c">Łączniki NA GÓRZE GLD!</text>

            <rect x="28" y="144" width="146" height="108" rx="6" fill="#fffbeb" stroke="#d97706" stroke-width="1.5"/>
            <text x="101" y="163" text-anchor="middle" font-size="10.2" font-weight="800" fill="#b45309">(c) PLECY GLT</text>
            <rect x="38" y="176" width="16" height="52" fill="#ffe39a" stroke="#141413" stroke-width="1.4"/>
            <text x="114" y="194" text-anchor="middle" font-size="8.6" font-weight="700">Wsunąć, skręcić</text>
            <text x="114" y="208" text-anchor="middle" font-size="8.6" font-weight="700">i ZAKOTWIĆ</text>
            <text x="114" y="223" text-anchor="middle" font-size="8.2" font-weight="800" fill="#b91c1c">przez podkł. 5 mm</text>

            <rect x="186" y="144" width="146" height="108" rx="6" fill="#fef2f2" stroke="#b91c1c" stroke-width="1.5"/>
            <text x="259" y="163" text-anchor="middle" font-size="10.2" font-weight="800" fill="#b91c1c">(d) WIENIEC GLG</text>
            <rect x="204" y="176" width="110" height="16" fill="#ffe39a" stroke="#141413" stroke-width="1.5"/>
            <rect x="210" y="192" width="12" height="10" fill="#b91c1c"/>
            <rect x="296" y="192" width="12" height="10" fill="#b91c1c"/>
            <text x="259" y="222" text-anchor="middle" font-size="8.2" font-weight="800" fill="#b91c1c">Połówki przykręć POD GLG</text>
            <text x="259" y="236" text-anchor="middle" font-size="8.2" fill="#141413">PRZED włożeniem na górę!</text>
            '''
        )
    if step_idx == 6:
        return lupka_wrap(
            'KROK 07: TULEJA Ø125 (GLB1) + SIMET PD60 (LB2)',
            '''
            <rect x="14" y="14" width="332" height="122" rx="6" fill="#fffdf7" stroke="#141413" stroke-width="1.5"/>
            <text x="180" y="30" text-anchor="middle" font-size="10" font-weight="800" fill="#141413">WENTYLACJA W GLB1 (PRZEWÓD DOCIĘTY NA 573 MM)</text>
            <text x="64" y="47" text-anchor="middle" font-size="8.4" font-weight="800" fill="#141413">PION (573)</text>
            <text x="138" y="47" text-anchor="middle" font-size="8.4" font-weight="800" fill="#141413">GLB1</text>
            <rect x="28" y="52" width="76" height="58" fill="#e5e2dc" stroke="#141413" stroke-width="1.4"/>
            <rect x="126" y="52" width="24" height="58" fill="#ebe6dd" stroke="#141413" stroke-width="1.5"/>
            <rect x="78" y="66" width="76" height="30" fill="#cbd5e1" stroke="#141413" stroke-width="1.6"/>
            <rect x="150" y="56" width="12" height="50" fill="#ffe39a" stroke="#141413" stroke-width="1.5"/>
            <text x="108" y="126" text-anchor="middle" font-size="8.4" font-weight="800" fill="#1f2937">TULEJA Ø125 (60–80 MM) + KRATKA</text>
            <text x="256" y="68" text-anchor="middle" font-size="8.8" font-weight="700">Odcinek ze spiro 4.5</text>
            <text x="256" y="84" text-anchor="middle" font-size="8.8" fill="#166534" font-weight="700">Uszczelnienie: FIXO 4.8</text>
            <text x="256" y="100" text-anchor="middle" font-size="8.6" fill="#141413">+ kratka prostokątna</text>

            <rect x="14" y="146" width="332" height="120" rx="6" fill="#fef2f2" stroke="#b91c1c" stroke-width="1.6"/>
            <text x="180" y="164" text-anchor="middle" font-size="10.2" font-weight="800" fill="#b91c1c">GNIAZDO W LB2: SIMET PD60 + SIMET W40 (NIE M3!)</text>
            <rect x="30" y="178" width="54" height="68" fill="#e5e2dc" stroke="#141413" stroke-width="1.4"/>
            <rect x="52" y="194" width="32" height="36" fill="#fff" stroke="#141413" stroke-width="1.4"/>
            <rect x="94" y="178" width="24" height="68" fill="#ebe6dd" stroke="#141413" stroke-width="1.5"/>
            <rect x="84" y="192" width="36" height="40" fill="#ffe39a" stroke="#b91c1c" stroke-width="1.6"/>
            <line x1="60" y1="200" x2="132" y2="200" stroke="#166534" stroke-width="2.4"/>
            <line x1="60" y1="224" x2="132" y2="224" stroke="#166534" stroke-width="2.4"/>
            <text x="236" y="192" text-anchor="middle" font-size="9.2" font-weight="800" fill="#141413">Simet PD60 docięty na ~21 mm</text>
            <text x="236" y="209" text-anchor="middle" font-size="9.2" font-weight="800" fill="#166534">Wkręty Simet W40 (Ø3,2×40)</text>
            <text x="236" y="226" text-anchor="middle" font-size="9" font-weight="800" fill="#b91c1c">NIE śruby M3 (brak gwintu w puszce!)</text>
            <text x="236" y="244" text-anchor="middle" font-size="8.6" fill="#141413">Mostek do LB2 | Podłącza elektryk</text>
            '''
        )
    if step_idx == 7:
        return lupka_wrap(
            'KROK 08: ZDEJMOWANE OSŁONY NO-1 i NO-2 (SERWIS WODY)',
            '''
            <rect x="14" y="14" width="332" height="250" rx="6" fill="#fffdf7" stroke="#141413" stroke-width="1.5"/>
            <text x="180" y="34" text-anchor="middle" font-size="10.8" font-weight="800" fill="#141413">PRZEKRÓJ ZDEJMOWANEJ OSŁONY PRZEWODÓW R1/R2</text>
            <rect x="34" y="54" width="22" height="186" fill="#e5e2dc" stroke="#141413" stroke-width="1.4"/>
            <text x="45" y="150" text-anchor="middle" font-size="9" font-weight="700" transform="rotate(-90 45 150)">ŚCIANA TYLNA</text>
            <rect x="64" y="140" width="22" height="100" rx="4" fill="#60a5fa" stroke="#1d4ed8" stroke-width="1.5"/>
            <text x="75" y="195" text-anchor="middle" font-size="8.5" font-weight="800" fill="#ffffff" transform="rotate(-90 75 195)">R1/R2</text>
            <rect x="56" y="54" width="196" height="18" fill="#ebe6dd" stroke="#141413" stroke-width="1.6"/>
            <text x="154" y="67" text-anchor="middle" font-size="9.5" font-weight="800">PÓŁKA NS-1 / NS-4 (Y=335)</text>
            <rect x="116" y="72" width="18" height="168" fill="#ffe39a" stroke="#141413" stroke-width="1.8"/>
            <text x="125" y="160" text-anchor="middle" font-size="9.5" font-weight="800" transform="rotate(-90 125 160)">NO-1 / NO-2 (Z=55..73)</text>
            <path d="M134 72 H158 V94 H146 V84 H134 Z" fill="#6b7280" stroke="#141413" stroke-width="1.3"/>
            <text x="242" y="88" text-anchor="middle" font-size="9.5" font-weight="800" fill="#141413">U GÓRY: 2× 20×20 (5.13c)</text>
            <text x="242" y="102" text-anchor="middle" font-size="8.8" fill="#4b5563">od strony pokoju (Ø3,5×15)</text>
            <rect x="96" y="198" width="16" height="28" fill="#bbf7d0" stroke="#166534" stroke-width="1.6"/>
            <rect x="112" y="200" width="4" height="24" fill="#141413"/>
            <text x="242" y="204" text-anchor="middle" font-size="9.5" font-weight="800" fill="#166534">NA DOLE: 2× MAGNES (1D.13)</text>
            <text x="242" y="218" text-anchor="middle" font-size="8.8" fill="#141413">na bokach NB-1/NP/NB-2</text>
            <text x="242" y="232" text-anchor="middle" font-size="8.8" fill="#141413">+ blaszka na tylnym licu NO</text>
            '''
        )
    if step_idx == 8:
        return lupka_wrap(
            'KROK 09: MOVENTO 38,5 × 58,5 MM + 5.6b/5.12 + KOLIZJA SZ1/SZ2',
            '''
            <rect x="14" y="14" width="160" height="126" rx="6" fill="#ecfdf3" stroke="#166534" stroke-width="1.6"/>
            <text x="94" y="29" text-anchor="middle" font-size="9.4" font-weight="800" fill="#166534">SZABLON 38,5 × 58,5</text>
            <rect x="26" y="54" width="22" height="48" fill="#d8efe9" stroke="#141413" stroke-width="1.5"/>
            <text x="37" y="114" text-anchor="middle" font-size="8.4" font-weight="700">F3/F4</text>
            <rect x="58" y="66" width="102" height="20" fill="#cbd5e1" stroke="#141413" stroke-width="1.5"/>
            <circle cx="88" cy="76" r="3.5" fill="#b91c1c"/>
            <line x1="26" y1="47" x2="88" y2="47" stroke="#b91c1c" stroke-width="2"/>
            <text x="64" y="43" text-anchor="middle" font-size="8.4" font-weight="800" fill="#b91c1c">58,5 MM</text>
            <text x="108" y="102" text-anchor="middle" font-size="8.1" font-weight="700">4. otwór (2.: 40,5)</text>
            <text x="94" y="131" text-anchor="middle" font-size="8.4" font-weight="800" fill="#b91c1c">BEZ ZDERZAKA 298.7600!</text>

            <rect x="186" y="14" width="160" height="126" rx="6" fill="#fef2f2" stroke="#b91c1c" stroke-width="1.6"/>
            <text x="266" y="29" text-anchor="middle" font-size="9.8" font-weight="800" fill="#b91c1c">FRONT F3 / F4</text>
            <rect x="204" y="48" width="22" height="46" fill="#d8efe9" stroke="#141413" stroke-width="1.5"/>
            <rect x="226" y="48" width="20" height="46" fill="#ffffff" stroke="#141413" stroke-width="1.5"/>
            <line x1="208" y1="71" x2="260" y2="71" stroke="#166534" stroke-width="3.2"/>
            <rect x="246" y="59" width="5" height="24" fill="#166534"/>
            <text x="302" y="66" text-anchor="middle" font-size="8.6" font-weight="800" fill="#166534">5.6b PODKŁ.</text>
            <text x="302" y="80" text-anchor="middle" font-size="8.6" font-weight="800" fill="#166534">+ 5.12 M4</text>
            <text x="266" y="114" text-anchor="middle" font-size="8.6" font-weight="800" fill="#b91c1c">NIE STOŻKOWE 5.6a!</text>
            <text x="266" y="129" text-anchor="middle" font-size="8.2" fill="#141413">Otwór reg. Ø6–8 w 16 mm</text>

            <rect x="14" y="150" width="332" height="114" rx="6" fill="#fffbeb" stroke="#d97706" stroke-width="1.6"/>
            <text x="180" y="170" text-anchor="middle" font-size="10.2" font-weight="800" fill="#b91c1c">UWAGA: NIE OTWIERAĆ SZ1 i SZ2 JEDNOCZEŚNIE!</text>
            <rect x="128" y="182" width="102" height="38" fill="#ffe39a" stroke="#141413" stroke-width="1.5"/>
            <text x="179" y="205" text-anchor="middle" font-size="9" font-weight="800">SZ1 (WYSUW +Z)</text>
            <rect x="34" y="208" width="106" height="44" fill="#fecaca" fill-opacity="0.88" stroke="#b91c1c" stroke-width="1.6" stroke-dasharray="4,2"/>
            <text x="87" y="234" text-anchor="middle" font-size="8.8" font-weight="800" fill="#b91c1c">SZ2 (+X) KOLIZJA!</text>
            <text x="288" y="206" text-anchor="middle" font-size="8.8" font-weight="700" fill="#141413">Otwierane osobno:</text>
            <text x="288" y="222" text-anchor="middle" font-size="9" font-weight="800" fill="#166534">0 kolizji ✓</text>
            '''
        )
    if step_idx == 9:
        return lupka_wrap(
            'KROK 10: DRĄŻKI Ø25 MM (OŚ Y=2037) + ROZETY 5.5a',
            '''
            <rect x="14" y="14" width="332" height="250" rx="6" fill="#fffdf7" stroke="#141413" stroke-width="1.5"/>
            <text x="180" y="34" text-anchor="middle" font-size="10.2" font-weight="800" fill="#141413">CIĘCIE 2× 1500 MM (1F.3a) + MONTAŻ ROZET SHOP LINE</text>
            <rect x="28" y="54" width="98" height="22" rx="4" fill="#ffe39a" stroke="#141413" stroke-width="1.5"/>
            <text x="77" y="69" text-anchor="middle" font-size="9.2" font-weight="800">N LEWA: 534</text>
            <rect x="132" y="54" width="98" height="22" rx="4" fill="#ffe39a" stroke="#141413" stroke-width="1.5"/>
            <text x="181" y="69" text-anchor="middle" font-size="9.2" font-weight="800">N PRAWA: 534</text>
            <rect x="236" y="54" width="94" height="22" rx="4" fill="#e5e2dc" stroke="#9ca3af" stroke-dasharray="3,2"/>
            <text x="283" y="69" text-anchor="middle" font-size="8.4" fill="#4b5563">odpad / PP</text>

            <rect x="28" y="86" width="166" height="22" rx="4" fill="#ffe39a" stroke="#141413" stroke-width="1.5"/>
            <text x="111" y="101" text-anchor="middle" font-size="9.2" font-weight="800">SZAFKA L: 876 MM</text>
            <rect x="200" y="86" width="130" height="22" rx="4" fill="#e5e2dc" stroke="#9ca3af" stroke-dasharray="3,2"/>
            <text x="265" y="101" text-anchor="middle" font-size="8.4" fill="#4b5563">odcinek PP (524 mm)</text>

            <rect x="34" y="132" width="292" height="18" fill="#ebe6dd" stroke="#141413" stroke-width="1.5"/>
            <text x="180" y="145" text-anchor="middle" font-size="9.2" font-weight="800">SPÓD WIEŃCA NW / LW (Y=2102)</text>
            <line x1="88" y1="150" x2="88" y2="196" stroke="#b91c1c" stroke-width="2"/>
            <text x="128" y="177" font-size="9.8" font-weight="800" fill="#b91c1c">65 MM → OŚ Y=2037</text>
            <circle cx="88" cy="196" r="16" fill="#cbd5e1" stroke="#141413" stroke-width="1.8"/>
            <text x="88" y="200" text-anchor="middle" font-size="9" font-weight="800">Ø25</text>

            <rect x="26" y="224" width="308" height="30" rx="5" fill="#ecfdf3" stroke="#166534" stroke-width="1.5"/>
            <text x="180" y="243" text-anchor="middle" font-size="8.9" font-weight="800" fill="#166534">6 ROZET PRZYKRĘCAĆ Ø3,5×16 (5.5a) — NIE Z WORECZKA!</text>
            '''
        )
    return lupka_wrap(
        'KROK 11: 173H7100 + 4× 86° + ROZSUNIĘTE TIP-ON W GNP',
        '''
        <rect x="14" y="14" width="160" height="128" rx="6" fill="#ecfdf3" stroke="#166534" stroke-width="1.7"/>
        <text x="94" y="32" text-anchor="middle" font-size="10" font-weight="800" fill="#166534">GNB-1 / GNB-2</text>
        <text x="94" y="54" text-anchor="middle" font-size="9.2" font-weight="800" fill="#166534">TAK ✓: 173H7100 (1B.5)</text>
        <text x="94" y="70" text-anchor="middle" font-size="8.8" fill="#141413">wkręty Ø4,0×16 (5.4)</text>
        <text x="94" y="84" text-anchor="middle" font-size="8.4" fill="#4b5563">linia 57 mm (piloty Ø3×12)</text>
        <text x="94" y="106" text-anchor="middle" font-size="9.2" font-weight="800" fill="#b91c1c">NIE ✗: 173L6100 (1C.1)</text>
        <text x="94" y="128" text-anchor="middle" font-size="8.8" font-weight="800" fill="#166534">+ 4× OGRANICZNIK 86° (1B.2)</text>

        <rect x="186" y="14" width="160" height="128" rx="6" fill="#fef2f2" stroke="#b91c1c" stroke-width="1.7"/>
        <text x="266" y="32" text-anchor="middle" font-size="10" font-weight="800" fill="#b91c1c">PRZEGRODA GNP (18 MM)</text>
        <rect x="256" y="46" width="20" height="78" fill="#ebe6dd" stroke="#141413" stroke-width="1.6"/>
        <rect x="218" y="54" width="38" height="16" rx="3" fill="#ffe39a" stroke="#141413" stroke-width="1.4"/>
        <line x1="256" y1="62" x2="270" y2="62" stroke="#166534" stroke-width="2.6"/>
        <rect x="276" y="94" width="38" height="16" rx="3" fill="#ffe39a" stroke="#141413" stroke-width="1.4"/>
        <line x1="276" y1="102" x2="262" y2="102" stroke="#166534" stroke-width="2.6"/>
        <text x="222" y="91" text-anchor="middle" font-size="8.4" font-weight="800" fill="#b91c1c">ΔY ≥ 30 MM!</text>
        <text x="266" y="136" text-anchor="middle" font-size="8.2" font-weight="700">Cofnięte 40 mm od przodu GNP</text>

        <rect x="14" y="152" width="332" height="112" rx="6" fill="#fffbeb" stroke="#d97706" stroke-width="1.5"/>
        <text x="180" y="172" text-anchor="middle" font-size="10.2" font-weight="800" fill="#141413">REGULACJA F1/F2 + AKRYL 5.14 (PO MONTAŻU)</text>
        <text x="180" y="193" text-anchor="middle" font-size="8.9" fill="#141413">Zawiasy 70T3790.TL (1B.1): po 2× 70T3553 (86°) na F1 i F2!</text>
        <text x="180" y="211" text-anchor="middle" font-size="8.9" fill="#141413">Długie TIP-ON 956A1004 + 956A1201 (1E.1) | Szczelina: 2,0 mm</text>
        <text x="180" y="232" text-anchor="middle" font-size="8.8" font-weight="800" fill="#b91c1c">AKRYL 5.14: NIE Soudal Beżowy 137684 (wysycha na różowo!)</text>
        <text x="180" y="249" text-anchor="middle" font-size="8.6" fill="#141413">Dobrać na żywo do ścinka U702 po zakończeniu montażu.</text>
        '''
    )


STEPS = [
    dict(
        num='01',
        title='Przygotowanie formatek, wycięć i otworów',
        subtitle='Segregacja 18 mm U702 vs 16 mm W960 + LB1/LB2 + GLB1 Ø127 (SDS+ BEZ UDARU!)',
        parts=['36× 18 mm U702', '10× 16 mm W960', 'LB1', 'LB2', 'GLB1'],
        hardware=['6.5a Maro 7×50', '6.5b fazownik 10,4', 'S.3 otwornica BiM Ø127'],
        tools=['wkretarka', 'sds_bez_udaru', 'wyrzynarka', 'miarka'],
        bullets=[
            '<strong>Segregacja wspólnej dostawy <code>21850722</code>:</strong> w paczce kaszmirowych płyt <code>18 mm U702 ST9</code> przyszło łącznie <code>92 szt.</code> — oddziel <strong><code>56 szt.</code> pralni (<code>PR-</code></strong>, w tym <code>2</code> zapasowe fronty <code>PR-F8</code> i <code>PR-F10</code> bez otworów na zawiasy — odłożyć!) od <strong><code>36 szt.</code> garderoby (<code>GD-</code></strong>: korpusy <code>N, GN, L, GL</code> + <code>4</code> fronty <code>GD-F1..GD-F4</code>) oraz oddziel <strong><code>10 szt.</code> białych płyt <code>16 mm W960 SM</code> bez okleiny</strong> (= <strong>WYŁĄCZNIE wewnętrzne skrzynki szuflad <code>GD-SZ1</code> i <code>GD-SZ2</code></strong>).',
            '<strong>Poszerzanie otworów pod konfirmaty (111 otworów w 10 formatkach):</strong> przelotowe <code>Ø5 → Ø7</code> poszerz wiertłem <code>Maro 7 × 50</code> (<code>6.5a</code>) i pogłęb fazownikiem <code>10,4 mm</code> (<code>6.5b</code>) <strong>wyłącznie w korpusach <code>N</code> (<code>79×</code> — w <code>NP</code> tylko <code>12×</code> od prawego lica <code>+X</code>, a <code>6×</code> od lewego lica <code>-X</code> pominąć!) i <code>GN</code> (<code>32×</code>)</strong>. <strong>NIE poszerzaj <code>34× Ø5</code> w białych skrzynkach <code>16 mm W960</code></strong> (tam tylko stożkowo sfazować łeb pod <code>5 × 40</code>!). Dokładne mapy stron i lic znajdziesz poniżej: <a href="#otwory-powiekszenie"><strong>01B Mapa otworów Ø5 → Ø7</strong></a>.',
            '<strong>Wycięcia narożników wokół gzymsu/rury:</strong> wyrzynarką z brzeszczotem Bosch wytnij dolne narożniki przy ścianie lewej w <code>LB1</code> (<code>184 × 335 mm</code>) oraz w <code>LB2</code> (<code>129 × 335 mm</code>).',
            '<strong>Otwór <code>Ø127 mm</code> w <code>GLB1</code> (wentylacja):</strong> wytnij otwornicą <code>BiM Ø127 mm</code> (<code>S.3</code>) w nawiercie środka CNC <code>Ø5 × 5</code> (płyta podparta, z obu stron). <strong>UWAGA NA TRZPIEŃ:</strong> futerko wkrętarki to <code>10 mm</code> — dla trzpienia <code>HEX 11 mm</code> użyj uchwytu <code>SDS+ 13 mm</code> w młotowiertarce <strong>OBOWIĄZKOWO BEZ UDARU</strong>!',
            '<strong>Przygotowanie pomieszczenia:</strong> dotnij przewód wentylacyjny na <strong><code>573 mm</code> od ściany tylnej</strong> (<code>3 mm</code> przed <code>GLB1</code>); zdejmij lub osłoń oczko w suficie (<code>L1 = 1131, L2 = 1000</code>). Otwór <code>Ø66–68</code> w <code>LB2</code> pod gniazdko wytrasuj dopiero w Kroku 05 po przymiarce <code>LB2</code> na sucho!',
        ],
        tak_nie=(
            'Poszerzać <code>Ø5 → Ø7</code> tylko w <code>N</code> i <code>GN</code> (<code>18 mm</code>); w białych skrzynkach <code>16 mm</code> tylko stożkowe pogłębienie pod <code>5 × 40</code>; <code>Ø127 mm</code> wiercić młotowiertarką <strong>BEZ UDARU</strong>.',
            'NIE poszerzać otworów <code>Ø5</code> w białych płytach <code>16 mm W960</code> (konfirmat <code>5 × 40</code> wpadnie luźno!); NIE włączać udaru przy otwornicy <code>Ø127</code>; NIE wycinać <code>Ø66–68</code> w <code>LB2</code> przed przymiarką nad puszką!'
        ),
        extra_html=None,
    ),
    dict(
        num='02',
        title='Skrzynki szuflad GD-SZ1 i GD-SZ2 (10 białych płyt 16 mm)',
        subtitle='Składane poza garderobą na rozgrzewkę: konfirmaty 5×40 + sprzęgła T51.7601 (Ø3,5×15)',
        parts=['S1B-1/2', 'S1D', 'S1C-1/2', 'S2B-1/2', 'S2D', 'S2C-1/2'],
        hardware=['34× konfirmat 5×40 (5.15)', '2× T51.7601L (1B.6)', '2× T51.7601R (1B.7)', 'Ø3,5×15 (5.5b)', 'wałek T60.1125W (1B.3)'],
        tools=['wkretarka', 'hex', 'sciski', 'druk3d', 'pila'],
        bullets=[
            '<strong>Zalecane oklejenie przed złożeniem (opcjonalnie):</strong> białe płyty <code>16 mm W960</code> przyszły bez okleiny — przed skręceniem możesz okleić białym obrzeżem z klejem pod żelazko (<code>Biały W960 / mat</code>, <code>19–22 mm</code>) <strong>WYŁĄCZNIE górne krawędzie (<code>+Y</code>)</strong> ścianek widocznych po wysunięciu: <code>2× S1B (490) + 2× S1C (492) + 2× S2B (590) + 2× S2C (834) = 4,81 mb</code>. <strong>ZAKAZ oklejania dolnych krawędzi boków <code>S1B</code>/<code>S2B</code></strong> (prowadnice <code>MOVENTO</code> wymagają dokładnie <code>13 mm</code> podcięcia dna!).',
            'Skręć poza garderobą obie białe skrzynki <code>16 mm</code> (<code>GD-SZ1</code>: <code>16 szt.</code>, <code>GD-SZ2</code>: <code>18 szt.</code>) używając <strong>WYŁĄCZNIE konfirmatów <code>5 × 40 mm</code> (<code>5.15</code>)</strong>. Wszystkie łby pod dnami <code>S1D</code>/<code>S2D</code> i na zewnątrz boków muszą być zlicowane na równo (prześwit <code>MOVENTO</code>!).',
            '<strong>Wariant Blum bez podcięć tyłu:</strong> w tylnej krawędzi dna <code>S1D</code> i <code>S2D</code> wywierć po <code>2× Ø6 × 10 mm</code> pod haki prowadnic — dokładnie <code>7 mm</code> nad spodem dna (<code>20 mm</code> nad dołem boków) i <code>11 mm</code> od wewnętrznego lica boków (użyj wzornika 3D <code>garderoba/druk3d/wzornik_szuflady_movento.stl</code> — schodek <code>30 mm</code> pod ogranicznik <code>Ø6</code> i półka <code>10 mm</code> pod <code>Ø2,5</code>).',
            'Oprzyj sprzęgła <code>MOVENTO</code> lewe i prawe (<code>T51.7601L</code> <code>1B.6</code> + <code>T51.7601R</code> <code>1B.7</code>) w przednich narożnikach pod dnem <code>16 mm</code> (wariant 4-ścienny <code>D1–D4</code>: dosuń do boku <code>S1B/S2B</code> i przedniej krawędzi dna, bez wiercenia <code>75°</code>) i przykręć pionowo <code>90°</code> <strong>WYŁĄCZNIE krótkimi wkrętami <code>Ø3,5 × 15 mm</code> (<code>5.5b</code>)</strong>.',
            'Dotnij piłą do metalu jeden wałek synchronizacji <strong><code>Blum T60.1125W</code> (<code>1B.3</code>)</strong> na dwa odcinki: <strong><code>267 mm</code></strong> (<code>SZ1</code>) oraz <strong><code>609 mm</code></strong> (<code>SZ2</code>) — razem <code>876 mm ≤ 1125 mm</code>.',
        ],
        tak_nie=(
            'Do skrzynek <code>16 mm</code> używać WYŁĄCZNIE konfirmatów <strong><code>5 × 40 mm</code> (<code>5.15</code>)</strong> z licowaniem łbów oraz wkrętów <strong><code>Ø3,5 × 15 mm</code> (<code>5.5b</code>)</strong> pod sprzęgła <code>T51.7601L/R</code>; ewentualną białą okleinę kleić tylko na <strong>górnych krawędziach (<code>+Y</code>)</strong>.',
            'NIE oklejać dolnych krawędzi boków <code>S1B</code>/<code>S2B</code> (kolizja z <code>MOVENTO</code>!); NIE wkręcać konfirmatów <strong><code>7 × 50</code> (<code>1D.4</code>)</strong> w płytę <code>16 mm</code> (rozsadzą krawędź!); NIE używać <code>3,5 × 16</code> ani <code>4,0 × 16</code> pod sprzęgła (przebiją dno <code>16 mm</code>!).'
        ),
    ),
    dict(
        num='03',
        title='Korpus dolny N (na wprost, 0–2120)',
        subtitle='79× konfirmat 7×50 + 4–6× komandorek U702 pod NS-4/5 przy NP + kotwienie NT',
        parts=['NB-1', 'NB-2', 'NP', 'NT', 'NW', 'NS-1..5', 'NK'],
        hardware=['79× konfirmat 7×50 (1D.4)', '4–6× komandorek Kaszmir U702 (1D.9) + Ø3,5×15 (5.5b)', '6× zaślepka U702 (1D.6)', '4× DuoPower 8×65 (5.1)', '4× Domax CPW 6,0×100 (5.2a)', '4× M6 DIN 9021 (5.2b)', 'podkładki 5 mm PET-G'],
        tools=['wkretarka', 'hex', 'sciski', 'mlotek', 'poziomica', 'katowa', 'druk3d'],
        bullets=[
            '<strong>(1) Najpierw lewa połowa do przegrody <code>NP</code> (na środku pokoju):</strong> skręć <code>NB-1</code>, <code>NP</code> i lewe półki (<code>NS-1</code>, <code>NS-2</code>, <code>NS-3</code>, <code>NK</code>) na konfirmatach <code>7 × 50 mm</code> (<code>1D.4</code>) — wszystkie <strong><code>12×</code> konfirmatów w <code>NP</code> wkręcaj od prawego lica <code>+X</code></strong> przed dołożeniem <code>NS-4</code> i <code>NS-5</code>! <strong>WAŻNE:</strong> <code>6</code> łbów dla <code>NS-1</code> (<code>Y = 344</code>) i <code>NS-2</code> (<code>Y = 605</code>) dobrze sfazuj pogłębiaczem <code>10,4 mm</code> (<code>6.5b</code>) i <strong>zlicuj na płasko / <code>-0,5 mm</code> poniżej lica <code>NP</code></strong>, bo oprą się na nich krawędzie <code>NS-4</code> i <code>NS-5</code>.',
            '<strong>(2) Półki prawej połowy <code>NS-4</code> i <code>NS-5</code> (obejście kolizji na <code>NP</code>):</strong> rozpoznaj <code>2</code> sztuki <code>NS-4</code>/<code>NS-5</code> spośród <code>5</code> półek <code>NS</code> (<code>553 × 534 mm</code>) po jednej bocznej krawędzi z otworami <code>Ø4 × 35</code> przesuniętymi na <strong><code>25 mm</code> od okleiny ABS z przodu</strong> (<code>75 / 302 / 528 mm</code> od tyłu) → skieruj ją <strong>w lewo do <code>NP</code></strong>, a bok symetryczny (<strong><code>50 mm</code> od okleiny</strong>) skieruj <strong>w prawo do <code>NB-2</code></strong>. Przykręć konfirmatami do <code>NB-2</code> (<code>3+3</code>) i <code>NT</code> (<code>3+3</code>). <strong><code>6</code> zablokowanych konfirmatów <code>NP → NS-4/NS-5</code> pomiń</strong> (łącznie w <code>N</code> idzie <strong><code>79×</code></strong> zamiast <code>85×</code> konfirmatów <code>7 × 50</code>; wszystkie puste otwory w <code>NP</code> po obu stronach w 100% zakryją krawędzie półek).',
            '<strong>(3) Podparcie <code>NS-4</code> i <code>NS-5</code> przy <code>NP</code> od spodu:</strong> przykręć po <strong><code>2–3×</code> kątowniki „komandorki” <code>Kaszmir U702</code> (<code>1D.9</code>)</strong> na wkręty <strong><code>Ø3,5 × 15 mm</code> (<code>5.5b</code>)</strong> (najwygodniej przykręcić połówkę do spodu półki przed włożeniem!) w odległości <strong><code>~160 mm</code> i <code>~430 mm</code> od tyłu</strong> (lub <code>3 szt.</code>: <code>~140, ~240, ~430 mm</code>). Omijają one osłonę rur <code>NO-2</code> i jej kątownik (<code>32..70 mm</code> od tyłu <code>NS-4</code>), otwory czołowe <code>Ø4 × 35</code> (<code>75, 302, 528 mm</code>) oraz konfirmaty <code>NS-1/NS-2</code> (<code>~22 mm</code> wyżej). Osłony <code>NO-1</code> i <code>NO-2</code> odłóż na Krok 08.',
            'Postaw złożony korpus <code>N</code> (przekątna boku <code>2197 mm &lt; sufit 2586 mm</code> — mieści się bezpiecznie), przesuń w prawo i dosuń do ściany tylnej na twardych <strong>podkładkach dystansowych <code>5 mm PET-G</code> (<code>ODS = 5 mm</code>)</strong>, zachowując <code>3 mm</code> luzu od pionu i <code>4 mm</code> od prawej ściany.',
            'Sprawdź pion i poziom (w razie potrzeby użyj podkładek poziomujących <code>1–3 mm PET-G</code>) i zakotwij przez plecy <code>NT</code> przez podkładki <code>5 mm</code>: <code>Fischer DuoPower 8 × 65</code> (<code>5.1</code>) + wkręty z pełnym gwintem <code>Domax CPW 6,0 × 100 TX30</code> (<code>5.2a</code>) + podkładki <code>M6 DIN 9021</code> (<code>5.2b</code>).',
            'Naklej <code>6×</code> zaślepki <code>ABS 14 mm Kaszmir 5981 BS</code> (<code>1D.6</code>) na jedyne <code>6</code> widocznych łbów konfirmatów w przegrodzie <code>NP</code> (połączenia <code>NP → NK</code> i <code>NP → NS-3</code>).',
        ],
        tak_nie=(
            'Przykręcić <strong>najpierw <code>NS-1/2/3 + NK</code></strong> do <code>NP</code> z prawego lica <code>+X</code> (zlicować <code>6</code> łbów <code>NS-1/2</code> na <code>-0,5 mm</code>!), potem <code>NS-4/5</code> na konfirmatach w <code>NB-2</code>/<code>NT</code> oraz po <strong><code>2–3×</code> komandorki <code>1D.9</code> od spodu przy <code>NP</code></strong> (<code>~160</code> i <code>~430 mm</code> od tyłu).',
            'NIE wkręcać <code>NS-4/5</code> przed <code>NS-1/2</code> (zablokujesz dostęp do <code>NP</code>!) i NIE zostawiać wystających łbów na <code>+X</code> <code>NP</code> (odepchną krawędź <code>NS-4/5</code>). Puste otwory w <code>NP</code> po obu stronach (nawet jeśli już rozwiercone do <code>Ø7</code>) zostaną w całości zakryte przez krawędzie półek.'
        ),
    ),
    dict(
        num='04',
        title='Korpus górny GN (2120–2582, PRZED korpusem L!)',
        subtitle='Złożyć poza garderobą, wnieść przez drzwi 694 mm, podnieść na N i skręcić z NW',
        parts=['GNB-1', 'GNB-2', 'GND', 'GNG', 'GNP', 'GNT'],
        hardware=['32× konfirmat 7×50 (1D.4)', '6× Ø4,0×30 stożkowe (5.6a)', '2× DuoPower 8×65 (5.1)', '2× Domax CPW 6,0×100 (5.2a)', '2× M6 DIN 9021 (5.2b)', 'podkładki 5 mm PET-G'],
        tools=['wkretarka', 'hex', 'poziomica', 'druk3d'],
        bullets=[
            'Złóż korpus górny <code>GN</code> <strong>POZA garderobą</strong> na <code>32×</code> konfirmatach <code>7 × 50 mm</code> (<code>1D.4</code>) — bez frontów <code>F1</code>/<code>F2</code>.',
            'Wnieś <code>GN</code> przez drzwi (<code>694 mm &gt; 462 × 571 mm</code>) i podnieś na wieniec <code>NW</code> <strong>ZANIM powstanie korpus dolny <code>L</code></strong> (później zabraknie miejsca na manewr w pokoju!).',
            'Wyrównaj przednie krawędzie <code>GN</code> i <code>N</code>, skręć przez dno <code>GND</code> w wieniec <code>NW</code> <code>6×</code> wkrętem stożkowym <code>Ø4,0 × 30</code> (<code>5.6a</code>, z dala od konfirmatów!) i zakotwij plecy <code>GNT</code> do ściany tylnej przez podkładki <code>5 mm PET-G</code> (<code>5.1 + 5.2a + 5.2b</code>).',
        ],
        tak_nie=(
            'Podnieść i zamocować <code>GN</code> na <code>N</code> <strong>PRZED</strong> złożeniem korpusu <code>L</code>; wkręcać <code>6× Ø4,0 × 30</code> (<code>5.6a</code>) przez <code>GND</code> w <code>NW</code> omijając konfirmaty.',
            'NIE zaczynać montażu korpusu <code>L</code> dopóki <code>GN</code> nie stoi na <code>N</code> (nie da się wnieść i podnieść <code>GN</code> po zabudowaniu lewej strony!).'
        ),
    ),
    dict(
        num='05',
        title='Korpus dolny L (po lewej, BEZ KONFIRMATÓW — na miejscu!)',
        subtitle='~38 łączników narożnych Kaszmir U702 (1D.9) + trasowanie Ø66–68 w LB2 na sucho',
        parts=['LB1', 'LB2', 'LT', 'LW', 'LK', 'LS-1', 'LS-2', 'LS-3'],
        hardware=['~38× komandorek Kaszmir U702 (1D.9)', '~160× Ø3,5×15 (5.5b)', '2× DuoPower 8×65 (5.1)', '2× CPW 6×100 (5.2a)', '2× M6 DIN 9021 (5.2b)', 'podkładki 5 mm PET-G'],
        tools=['wkretarka', 'katowa', 'wyrzynarka', 'poziomica', 'miarka', 'druk3d'],
        bullets=[
            'Wstaw boki <code>LB1</code> (przy pionie, wycięcie <code>184 × 335</code>) i <code>LB2</code> (przy ścianie przedniej, wycięcie <code>129 × 335</code>) nad gzymsem. <strong>Po przymiarce <code>LB2</code> na sucho</strong> wytrasuj dokładnie nad puszką <code>Ø60</code> w ścianie i wytnij otwornicą <code>Ø68</code> otwór <strong><code>Ø66–68 mm</code></strong> na pierścień dystansowy <code>Simet PD60</code>!',
            'Wsuń od strony pokoju plecy <code>LT</code> (nad gzymsem, od <code>Y = 335</code>), półki <code>LS-1..LS-3</code>, płytę <code>LK</code> i wieniec <code>LW</code>. Połącz całość od środka <code>~38×</code> łącznikami narożnymi <code>Kaszmir U702</code> (<code>1D.9</code>) na wkręty <code>Ø3,5 × 15</code> (<code>5.5b</code>; w ciasnych przedziałach użyj adaptera kątowego <code>90°</code> <code>6.11a</code>).',
            '<strong>Kluczowe zasady montażu łączników <code>1D.9</code>:</strong> w niskich przedziałach na buty (<code>243–244 mm</code>) przykręć połówkę łącznika do półki <strong>PRZED wsunięciem</strong>; wszystkie <code>6</code> łączników przy <strong><code>LK</code> NA GÓRZE <code>LK</code></strong> (pod spodem pracuje <code>SZ2</code>/<code>F4</code>!); <code>2</code> łączniki <strong><code>LS-1 ↔ LT</code> NA GÓRZE <code>LS-1</code></strong> (pod <code>LS-1</code> nie ma <code>LT</code>!); pod <code>LS-1</code> przy bokach poza wycięciami (<code>X ≥ 189 mm</code>); pod <code>LW</code> z dala od rozet drążka (<code>X = 363 mm</code>).',
            'Zakotwij plecy <code>LT</code> do ściany lewej przez twarde podkładki <code>5 mm PET-G</code> (<code>5.1 + 5.2a + 5.2b</code>).',
        ],
        tak_nie=(
            'Wszystkie <code>6</code> łączników przy <strong><code>LK</code> NA GÓRZE <code>LK</code></strong>; <code>2</code> łączniki <strong><code>LS-1 ↔ LT</code> NA GÓRZE <code>LS-1</code></strong>; przykręcać połówki do półek <code>LS-2/LS-3</code> przed wsunięciem.',
            'NIE dawać łączników pod <code>LK</code> (zablokują szufladę <code>SZ2</code> i front <code>F4</code>!), pod <code>LS-1</code> przy <code>LT</code> (brak pleców poniżej <code>335 mm</code>!) ani na <code>X = 363 mm</code> pod <code>LW</code> (kolizja z drążkiem!).'
        ),
    ),
    dict(
        num='06',
        title='Korpus górny GL (2120–2582, BEZ KONFIRMATÓW — ścisła kolejność!)',
        subtitle='Składany z pojedynczych płyt na ~16 łącznikach 1D.9: (a) GLD → (b) GLB1/GLB2 → (c) GLT → (d) GLG',
        parts=['GLD', 'GLB1', 'GLB2', 'GLT', 'GLG'],
        hardware=['~16× komandorek Kaszmir U702 (1D.9)', '~64× Ø3,5×15 (5.5b)', '4× Ø4,0×30 (5.6a)', '2× DuoPower 8×65 + CPW 6×100 + M6', 'podkładki 5 mm PET-G'],
        tools=['wkretarka', 'katowa', 'poziomica', 'druk3d'],
        bullets=[
            '<strong>(a) Dno <code>GLD</code>:</strong> połóż <code>GLD</code> bezpośrednio na wieńcu <code>LW</code>, wyrównaj przód i przykręć <code>4×</code> wkrętem stożkowym <code>Ø4,0 × 30</code> (<code>5.6a</code>).',
            '<strong>(b) Boki <code>GLB1</code> i <code>GLB2</code>:</strong> ustaw <code>GLB1</code> (z gotowym otworem <code>Ø127</code>!) i <code>GLB2</code> na bokach <code>LB1</code>/<code>LB2</code> i połącz z dnem <code>GLD</code> łącznikami <code>1D.9</code> umieszczonymi <strong>NA GÓRZE <code>GLD</code></strong>.',
            '<strong>(c) Plecy <code>GLT</code>:</strong> wsuń <code>GLT</code> między boki, skręć łącznikami <code>1D.9</code> z <code>GLB1</code>, <code>GLB2</code> i <code>GLD</code>, po czym zakotwij do ściany lewej przez podkładki <code>5 mm PET-G</code> (<code>5.1 + 5.2a + 5.2b</code>).',
            '<strong>(d) Wieniec górny <code>GLG</code>:</strong> przykręć połówki łączników <code>1D.9</code> <strong>POD <code>GLG</code></strong> jeszcze na stole, wsuń <code>GLG</code> od góry/przodu (luz pod sufitem <code>4 mm</code>) i dokręć łączniki do boków oraz <code>GLT</code>.',
        ],
        tak_nie=(
            'Składać na miejscu ściśle w kolejności <strong><code>(a) GLD → (b) GLB1/GLB2 → (c) GLT + kotwy → (d) GLG</code></strong> z łącznikami na górze <code>GLD</code> i pod <code>GLG</code>.',
            'NIE składać <code>GL</code> na podłodze w całości (między frontem <code>N</code> a ścianą przednią jest tylko <code>2–6 mm</code> luzu — nie da się go podnieść!).'
        ),
    ),
    dict(
        num='07',
        title='Instalacje: wentylacja GLB1 + gniazdo wpuszczane LB2',
        subtitle='Tuleja spiro Ø125 (60–80 mm) przez GLB1 + pierścień Simet PD60 i wkręty Simet W40 w LB2',
        parts=['Tuleja spiro Ø125', 'Kratka prostokątna', 'Simet PD60 + gniazdo'],
        hardware=['spiro Ø125 (4.5, 60–80 mm)', 'taśma alu FIXO (4.8)', 'opaska 4.9 (opcj.)', 'pierścień Simet PD60', '2× Simet W40 (Ø3,2×40)'],
        tools=['pila', 'wkretarka', 'elektryk'],
        bullets=[
            '<strong>Wentylacja w <code>GLB1</code>:</strong> dotnij odcinek <code>60–80 mm</code> z rury <code>spiro Ø125</code> (<code>4.5</code>), wsuń go przez otwór <code>Ø127</code> w <code>GLB1</code> i przez szczelinę <code>3 mm</code> w docięty przewód wentylacyjny. Uszczelnij styk zbrojoną taśmą alu <code>FIXO</code> (<code>4.8</code>) i nasuń prostokątną kratkę wentylacyjną od strony otwartych półek.',
            '<strong>Gniazdo wpuszczane w <code>LB2</code>:</strong> dotnij segmentowy pierścień dystansowy z tworzywa samogasnącego <code>Simet PD60</code> do grubości <code>LB2 + szczelina ≈ 21 mm</code> i przykręć go do puszki <code>Ø60</code> w ścianie wkrętami osprzętowymi do tworzyw <strong><code>Simet W40</code> (<code>Ø3,2 × 40</code>)</strong>.',
            'Mostek mechanizmu gniazda przykręć dodatkowo w narożnikach krótkimi wkrętami do płyty <code>LB2</code>. <strong>Podłączenie przewodów elektrycznych wykonuje elektryk!</strong>',
        ],
        tak_nie=(
            'Użyć wkrętów do tworzyw <strong><code>Simet W40</code> (<code>Ø3,2 × 40</code>)</strong> do puszki <code>Ø60</code> przez pierścień <code>Simet PD60</code>; tuleję <code>Ø125</code> (<code>60–80 mm</code>) uszczelnić taśmą <code>FIXO</code> (<code>4.8</code>).',
            'NIE wkręcać śrub metrycznych <strong><code>M3</code></strong> w plastikową puszkę <code>Ø60</code> (nie mają gwintu i zerwą gniazda!); nie podłączać gniazda samodzielnie bez elektryka.'
        ),
    ),
    dict(
        num='08',
        title='Zdejmowane osłony przewodów wodnych NO-1, NO-2',
        subtitle='Dostęp serwisowy do R1/R2 bez konfirmatów: magnesy 1D.13 na dole, kątowniki 20×20 u góry',
        parts=['NO-1 (534 × 335)', 'NO-2 (534 × 335)'],
        hardware=['4× zatrzask magnetyczny biały (1D.13)', '4× kątownik 20×20 (5.13c)', 'wkręty Ø3,5×15 (5.5b)'],
        tools=['wkretarka', 'miarka'],
        bullets=[
            '<strong>Dół osłon (magnesy):</strong> przykręć po <code>2×</code> białe zatrzaski magnetyczne (<code>1D.13</code>) na bokach <code>NB-1</code>, <code>NP</code> i <code>NB-2</code> tuż za tylną płaszczyzną osłon (<code>Y ≈ 40 mm</code>, <code>Z = 41..55 mm</code>), a stalowe blaszki przykręć na tylnym licu <code>NO-1</code> i <code>NO-2</code>.',
            '<strong>Góra osłon (kątowniki):</strong> wstaw <code>NO-1</code> i <code>NO-2</code> na kafelki (dolna krawędź oklejona <code>ABS</code>!), dociśnij do magnesów i zablokuj u góry po <code>2×</code> kątownikami <code>20 × 20</code> (<code>5.13c</code>) przykręconymi pod półkami <code>NS-1</code> i <code>NS-4</code> wkrętami <code>Ø3,5 × 15</code> (<code>5.5b</code>).',
        ],
        tak_nie=None,
    ),
    dict(
        num='09',
        title='Prowadnice MOVENTO, szuflady SZ1/SZ2 i fronty F3/F4',
        subtitle='Oś 38,5 mm nad półką + 58,5 mm (4. otwór bloku, BEZ 298.7600!) + 5.6b + M4 DIN 9021',
        parts=['SZ1 (gotowa skrzynka)', 'SZ2 (gotowa skrzynka)', 'F3 (530 × 204)', 'F4 (872 × 204)'],
        hardware=['MOVENTO 760H5000S (1C.2)', 'MOVENTO 760H6000S (1D.1)', '2 kpl. T60L7340 L1 + T60.000D (1F.1)', 'wałki 267 + 609 mm', 'Ø4,0×30 podkładkowe (5.6b)', 'M4 DIN 9021 (5.12)', 'Ø3,5×16 (5.5a)'],
        tools=['wkretarka', 'miarka', 'druk3d'],
        bullets=[
            '<strong>Prowadnice <code>MOVENTO</code> (wg <code>TD-132/1</code>):</strong> zamontuj <code>760H5000S</code> (<code>1C.2</code>) w <code>N</code> oraz <code>760H6000S</code> (<code>1D.1</code>) w <code>L</code> (wkręty <code>Ø3,5 × 16</code> <code>5.5a</code>) używając symetrycznego szablonu <code>garderoba/druk3d/szablon_prowadnic_movento_korpus.stl</code> postawionego na półce <code>NS-3</code> / <code>LS-3</code>. Oś wkrętów leży <strong><code>38,5 mm</code> nad półką</strong> (<code>min. 38 mm</code>; wymiar <code>21 mm</code> jest poziomy!), a główna baza <code>37 mm</code> Blum (<strong><code>4.</code> otwór przedniego bloku szyny!</strong>) wypada na <strong><code>57,5–59,0 mm</code></strong> (w szablonie <strong><code>58,5 mm</code></strong> → <code>2.</code> otwór: <strong><code>40,5 mm</code></strong>, kolejny: <strong><code>90,5 mm</code></strong>) — <strong>BEZ zderzaka głębokości <code>298.7600</code>!</strong>',
            'Wepnij na prowadnice jednostki <code>TIP-ON BLUMOTION L1</code> (<code>T60L7340</code>, <code>1F.1</code>), załóż adaptery <code>T60.000D</code> oraz docięte w Kroku 02 wałki synchronizacji (<code>267 mm</code> w <code>SZ1</code>, <code>609 mm</code> w <code>SZ2</code>). Wsuń skrzynki <code>SZ1</code> i <code>SZ2</code> aż do kliknięcia sprzęgieł.',
            '<strong>Fronty chowane <code>GD-F3</code> i <code>GD-F4</code>:</strong> wywierć w czołach skrzynek otwory regulacyjne <code>Ø6–8 mm</code>, ustaw fronty na szczelinomierzach 3D (<code>garderoba/druk3d/szczelinomierze_2_0_i_2_5mm.stl</code>) i przykręć od środka skrzynki <strong>wkrętami podkładkowymi <code>Ø4,0 × 30</code> (<code>5.6b</code>) + podkładkami poszerzanymi <code>M4 DIN 9021</code> (<code>5.12</code>)</strong>.',
            '<strong>Zasada użytkowa (narożnik):</strong> każda szuflada otwiera się swobodnie przy zamkniętej drugiej, ale <strong>nie wolno otwierać <code>SZ1</code> i <code>SZ2</code> jednocześnie</strong> (zderzają się w narożniku już przy <code>25 mm</code> wysuwu drugiej!).',
        ],
        tak_nie=(
            'Ustawić oś szyn <strong><code>38,5 mm</code> nad półką</strong>, a <strong><code>4.</code> otwór bloku na <code>58,5 mm</code></strong> (<code>2.</code> otwór: <code>40,5 mm</code>; BEZ <code>298.7600</code>); fronty <code>F3</code>/<code>F4</code> przykręcać <strong>podkładkowymi <code>Ø4,0 × 30</code> (<code>5.6b</code>) + <code>M4 DIN 9021</code> (<code>5.12</code>)</strong>.',
            'NIE mylić <code>1.</code> otworu z <code>4.</code> otworem bazowym ani nie montować na <code>37 mm</code> (fronty będą wystawać!); NIE używać stożkowych <code>4 × 30</code> (<code>5.6a</code>) w otworach <code>Ø6–8</code>; NIE otwierać <code>SZ1</code> i <code>SZ2</code> naraz!'
        ),
    ),
    dict(
        num='10',
        title='Drążki na kurtki Ø25 mm (3 szt., oś Y = 2037 mm)',
        subtitle='Docięcie 534 + 534 + 876 mm z rur 2×1,5 m + montaż 6 rozet wkrętami Ø3,5×16 (5.5a)',
        parts=['Drążek N lewa (534 mm)', 'Drążek N prawa (534 mm)', 'Drążek L (876 mm)'],
        hardware=['2× rura Ø25 1500 mm (1F.3a)', '6× rozeta odlewana Shop Line (1F.3a–b)', '18× wkręt Ø3,5×16 (5.5a)'],
        tools=['pila', 'wkretarka', 'miarka', 'poziomica'],
        bullets=[
            'Dotnij <code>3</code> odcinki drążka <code>Ø25 mm</code> z puli <code>2 × 1,5 m</code> (<code>1F.3a</code>): <strong><code>534 mm</code></strong> (<code>N</code> połowa lewa), <strong><code>534 mm</code></strong> (<code>N</code> połowa prawa) oraz <strong><code>876 mm</code></strong> (<code>L</code> wzdłuż ściany — resztę <code>524 mm</code> zachowaj dla przedpokoju <code>PP</code>!).',
            'Wyznacz oś drążków na wysokości <strong><code>Y = 2037 mm</code></strong> (<code>65 mm</code> pod spodem wieńców <code>NW</code> i <code>LW</code>), w połowie głębokości przedziałów (w <code>L</code> na <code>X = 363 mm</code>).',
            'Przykręć wszystkie <code>6</code> odlewanych rozet <code>Shop Line</code> (<code>1F.3a–b</code>) mocnymi wkrętami <strong><code>Ø3,5 × 16 mm</code> (<code>5.5a</code>)</strong>, załóż drążki i dokręć śruby blokujące.',
        ],
        tak_nie=(
            'Przykręcać wszystkie <code>6</code> rozet wkrętami <strong><code>Ø3,5 × 16 mm</code> (<code>5.5a</code>)</strong> na osi <code>Y = 2037 mm</code>.',
            'NIE używać krótkich wkrętów dołączonych w woreczku z drążkami (zbyt płytki chwyt w płycie <code>18 mm</code> pod ciężarem kurtek!).'
        ),
    ),
    dict(
        num='11',
        title='Fronty górne chowane GD-F1 i GD-F2',
        subtitle='173H7100 + 4× ogranicznik 86° + długie TIP-ON w GNP rozsunięte o ΔY ≥ 30 mm',
        parts=['GD-F1 (530 × 422)', 'GD-F2 (530 × 422)'],
        hardware=['4× zawias 70T3790.TL INSERTA (1B.1)', '4× prowadnik 173H7100 (1B.5)', '4× ogranicznik 86° 70T3553 (1B.2)', '2 kpl. długi TIP-ON 956A1004 + 956A1201 (1E.1)', '8× Ø4,0×16 (5.4)', '4× Ø3,5×15 (5.5b)'],
        tools=['wkretarka', 'miarka', 'druk3d'],
        bullets=[
            'W bokach <code>GNB-1</code> i <code>GNB-2</code> (piloty CNC <code>Ø3 × 12 mm</code>, linia <code>57 mm</code> od przedniej krawędzi) przykręć <code>4×</code> prowadniki <strong>mimośrodowe <code>Blum 173H7100</code> (<code>1B.5</code>)</strong> wkrętami <code>Ø4,0 × 16</code> (<code>5.4</code>).',
            'Wepnij <code>4×</code> zawiasy wpuszczane <code>70T3790.TL INSERTA</code> bez sprężyny (<code>1B.1</code>) w puszki <code>GD-F1</code> i <code>GD-F2</code> i <strong>OBOWIĄZKOWO załóż <code>4×</code> ogranicznik kąta otwarcia <code>86°</code> (<code>70T3553</code>, <code>1B.2</code>)</strong> — na oba zawiasy <code>F1</code> (chroni narożnik <code>GLB1</code>) oraz oba zawiasy <code>F2</code> (chroni prawą ścianę)!',
            'Na przegrodzie środkowej <code>GNP</code> przykręć oba adaptery długiego <strong><code>TIP-ON 956A1004 + 956A1201</code> (<code>1E.1</code>)</strong> wkrętami <code>Ø3,5 × 15</code> (<code>5.5b</code>), <strong>cofnięte o <code>40 mm</code> od przedniej krawędzi <code>GNP</code></strong> i <strong>OBOWIĄZKOWO rozsunięte w pionie o <code>ΔY ≥ 30 mm</code></strong> między stroną lewą i prawą (żeby wkręty <code>15 mm</code> w płycie <code>18 mm</code> się minęły!).',
            'Zepnij <code>GD-F1</code> i <code>GD-F2</code>, ustaw szczelinomierzami 3D równą szczelinę <strong><code>2,0 mm</code></strong> wokół frontów i sprawdź odbicie <code>TIP-ON</code>.',
        ],
        tak_nie=(
            'Użyć wyłącznie prowadników <strong><code>173H7100</code> (<code>1B.5</code>)</strong> z wkrętami <code>Ø4,0 × 16</code> (<code>5.4</code>); założyć <strong><code>4×</code> ogranicznik <code>86°</code> (<code>1B.2</code>)</strong>; rozsunąć adaptery <code>TIP-ON</code> w <code>GNP</code> o <strong><code>ΔY ≥ 30 mm</code></strong>.',
            'ODRZUCIĆ fasolkowe <strong><code>173L6100</code> z pudełek pralni (<code>1C.1</code>)</strong>! NIE montować obu adapterów <code>TIP-ON</code> na tej samej wysokości po dwóch stronach <code>GNP</code> (wkręty zderzą się w środku płyty <code>18 mm</code>!).'
        ),
        extra_html='''
        <div class="note-card">
          <div class="note-title">WYKOŃCZENIE PO MONTAŻU: AKRYL DO SZCZELIN PRZY ŚCIANACH I SUFICIE (5.14)</div>
          <p>Szczeliny przy prawej ścianie (<code>4–8 mm</code>), przy ścianie z drzwiami (<code>3–10 mm</code>) i pod sufitem (<code>4–7 mm</code>) wykończ dopiero po zakończeniu montażu. <strong>UWAGA NA PUŁAPKĘ KOLORU:</strong> <code>Soudal Akryl Beżowy 137684</code> wysycha na odcień <strong>jasnoróżowy / łososiowy</strong> i nie pasuje do <code>Egger U702 Kaszmir</code>! Jeśli spoina będzie malowana farbą ścienną — użyj posiadanego białego akrylu; jeśli zostaje niemalowana — dobierz odcień na żywo do ścinka płyty <code>U702</code> w sklepie.</p>
        </div>
        ''',
    ),
]


OKUCIA_ROWS = [
    ('1B.1', 'Blum 70T3790.TL (zawias 110° wpuszczany INSERTA)', '4 szt.', 'Krok 11', 'Bez sprężyny, pod F1 i F2'),
    ('1B.2', 'Blum 70T3553 (ogranicznik kąta 86°)', '4 szt.', 'Krok 11', 'OBOWIĄZKOWO na oba zawiasy F1 i F2!'),
    ('1B.3', 'Blum T60.1125W (wałek synchronizacji 1125 mm)', '1 szt.', 'Krok 02, 09', 'Dociąć na 267 mm (SZ1) + 609 mm (SZ2)'),
    ('1B.5', 'Blum 173H7100 (prowadnik 0 mm mimośród)', '4 szt.', 'Krok 11', 'TAK ✓ — ODRZUCIĆ fasolkowe 173L6100 z 1C.1!'),
    ('1B.6 / 1B.7', 'Blum T51.7601L + T51.7601R (sprzęgła MOVENTO)', '2 pary', 'Krok 02', 'Przykręcać WYŁĄCZNIE Ø3,5×15 (5.5b) w 16 mm!'),
    ('1C.2 / 1D.1', 'MOVENTO 760H5000S (N) + 760H6000S (L)', '1 + 1 kpl.', 'Krok 09', 'Oś 38,5 mm nad półką, 4. otwór bloku na 58,5 mm (2.: 40,5 mm; BEZ 298.7600!)'),
    ('1D.4', 'Konfirmat Häfele 7,0 × 50 mm', '111 szt.', 'Krok 03, 04', '79× N + 32× GN (6× NP→NS-4/5 pominięte; NIE w 16 mm i NIE w L/GL!)'),
    ('1D.6', 'Zaślepki ABS 14 mm Kaszmir 5981 BS', '6 szt.', 'Krok 03', 'Na 6 widocznych łbów konfirmatów w NP'),
    ('1D.9', 'Kątownik komandorek Kaszmir 25×25×20', '~60 szt.', 'Krok 03, 05, 06', '4–6× pod NS-4/5 przy NP + ~38× w L + ~16× w GL (+ Ø3,5×15 z 5.5b)'),
    ('1D.13', 'Zatrzask magnetyczny biały z blaszką', '4 kpl.', 'Krok 08', 'Dół zdejmowanych osłon NO-1 i NO-2'),
    ('1E.1', 'Blum TIP-ON DŁUGI 956A1004 + 956A1201', '2 kpl.', 'Krok 11', 'Na GNP: cofnięte 40 mm, rozsunięte ΔY ≥ 30 mm!'),
    ('1F.1', 'Blum T60L7340 (TIP-ON BLUMOTION L1 + T60.000D)', '2 kpl.', 'Krok 09', '0–20 kg, na prowadnice SZ1 i SZ2'),
    ('1F.3a–b', 'Drążek Ø25 mm (2×1,5 m) + 6 rozet Shop Line', '3 odc. + 6', 'Krok 10', '534 + 534 + 876 mm; rozety na Ø3,5×16 (5.5a!)'),
    ('4.5 / 4.8', 'Rura spiro Ø125 (tuleja 60–80 mm) + taśma FIXO', '1 odc.', 'Krok 07', 'Łączy przewód (573 mm) przez GLB1 z kratką'),
    ('5.1–5.2b', 'DuoPower 8×65 + Domax CPW 6×100 + M6 DIN 9021', '~8 kpl.', 'Krok 03–06', 'Przez NT, GNT, LT, GLT i podkładki 5 mm PET-G'),
    ('5.4 / 5.5a / 5.5b', 'Ø4×16 (173H7100) + Ø3,5×16 (rozety) + Ø3,5×15 (16 mm/1D.9)', 'pula', 'Krok 02, 05–11', '5.5b pod sprzęgła w dnie 16 mm — NIE dłuższe!'),
    ('5.6a / 5.6b / 5.12', 'Ø4×30 stożkowe (GND/GLD) + podkładkowe + M4 DIN 9021 (F3/F4)', 'pula', 'Krok 04, 06, 09', 'Pod F3/F4 WYŁĄCZNIE 5.6b + 5.12 (NIE 5.6a!)'),
    ('5.13c', 'Kątownik 20×20×16 (LunFix)', '4 szt.', 'Krok 08', 'Góra zdejmowanych osłon NO-1 i NO-2'),
    ('5.15', 'Konfirmat PanChan 5 × 40 mm', '34 szt.', 'Krok 02', 'WYŁĄCZNIE skrzynki 16 mm SZ1 (16) + SZ2 (18)!'),
    ('6.5a / 6.5b / 6.11a', 'Maro 7×50 + fazownik 10,4 + adapter kątowy 90°', '1 kpl.', 'Krok 01, 02, 05, 06', '6.11a do łączników w ciasnych przedziałach L/GL'),
    ('S.3', 'Otwornica BiM Ø127 mm (Leroy Merlin)', '1 szt.', 'Krok 01', 'UWAGA HEX 11 mm: wiercić SDS+ 13 mm BEZ UDARU!'),
]


INV_PIECE_LABELS = {
    'NB': ['NB-1', 'NB-2'],
    'GNB': ['GNB-1', 'GNB-2'],
    'NO': ['NO-1', 'NO-2'],
    'NS': ['#1', '#2', '#3', '#4', '#5'],
    'LS': ['#1', '#2', '#3'],
    'S1B': ['S1B-1', 'S1B-2'],
    'S1C': ['S1C-1', 'S1C-2'],
    'S2B': ['S2B-1', 'S2B-2'],
    'S2C': ['S2C-1', 'S2C-2'],
}


def count_holes_by_prefix(otwory):
    by_code = {}
    for part in otwory:
        code = part['code']
        parts = code.rsplit('-', 1)
        base = parts[0] if len(parts) == 2 and parts[1].isdigit() else code
        c = len(part.get('holes', []))
        by_code[base] = by_code.get(base, 0) + c
        by_code[code] = c
    return by_code


def _inv_checkboxes_cell(grp, kod, qty):
    labels = INV_PIECE_LABELS.get(kod)
    chips = []
    for i in range(1, qty + 1):
        lbl = labels[i - 1] if (labels and len(labels) >= i) else ('1/1' if qty == 1 else '#%d' % i)
        key = '%s:%s:%d' % (grp, kod, i)
        chips.append(
            '<label class="inv-cb-chip"><input type="checkbox" class="inv-check" data-grp="%s" data-inv="%s"><span>%s</span></label>'
            % (esc(grp), esc(key), esc(lbl))
        )
    return '<td><div class="inv-cb-wrap">%s</div></td>' % ''.join(chips)


def build_inventory_html(f18, f16, otwory, podsum):
    hmap = count_holes_by_prefix(otwory)

    def rows_from(rows, badge_html, grp):
        out = []
        for r in rows:
            kod = r['KOD']
            szt = r['SZT']
            qty = int(szt)
            dl = r['DL']
            sz = r['SZ']
            okl = r['OKLEINA'] or '—'
            h_cnt = hmap.get(kod, 0)
            if kod in ('F1', 'F2'):
                h_txt = '2 puszki INSERTA'
            else:
                h_txt = '%d otw.' % h_cnt if h_cnt else 'brak CNC'
            cb_td = _inv_checkboxes_cell(grp, kod, qty)
            out.append(
                '<tr data-inv-row="%s:%s">%s<td><strong>%s</strong> %s</td><td>%s</td><td><code>%s × %s</code></td>'
                '<td class="num">%s</td><td>%s</td><td>%s</td></tr>'
                % (esc(grp), esc(kod), cb_td, esc(kod), badge_html, esc(r['NAZWA']), esc(dl), esc(sz), esc(szt), esc(okl), esc(h_txt))
            )
        return '\n'.join(out)

    b18 = '<span class="mat-badge mat-18">18 MM U702</span>'
    b16 = '<span class="mat-badge mat-16">16 MM W960</span>'

    o_rows = []
    for kod, nazwa, ilosc, gdzie, uwaga in OKUCIA_ROWS:
        is_warn = any(w in uwaga for w in ('ODRZUCIĆ', 'BEZ ', 'NIE ', 'OBOWIĄZKOWO', 'ΔY', 'WYŁĄCZNIE'))
        cls = ' class="row-warn"' if is_warn else ''
        cb_td = _inv_checkboxes_cell('hw', kod, 1)
        o_rows.append(
            '<tr data-inv-row="hw:%s"%s>%s<td><code>%s</code></td><td>%s</td><td class="num">%s</td><td>%s</td><td>%s</td></tr>'
            % (esc(kod), cls, cb_td, esc(kod), esc(nazwa), esc(ilosc), esc(gdzie), esc(uwaga))
        )

    tot_18 = podsum['formatki']['sztuki']
    tot_16 = podsum['formatki_16mm']['sztuki']
    tot_b = tot_18 + tot_16
    tot_hw = len(OKUCIA_ROWS)

    return '''
    <section id="inwentarz" class="inv-section">
      <div class="section-head">
        <h2>Inwentarz przed startem — Garderoba (36× 18 mm U702 + 10× 16 mm W960)</h2>
        <div class="inv-meta">
          <span><strong>%d</strong> szt. kaszmir <code>18 mm U702</code> (<code>%.2f m²</code>)</span>
          <span><strong>%d</strong> szt. białe <code>16 mm W960</code> (<code>%.2f m²</code> = wyłącznie SZ1/SZ2!)</span>
          <span><strong>111</strong> konfirmatów <code>7×50</code> (z 117) + <strong>34</strong> konfirmatów <code>5×40</code></span>
          <span><strong>~60</strong> komandorków <code>U702</code> (L, GL + NS-4/5 przy NP)</span>
          <span><strong>%d</strong> otworów CNC (<code>%d</code> kolizji)</span>
        </div>
        <div class="inv-toolbar">
          <div class="inv-toolbar-stats">
            <span id="inv-prog-boards" class="inv-prog-pill">Przyniesiono płyt: 0 / %d szt. (18 mm: 0/%d • 16 mm: 0/%d)</span>
            <span id="inv-prog-hw" class="inv-prog-pill">Okucia: 0 / %d</span>
          </div>
          <div class="inv-toolbar-actions">
            <button id="btn-inv-hide" class="btn btn-sm" type="button">Ukryj przyniesione</button>
            <button id="btn-inv-reset" class="btn btn-sm" type="button">Wyczyść odznaczenia</button>
          </div>
        </div>
      </div>
      <div class="inv-tabs">
        <details open>
          <summary>1. Formatki 18 mm U702 ST9 Kaszmir z <code>wyniki/formatki.csv</code> (%d pozycji / %d szt.) <span class="inv-sum-badge" id="inv-sum-b18">0 / %d szt.</span></summary>
          <div class="tbl-wrap">
            <table>
              <thead><tr><th>PRZYNIESIONE</th><th>KOD</th><th>ELEMENT</th><th>DL × SZ (MM)</th><th>SZT</th><th>OKLEINA</th><th>OTWORY CNC</th></tr></thead>
              <tbody>%s</tbody>
            </table>
          </div>
        </details>
        <details open>
          <summary>2. Formatki 16 mm W960 SM Białe (skrzynki SZ1/SZ2) z <code>wyniki/formatki_16mm.csv</code> (%d pozycji / %d szt.) <span class="inv-sum-badge" id="inv-sum-b16">0 / %d szt.</span></summary>
          <div class="tbl-wrap">
            <table>
              <thead><tr><th>PRZYNIESIONE</th><th>KOD</th><th>ELEMENT</th><th>DL × SZ (MM)</th><th>SZT</th><th>OKLEINA</th><th>OTWORY CNC</th></tr></thead>
              <tbody>%s</tbody>
            </table>
          </div>
        </details>
        <details open>
          <summary>3. Paczki okuć i materiałów <code>OKUCIA-01</code> (z zaznaczeniem pułapek!) <span class="inv-sum-badge" id="inv-sum-hw">0 / %d</span></summary>
          <div class="tbl-wrap">
            <table>
              <thead><tr><th>PRZYNIESIONE</th><th>KOD</th><th>POZYCJA</th><th>ILOŚĆ</th><th>KROK</th><th>UWAGI MONTAŻOWE</th></tr></thead>
              <tbody>%s</tbody>
            </table>
          </div>
        </details>
      </div>
    </section>
    ''' % (
        tot_18, podsum['formatki']['m2'],
        tot_16, podsum['formatki_16mm']['m2'],
        podsum['otwory_lacznie'], podsum['kolizje_otworow'],
        tot_b, tot_18, tot_16, tot_hw,
        podsum['formatki']['pozycje'], tot_18, tot_18,
        rows_from(f18, b18, 'b18'),
        podsum['formatki_16mm']['pozycje'], tot_16, tot_16,
        rows_from(f16, b16, 'b16'),
        tot_hw,
        '\n'.join(o_rows),
    )


def render_step_card(model, idx, step, extra_override=None):
    iso_svg = build_garderoba_iso(model, idx)
    lupka_html = garderoba_lupka(idx)
    parts_html = ''.join('<span class="chip chip-part">%s</span>' % esc(p) for p in step['parts'])
    hw_html = ''.join('<span class="chip chip-hw">%s</span>' % esc(h) for h in step['hardware'])
    tools_html = ''.join(render_tool_pill(t) for t in step['tools'])
    bullets_html = ''.join('<li>%s</li>' % b for b in step['bullets'])

    warn_html = ''
    has_warn = '0'
    if step.get('tak_nie'):
        has_warn = '1'
        tak_txt, nie_txt = step['tak_nie']
        warn_html = '''
        <div class="taknie-grid">
          <div class="tak-box">
            <div class="tn-badge tak-badge">TAK &#10003;</div>
            <p>%s</p>
          </div>
          <div class="nie-box">
            <div class="tn-badge nie-badge">NIE &#10007;</div>
            <p>%s</p>
          </div>
        </div>
        ''' % (tak_txt, nie_txt)

    extra = extra_override if extra_override is not None else step.get('extra_html', '')

    return '''
    <article id="krok-%s" class="step-card" data-step="%s" data-warn="%s">
      <header class="step-head">
        <div class="step-num-wrap">
          <span class="step-num">%s</span>
          <div>
            <h2>%s</h2>
            <p class="step-sub">%s</p>
          </div>
        </div>
        <label class="done-toggle"><input type="checkbox" class="step-check" data-step="%s"><span>Zrobione</span></label>
      </header>

      <div class="need-bar">
        <div class="need-group"><span class="need-lbl">FORMATKI:</span> %s</div>
        <div class="need-group"><span class="need-lbl">OKUCIA / PACZKI:</span> %s</div>
        <div class="need-group need-tools"><span class="need-lbl">NARZĘDZIA:</span> %s</div>
      </div>

      <div class="visual-grid">
        <div class="svg-stage">
          <div class="stage-tag">WIDOK IZOMETRYCZNY (Z MODEL.JS)</div>
          %s
        </div>
        <div class="lupka-col">
          %s
        </div>
      </div>

      %s
      %s

      <ol class="step-list">%s</ol>
    </article>
    ''' % (
        step['num'], step['num'], has_warn,
        step['num'], esc(step['title']), esc(step['subtitle']),
        step['num'],
        parts_html, hw_html, tools_html,
        iso_svg, lupka_html,
        warn_html, extra,
        bullets_html,
    )


CSS = r'''
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{
  margin:0;
  font-family:system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;
  background:var(--background,#f4f2ec);
  color:var(--foreground,#141413);
  line-height:1.5;
  -webkit-font-smoothing:antialiased;
}
code{
  font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;
  font-size:0.9em;
  padding:1px 5px;
  border-radius:4px;
  background:rgba(127,127,127,0.12);
}
.page{max-width:1160px;margin:0 auto;padding:18px 16px 64px}
.cover{
  background:var(--card,#ffffff);
  border:2px solid var(--foreground,#141413);
  border-radius:12px;
  padding:20px 22px;
  margin-bottom:16px;
}
.cover-top{display:flex;justify-content:space-between;align-items:flex-start;gap:16px;flex-wrap:wrap}
.brand-row{display:flex;align-items:center;gap:12px;flex-wrap:wrap}
.ikea-badge{
  background:#141413;color:#ffe299;
  font-weight:900;letter-spacing:0.08em;font-size:13px;
  padding:6px 11px;border-radius:6px;text-transform:uppercase;
}
.cover h1{margin:6px 0 4px;font-size:clamp(22px,3vw,30px);font-weight:900;letter-spacing:-0.02em}
.cover-sub{margin:0;color:var(--muted-foreground,#57534e);font-size:14px}
.cover-actions{display:flex;gap:8px;flex-wrap:wrap;align-items:center}
.btn{
  display:inline-flex;align-items:center;gap:6px;
  font:inherit;font-size:13.5px;font-weight:700;
  padding:8px 13px;border-radius:8px;cursor:pointer;text-decoration:none;
  border:1.5px solid var(--foreground,#141413);
  background:var(--content,#ffffff);color:var(--foreground,#141413);
}
.btn-primary{background:#141413;color:#ffffff;border-color:#141413}
.btn-active{background:#b91c1c;color:#ffffff;border-color:#b91c1c}
.order-ribbon{
  margin-top:14px;padding:10px 12px;border-radius:8px;
  background:rgba(242,166,35,0.16);border:1px solid rgba(180,83,9,0.35);
  font-size:13px;font-weight:600;
}
.toc-bar{
  background:var(--card,#ffffff);
  border:1.5px solid var(--border,#d4cfc4);
  border-radius:10px;padding:10px 12px;margin-bottom:16px;
}
.back-top{
  position:fixed;right:14px;bottom:14px;z-index:25;
  text-decoration:none;font-size:12.5px;font-weight:800;
  padding:7px 12px;border-radius:999px;
  background:#141413;color:#ffe299;border:1.5px solid #ffe299;
  box-shadow:0 4px 12px rgba(0,0,0,0.22);
}
.toc-head{display:flex;justify-content:space-between;align-items:center;gap:10px;margin-bottom:8px;font-size:12.5px;font-weight:700}
.toc-chips{display:flex;gap:6px;flex-wrap:wrap}
.toc-chip{
  display:inline-flex;align-items:center;gap:5px;
  text-decoration:none;font-size:12px;font-weight:700;
  padding:4px 8px;border-radius:6px;
  border:1px solid var(--border,#d4cfc4);
  background:var(--background,#f4f2ec);color:var(--foreground,#141413);
}
.toc-chip.is-done{background:#dcfce7;border-color:#166534;color:#14532d}
.toc-chip .tn{font-weight:900}
.inv-section{
  background:var(--card,#ffffff);
  border:1.5px solid var(--border,#d4cfc4);
  border-radius:12px;padding:16px 18px;margin-bottom:20px;
}
.section-head h2{margin:0 0 8px;font-size:18px;font-weight:800}
.inv-meta{display:flex;gap:10px;flex-wrap:wrap;font-size:13px;margin-bottom:10px}
.inv-meta span{padding:4px 9px;border-radius:6px;background:var(--background,#f4f2ec);border:1px solid var(--border,#d4cfc4)}
.inv-toolbar{display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap;margin:10px 0 4px}
.inv-toolbar-stats,.inv-toolbar-actions{display:flex;gap:6px;flex-wrap:wrap;align-items:center}
.inv-prog-pill{
  display:inline-flex;align-items:center;gap:5px;
  padding:4px 10px;border-radius:999px;font-size:12.5px;font-weight:800;
  background:var(--background,#f4f2ec);border:1.5px solid var(--border,#d4cfc4);color:var(--foreground,#141413);
}
.inv-prog-pill.is-done,.inv-sum-badge.is-done{background:#dcfce7;border-color:#166534;color:#14532d}
.btn-sm{font-size:12px;padding:5px 10px;border-radius:7px}
.inv-sum-badge{
  display:inline-block;margin-left:8px;padding:1px 8px;border-radius:999px;
  font-size:11.5px;font-weight:800;white-space:nowrap;vertical-align:1px;
  background:var(--background,#f4f2ec);border:1px solid var(--border,#c8c2b6);color:var(--foreground,#141413);
}
details{margin-top:10px;border:1px solid var(--border,#d4cfc4);border-radius:8px;padding:8px 10px}
summary{cursor:pointer;font-weight:800;font-size:14px;padding:4px 2px}
.tbl-wrap{overflow-x:auto;margin-top:8px}
table{width:100%;border-collapse:collapse;font-size:12.5px;min-width:560px}
th,td{text-align:left;padding:6px 8px;border-bottom:1px solid var(--border,#e5e0d5);vertical-align:top}
th{font-size:11.5px;letter-spacing:0.04em;text-transform:uppercase;color:var(--muted-foreground,#57534e);background:var(--background,#f6f4ef)}
td.num{text-align:right;font-variant-numeric:tabular-nums;white-space:nowrap}
tr.row-warn td{background:rgba(220,38,38,0.06)}
.inv-cb-wrap{display:flex;flex-wrap:wrap;gap:4px;min-width:64px}
.inv-cb-chip{
  display:inline-flex;align-items:center;gap:4px;cursor:pointer;
  font-size:11px;font-weight:700;padding:2px 6px;border-radius:5px;
  border:1px solid #c8c2b6;background:#ffffff;color:#141413;white-space:nowrap;
  user-select:none;
}
.inv-cb-chip input{margin:0;cursor:pointer;accent-color:#166534;width:14px;height:14px}
.inv-cb-chip.is-checked{background:#dcfce7;border-color:#166534;color:#14532d}
#inwentarz tr.is-partial td{background:#fffbeb}
#inwentarz tr.is-brought td{background:#ecfdf3;color:#4b5563}
body.hide-brought #inwentarz tr.is-brought{display:none}
.mat-badge{display:inline-block;font-size:10px;font-weight:800;padding:1px 5px;border-radius:4px;margin-left:4px;vertical-align:1px}
.mat-18{background:#e7dfd4;color:#292524;border:1px solid #b8aea0}
.mat-16{background:#ffffff;color:#b91c1c;border:1px solid #b91c1c}
.step-card{
  background:var(--card,#ffffff);
  border:2px solid var(--foreground,#141413);
  border-radius:12px;padding:18px 20px;margin-bottom:22px;
  break-inside:avoid;page-break-inside:avoid;
}
.step-head{display:flex;justify-content:space-between;align-items:flex-start;gap:12px;margin-bottom:12px;flex-wrap:wrap}
.step-num-wrap{display:flex;align-items:flex-start;gap:14px}
.step-num{
  display:inline-flex;align-items:center;justify-content:center;
  min-width:54px;height:54px;padding:0 10px;
  background:#141413;color:#ffffff;border-radius:10px;
  font-size:28px;font-weight:900;font-variant-numeric:tabular-nums;line-height:1;
}
.step-head h2{margin:0;font-size:clamp(18px,2.2vw,22px);font-weight:900;line-height:1.2}
.step-sub{margin:3px 0 0;font-size:13.5px;color:var(--muted-foreground,#57534e)}
.done-toggle{
  display:inline-flex;align-items:center;gap:6px;
  font-size:13px;font-weight:700;cursor:pointer;
  padding:6px 10px;border-radius:8px;border:1px solid var(--border,#d4cfc4);
  background:var(--background,#f4f2ec);
}
.step-card.is-done{border-color:#166534}
.step-card.is-done .step-num{background:#166534}
.need-bar{
  display:flex;flex-direction:column;gap:7px;
  padding:10px 12px;border-radius:8px;margin-bottom:14px;
  background:var(--background,#f6f4ef);border:1px solid var(--border,#d4cfc4);
}
.need-group{display:flex;align-items:center;gap:6px;flex-wrap:wrap;font-size:12.5px}
.need-lbl{font-size:11px;font-weight:900;letter-spacing:0.05em;color:var(--muted-foreground,#57534e);margin-right:2px}
.chip{display:inline-block;padding:2px 8px;border-radius:5px;font-weight:700;font-size:12px}
.chip-part{background:#141413;color:#ffe299}
.chip-hw{background:var(--card,#ffffff);border:1px solid var(--border,#c8c2b6);color:var(--foreground,#141413)}
.tool-pill{
  display:inline-flex;align-items:center;gap:5px;
  padding:2px 8px 2px 4px;border-radius:6px;
  background:#ffffff;border:1px solid #c8c2b6;color:#141413;font-size:12px;font-weight:600;
}
.tool-pill svg{width:22px;height:22px;flex:0 0 22px}
.visual-grid{
  display:grid;grid-template-columns:minmax(0,1.55fr) minmax(0,1fr);gap:14px;
  margin-bottom:14px;align-items:stretch;
}
.svg-stage,.lupka-box{
  background:#fcfbf8;color:#141413;
  border:1.5px solid #d4cfc4;border-radius:10px;padding:10px;
  display:flex;flex-direction:column;
}
.stage-tag,.lupka-head{
  font-size:11px;font-weight:900;letter-spacing:0.05em;text-transform:uppercase;
  color:#44403c;margin-bottom:6px;display:flex;align-items:center;gap:5px;
}
.lupka-ico{font-size:14px;line-height:1}
.iso-svg,.lupka-svg,.ortho-svg{display:block;width:100%;height:auto}
.svg-scroll{overflow-x:auto;-webkit-overflow-scrolling:touch;max-width:100%;margin:4px 0 6px}
.scroll-hint{display:none;font-size:11px;font-weight:700;color:#475569;text-align:center;margin:2px 0 4px}
.hm-strip-svg{display:block;width:100%;height:auto}
.taknie-grid{
  display:grid;grid-template-columns:1fr 1fr;gap:10px;margin:12px 0 14px;
  break-inside:avoid;
}
.tak-box,.nie-box{border-radius:9px;padding:10px 12px;font-size:13.5px}
.tak-box{background:#ecfdf3;border:2px solid #166534;color:#14532d}
.nie-box{background:#fef2f2;border:2px solid #b91c1c;color:#7f1d1d}
.tak-box p,.nie-box p{margin:4px 0 0}
.tn-badge{display:inline-block;font-size:11.5px;font-weight:900;letter-spacing:0.06em;padding:2px 8px;border-radius:4px}
.tak-badge{background:#166534;color:#ffffff}
.nie-badge{background:#b91c1c;color:#ffffff}
.ortho-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;margin:12px 0}
.ortho-card{background:#fcfbf8;color:#141413;border:1.5px solid #d4cfc4;border-radius:9px;padding:10px;min-width:0;break-inside:avoid}
.ortho-card-wide{grid-column:1 / -1}
.ortho-title{font-size:11.5px;font-weight:800;text-align:center;margin-bottom:5px;color:#141413}
.hm-legend{display:flex;flex-wrap:wrap;gap:8px 14px;align-items:center;font-size:12px;margin:10px 0 12px;padding:8px 12px;border-radius:8px;background:var(--content,#f7f5f0);border:1px solid var(--border,#d4cfc4)}
.hm-lg-item{display:inline-flex;align-items:center;gap:6px}
.hm-dot{display:inline-block;width:12px;height:12px;border-radius:50%;flex:none}
.hm-dot-ok{background:#16a34a;border:2px solid #14532d;box-shadow:0 0 0 2px #dcfce7 inset}
.hm-dot-no{background:#fee2e2;border:2px solid #b91c1c;color:#b91c1c;font-size:9px;font-weight:900;line-height:9px;text-align:center}
.hm-dot-pilot{background:#e5e7eb;border:1.5px solid #475569;width:9px;height:9px}
.hm-dot-box16{background:#fef3c7;border:2px solid #b45309}
.hm-bar-abs{display:inline-block;width:18px;height:5px;background:#ea580c;border-radius:1px;flex:none}
.table-wrap{overflow-x:auto;-webkit-overflow-scrolling:touch;max-width:100%}
.hm-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px;margin:12px 0;align-items:start}
.hm-card{background:#fcfbf8;color:#141413;border:1.5px solid #d4cfc4;border-radius:10px;padding:12px;min-width:0;break-inside:avoid}
.hm-card-wide{grid-column:1 / -1}
.hm-card-stop{border:2px solid #b91c1c;background:#fff8f8}
.hm-ruler-card{margin:10px 0 12px;background:#ffffff}
.hm-head-row{display:flex;gap:10px;align-items:flex-start;margin-bottom:6px}
.hm-loc-svg{flex:0 0 64px;width:64px;height:54px;border-radius:4px}
.hm-howto{background:#fffbeb;border:1px solid #f59e0b;border-left:4px solid #d97706;border-radius:6px;padding:6px 10px;font-size:11.5px;line-height:1.4;color:#451a03;margin:6px 0 8px}
.hm-title{font-size:13px;font-weight:900;margin-bottom:2px;color:#141413;display:flex;flex-wrap:wrap;justify-content:space-between;gap:6px;align-items:center}
.hm-sub{font-size:11.5px;color:#44403c;margin-bottom:4px;line-height:1.38}
.hm-pill{font-size:10.5px;font-weight:900;padding:2px 7px;border-radius:999px;white-space:nowrap}
.hm-pill-ok{background:#dcfce7;color:#14532d;border:1px solid #166534}
.hm-pill-no{background:#fee2e2;color:#7f1d1d;border:1px solid #b91c1c}
.hm-pill-scale{background:#f1f5f9;color:#334155;border:1px solid #94a3b8}
.hm-subgrid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}
.hm-subgrid > div,.hm-subgrid-3 > div{min-width:0}
.hm-subgrid-3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px}
.hm-face-lbl{font-size:10.8px;font-weight:800;text-align:center;color:#1f2937;margin:4px 0 3px;padding:3px 6px;border-radius:5px;background:#f1f5f9}
.hm-svg{display:block;width:100%;height:auto;max-width:100%}
.inv-head{display:flex;flex-wrap:wrap;justify-content:space-between;gap:8px;align-items:center}
.inv-head h2{margin:0;font-size:18px;font-weight:800}
.badge{font-size:11.5px;font-weight:800;padding:3px 9px;border-radius:999px;background:#141413;color:#ffe299}
.step-list{margin:10px 0 0;padding-left:20px}
.step-list li{font-size:14px;margin-bottom:7px;overflow-wrap:anywhere}
.note-card{
  margin:12px 0;padding:12px 14px;border-radius:9px;
  background:#fffbeb;border:1.5px solid #d97706;color:#451a03;font-size:13.5px;
}
.note-title{font-weight:900;font-size:12px;letter-spacing:0.04em;margin-bottom:4px}
.note-card p{margin:0}
.footer{margin-top:24px;font-size:12.5px;color:var(--muted-foreground,#57534e);text-align:center}
body.only-warn .step-card[data-warn="0"]{display:none}
@media (max-width:860px){
  .visual-grid{grid-template-columns:1fr}
  .taknie-grid{grid-template-columns:1fr}
  .ortho-grid{grid-template-columns:1fr}
  .hm-grid,.hm-subgrid,.hm-subgrid-3{grid-template-columns:1fr}
}
@media (max-width:720px){
  .page{padding:10px 8px 48px}
  .cover,.step-card,.inv-section{padding:12px}
  .hm-card,.ortho-card{padding:9px}
  .hm-head-row{gap:8px}
  .hm-loc-svg{flex:0 0 56px;width:56px;height:47px}
  .step-num{min-width:44px;height:44px;font-size:22px}
  .toc-bar{position:static}
  .hm-pill{white-space:normal}
  .scroll-hint{display:block}
}
@media print{
  body{background:#ffffff !important;color:#000000 !important}
  .toc-bar,.cover-actions,.done-toggle,.back-top,.inv-toolbar-actions{display:none !important}
  body.hide-brought #inwentarz tr.is-brought{display:table-row !important}
  .page{max-width:none;padding:0}
  .cover,.step-card,.inv-section{border-color:#000000;box-shadow:none}
  .step-card{break-inside:auto}
  .visual-grid,.taknie-grid,.hm-card,.ortho-card,.hm-howto{break-inside:avoid;page-break-inside:avoid}
  #otwory-powiekszenie{break-inside:auto}
  .svg-scroll{overflow:visible}
  .hm-strip-svg{min-width:0 !important;width:100% !important}
  .step-card{page-break-after:auto}
}
'''

JS = r'''
(function(){
  var KEY='hf_garderoba_ikea_v2026_12_29';
  var done={};
  try{done=JSON.parse(localStorage.getItem(KEY)||'{}')||{};}catch(e){done={};}
  var checks=document.querySelectorAll('.step-check');
  var prog=document.getElementById('prog-txt');
  function sync(){
    var cnt=0;
    for(var i=0;i<checks.length;i++){
      var cb=checks[i], id=cb.getAttribute('data-step'), on=!!done[id];
      cb.checked=on;
      var card=document.getElementById('krok-'+id);
      if(card)card.classList.toggle('is-done',on);
      var chip=document.getElementById('toc-'+id);
      if(chip)chip.classList.toggle('is-done',on);
      if(on)cnt++;
    }
    if(prog)prog.textContent=cnt+' / '+checks.length+' ukończono';
    try{localStorage.setItem(KEY,JSON.stringify(done));}catch(e){}
  }
  for(var i=0;i<checks.length;i++){
    checks[i].addEventListener('change',function(){
      done[this.getAttribute('data-step')]=this.checked;
      sync();
    });
  }
  var INV_KEY='hf_garderoba_inv_v1';
  var invDone={};
  try{invDone=JSON.parse(localStorage.getItem(INV_KEY)||'{}')||{};}catch(e){invDone={};}
  var invChecks=document.querySelectorAll('.inv-check');
  var invRows=document.querySelectorAll('#inwentarz tr[data-inv-row]');
  var invProgBoards=document.getElementById('inv-prog-boards');
  var invProgHw=document.getElementById('inv-prog-hw');
  var invSumB18=document.getElementById('inv-sum-b18');
  var invSumB16=document.getElementById('inv-sum-b16');
  var invSumHw=document.getElementById('inv-sum-hw');
  var tocInv=document.getElementById('toc-inv');
  function syncInv(){
    var c={b18:0,b16:0,hw:0}, t={b18:0,b16:0,hw:0};
    for(var i=0;i<invChecks.length;i++){
      var cb=invChecks[i], k=cb.getAttribute('data-inv'), g=cb.getAttribute('data-grp'), on=!!invDone[k];
      cb.checked=on;
      if(cb.parentElement)cb.parentElement.classList.toggle('is-checked',on);
      if(t[g]!==undefined){t[g]++;if(on)c[g]++;}
    }
    for(var r=0;r<invRows.length;r++){
      var row=invRows[r], rcs=row.querySelectorAll('.inv-check'), rc=0;
      for(var j=0;j<rcs.length;j++){if(rcs[j].checked)rc++;}
      var all=(rcs.length>0 && rc===rcs.length);
      var part=(rc>0 && rc<rcs.length);
      row.classList.toggle('is-brought',all);
      row.classList.toggle('is-partial',part);
    }
    var bAll=c.b18+c.b16, tbAll=t.b18+t.b16;
    if(invProgBoards){
      invProgBoards.textContent='Przyniesiono płyt: '+bAll+' / '+tbAll+' szt. (18 mm: '+c.b18+'/'+t.b18+' • 16 mm: '+c.b16+'/'+t.b16+')';
      invProgBoards.classList.toggle('is-done',tbAll>0 && bAll===tbAll);
    }
    if(invProgHw){
      invProgHw.textContent='Okucia: '+c.hw+' / '+t.hw;
      invProgHw.classList.toggle('is-done',t.hw>0 && c.hw===t.hw);
    }
    if(invSumB18){
      invSumB18.textContent=c.b18+' / '+t.b18+' szt.';
      invSumB18.classList.toggle('is-done',t.b18>0 && c.b18===t.b18);
    }
    if(invSumB16){
      invSumB16.textContent=c.b16+' / '+t.b16+' szt.';
      invSumB16.classList.toggle('is-done',t.b16>0 && c.b16===t.b16);
    }
    if(invSumHw){
      invSumHw.textContent=c.hw+' / '+t.hw;
      invSumHw.classList.toggle('is-done',t.hw>0 && c.hw===t.hw);
    }
    if(tocInv)tocInv.classList.toggle('is-done',tbAll>0 && bAll===tbAll);
    try{localStorage.setItem(INV_KEY,JSON.stringify(invDone));}catch(e){}
  }
  for(var i=0;i<invChecks.length;i++){
    invChecks[i].addEventListener('change',function(){
      invDone[this.getAttribute('data-inv')]=this.checked;
      syncInv();
    });
  }
  var btnInvHide=document.getElementById('btn-inv-hide');
  if(btnInvHide)btnInvHide.addEventListener('click',function(){
    var on=document.body.classList.toggle('hide-brought');
    btnInvHide.classList.toggle('btn-active',on);
    btnInvHide.textContent=on?'Pokaż wszystkie wiersze':'Ukryj przyniesione';
  });
  var btnInvReset=document.getElementById('btn-inv-reset');
  if(btnInvReset)btnInvReset.addEventListener('click',function(){
    if(!window.confirm('Wyczyścić wszystkie odznaczenia w sekcji Inwentarz?'))return;
    invDone={};
    syncInv();
  });
  var btnPrint=document.getElementById('btn-print');
  if(btnPrint)btnPrint.addEventListener('click',function(){window.print();});
  var btnWarn=document.getElementById('btn-warn');
  if(btnWarn)btnWarn.addEventListener('click',function(){
    var on=document.body.classList.toggle('only-warn');
    btnWarn.classList.toggle('btn-active',on);
    btnWarn.textContent=on?'Pokaż wszystkie kroki':'Tylko kroki z ostrzeżeniami TAK/NIE';
  });
  sync();
  syncInv();
})();
'''


def _rh_axes(u_ax, v_ax, t_ax):
    ax_map = {'x': 0, 'y': 1, 'z': 2}
    perm = [ax_map[u_ax], ax_map[v_ax], ax_map[t_ax]]
    inv = sum(1 for i in range(3) for j in range(i + 1, 3) if perm[i] > perm[j])
    return inv % 2 == 0


def _hole_world(p, h):
    """Odtwarza rzeczywiste współrzędne (x, y, z) środka otworu FACE z otwory.json."""
    u_ax, v_ax, t_ax = p['u'], p['v'], p['t']
    rh = _rh_axes(u_ax, v_ax, t_ax)
    du = p['DL'] - h['u'] if not rh else h['u']
    return {
        u_ax: p['lo'][u_ax] + du,
        v_ax: p['lo'][v_ax] + h['v'],
        t_ax: p['hi'][t_ax] if h['side'] == 'A' else p['lo'][t_ax],
    }


def _edge_hole_world(p, h):
    """Odtwarza rzeczywiste współrzędne (x, y, z) oraz wektor kierunku (w głąb płyty) otworu EDGE z otwory.json."""
    u_ax, v_ax, t_ax = p['u'], p['v'], p['t']
    rh = _rh_axes(u_ax, v_ax, t_ax)
    if h['n_axis_is_u']:
        n_ax, a_ax = u_ax, v_ax
        dec = p['DL'] - h['edge_coord'] if not rh else h['edge_coord']
        dal = h['along']
        n_sign = -h['into'] if not rh else h['into']
    else:
        n_ax, a_ax = v_ax, u_ax
        dec = h['edge_coord']
        dal = p['DL'] - h['along'] if not rh else h['along']
        n_sign = h['into']
    pos = {
        n_ax: p['lo'][n_ax] + dec,
        a_ax: p['lo'][a_ax] + dal,
        t_ax: (p['lo'][t_ax] + p['hi'][t_ax]) / 2.0,
    }
    return pos, n_ax, n_sign


def _verify_all_holes(otwory):
    """Programowa asercja poprawności odwzorowania FACE i EDGE (w tym rh == False) względem [lo, hi] i partnera."""
    by_code = {p['code']: p for p in otwory}
    for p in otwory:
        assert _rh_axes(p['u'], p['v'], p['t']) == p['rh'], 'Zła orientacja rh dla %s' % p['code']
        u_ax, v_ax = p['u'], p['v']
        for h in p['holes']:
            if h['kind'] == 'FACE':
                pos = _hole_world(p, h)
                for ax in ('x', 'y', 'z'):
                    assert p['lo'][ax] - 0.2 <= pos[ax] <= p['hi'][ax] + 0.2, (p['code'], h, pos)
                partner = by_code.get(h['partner'])
                if partner and not h.get('pin') and not h.get('pilot'):
                    for ax in (u_ax, v_ax):
                        assert partner['lo'][ax] - 1.5 <= pos[ax] <= partner['hi'][ax] + 1.5, ('FACE partner', p['code'], h, pos, partner['lo'], partner['hi'])
            else:
                pos, n_ax, n_sign = _edge_hole_world(p, h)
                for ax in ('x', 'y', 'z'):
                    assert p['lo'][ax] - 0.2 <= pos[ax] <= p['hi'][ax] + 0.2, (p['code'], h, pos)
                end_pos = dict(pos)
                end_pos[n_ax] += n_sign * h['depth']
                assert p['lo'][n_ax] - 0.2 <= end_pos[n_ax] <= p['hi'][n_ax] + 0.2, ('EDGE depth', p['code'], h, pos, end_pos)
                partner = by_code.get(h['partner'])
                if partner:
                    for ax in ('x', 'y', 'z'):
                        assert partner['lo'][ax] - 1.5 <= pos[ax] <= partner['hi'][ax] + 1.5, ('EDGE partner', p['code'], h, pos, partner['lo'], partner['hi'])


def _fmt_mm(val):
    r = round(val)
    if abs(val - r) < 0.05:
        return '%d' % r
    return ('%.1f' % val).replace('.', ',')


def _get_csv_map(f18, f16):
    m = {}
    for r in f18 + f16:
        m[r['KOD']] = r
    return m


def _gd_band_edges(code, csv_map):
    """Zwraca słownik oklejonych krawędzi ABS wg formatki*.csv: klucz osi -> lista ('lo'|'hi')."""
    base = code.split('-', 1)[0]
    row = csv_map.get(code) or csv_map.get(base)
    okl = (row['OKLEINA'] if row else '').strip()
    if not okl:
        return {}
    if code in ('NB-1', 'NB-2', 'NP'):
        return {'z': ['hi'], 'y': ['lo']}
    if code in ('LB1', 'LB2'):
        return {'x': ['hi'], 'y': ['lo']}
    if code in ('GLB1', 'GLB2'):
        return {'x': ['hi']}
    if code in ('NW', 'GND', 'GNG', 'GNB-1', 'GNB-2', 'GNP', 'NS-1', 'NS-2', 'NS-3', 'NS-4', 'NS-5', 'NK'):
        return {'z': ['hi']}
    if code in ('NO-1', 'NO-2'):
        return {'y': ['lo']}
    return {}


def _decollide_labels(items, min_gap=12.5, lo_bound=0.0, hi_bound=9999.0):
    """Łączy wartości różniące się o < 2 mm i rozsuwa etykiety bliższe niż min_gap px."""
    if not items:
        return []
    ordered = sorted(items, key=lambda t: t[0])
    merged = []
    for mm, px in ordered:
        if merged and abs(mm - merged[-1][0]) < 2.0:
            prev_mm, prev_px, cnt = merged[-1]
            merged[-1] = ((prev_mm * cnt + mm) / (cnt + 1), (prev_px * cnt + px) / (cnt + 1), cnt + 1)
        else:
            merged.append([mm, px, 1])
    out = [[_fmt_mm(m), p, p] for m, p, _ in merged]
    out.sort(key=lambda t: t[1])
    for i in range(1, len(out)):
        if out[i][2] - out[i - 1][2] < min_gap:
            out[i][2] = out[i - 1][2] + min_gap
    if out[-1][2] > hi_bound:
        out[-1][2] = hi_bound
        for i in range(len(out) - 2, -1, -1):
            if out[i + 1][2] - out[i][2] < min_gap:
                out[i][2] = out[i + 1][2] - min_gap
    if out[0][2] < lo_bound:
        out[0][2] = lo_bound
        for i in range(1, len(out)):
            if out[i][2] - out[i - 1][2] < min_gap:
                out[i][2] = out[i - 1][2] + min_gap
    return out


def _draw_dim_line_h(x1, x2, y, label, color='#334155'):
    xm = (x1 + x2) / 2.0
    return '\n'.join([
        '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="0.9"/>' % (x1, y, x2, y, color),
        '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="0.9"/>' % (x1, y - 3.2, x1, y + 3.2, color),
        '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="0.9"/>' % (x2, y - 3.2, x2, y + 3.2, color),
        '<text x="%.1f" y="%.1f" text-anchor="middle" font-size="7.6" font-weight="800" fill="%s" stroke="#fcfbf8" stroke-width="3" paint-order="stroke">%s</text>' % (xm, y - 4.0, color, esc(label)),
    ])


def _draw_dim_line_v(y1, y2, x, label, color='#334155', side='left'):
    ym = (y1 + y2) / 2.0
    tx_off = -4.2 if side == 'left' else 4.2
    rot = -90 if side == 'left' else 90
    return '\n'.join([
        '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="0.9"/>' % (x, y1, x, y2, color),
        '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="0.9"/>' % (x - 3.2, y1, x + 3.2, y1, color),
        '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="0.9"/>' % (x - 3.2, y2, x + 3.2, y2, color),
        '<text x="%.1f" y="%.1f" text-anchor="middle" font-size="7.6" font-weight="800" fill="%s" stroke="#fcfbf8" stroke-width="3" paint-order="stroke" transform="rotate(%d %.1f %.1f)">%s</text>' % (x + tx_off, ym, color, rot, x + tx_off, ym, esc(label)),
    ])


def _draw_abs_band_edges(w_ax, h_ax, band_map, ox, oy, bw, bh, flip_w=False, flip_h=False):
    segs = []
    for side_tag in band_map.get(w_ax, []):
        at_hi = (side_tag == 'hi')
        is_right = (at_hi and not flip_w) or ((not at_hi) and flip_w)
        x = ox + bw if is_right else ox
        segs.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#ea580c" stroke-width="4.5" stroke-linecap="butt"/>' % (x, oy, x, oy + bh))
    for side_tag in band_map.get(h_ax, []):
        at_hi = (side_tag == 'hi')
        is_bot = (at_hi and flip_h) or ((not at_hi) and (not flip_h))
        y = oy + bh if is_bot else oy
        segs.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#ea580c" stroke-width="4.5" stroke-linecap="butt"/>' % (ox, y, ox + bw, y))
    return '\n'.join(segs)


def _render_gd_mini_loc(codes):
    """Mini-lokalizator 64×54 px 'Gdzie w meblu' dla garderoby (L + GL + N + GN + SZ1/SZ2)."""
    active = set(codes if isinstance(codes, (list, tuple, set)) else [codes])

    def st(names, base='#e5e0d5', stroke='#57534e', sw=0.8):
        hit = any(n in active for n in names)
        if hit:
            return 'fill="#f97316" stroke="#9a3412" stroke-width="1.6"'
        return 'fill="%s" stroke="%s" stroke-width="%.1f"' % (base, stroke, sw)

    return (
        '<svg viewBox="0 0 64 54" width="64" height="54" class="hm-loc-svg" aria-label="Położenie w garderobie">'
        '<rect x="1" y="1" width="62" height="52" rx="4" fill="#faf7f0" stroke="#d4cfc4" stroke-width="1"/>'
        # Lewa część: GL + L (widok z przodu/boku)
        '<rect x="4" y="10" width="16" height="9" %s/>'
        '<rect x="4" y="10" width="2.2" height="9" %s/>'
        '<rect x="4" y="10" width="16" height="1.8" %s/>'
        '<rect x="4" y="19" width="16" height="29" %s/>'
        '<rect x="4" y="19" width="2.2" height="29" %s/>'
        '<rect x="17.8" y="19" width="2.2" height="29" %s/>'
        '<rect x="6.5" y="34" width="11" height="4.5" rx="0.6" %s/>'
        # Prawa część: GN + N (na wprost)
        # GN
        '<rect x="25" y="10" width="34" height="9" %s/>'
        '<rect x="25" y="10" width="2.2" height="9" %s/>'
        '<rect x="56.8" y="10" width="2.2" height="9" %s/>'
        '<rect x="41" y="10" width="2" height="9" %s/>'
        '<rect x="25" y="10" width="34" height="1.8" %s/>'
        '<rect x="25" y="17.2" width="34" height="1.8" %s/>'
        # N
        '<rect x="25" y="19" width="34" height="29" %s/>'
        '<rect x="25" y="19" width="34" height="2.0" %s/>'
        '<rect x="25" y="19" width="2.2" height="29" %s/>'
        '<rect x="56.8" y="19" width="2.2" height="29" %s/>'
        '<rect x="41" y="19" width="2" height="29" %s/>'
        '<rect x="27.8" y="34" width="12.5" height="4.5" rx="0.6" %s/>'
        '<text x="12" y="8" text-anchor="middle" font-size="5.4" font-weight="800" fill="#57534e">L+GL</text>'
        '<text x="42" y="8" text-anchor="middle" font-size="5.4" font-weight="800" fill="#57534e">N+GN</text>'
        '<text x="12" y="45" text-anchor="middle" font-size="4.4" font-weight="800" fill="#475569">SZ2</text>'
        '<text x="34" y="45" text-anchor="middle" font-size="4.4" font-weight="800" fill="#475569">SZ1</text>'
        '</svg>'
    ) % (
        st(['GL', 'GLT'], base='#efeae0'),
        st(['GLB1']),
        st(['GLG']),
        st(['L', 'LT'], base='#efeae0'),
        st(['LB1']), st(['LB2']),
        st(['S2', 'S2B-1', 'S2B-2', 'S2D', 'S2C-1', 'S2C-2'], base='#ffffff'),
        st(['GNT'], base='#efeae0'),
        st(['GNB-1']), st(['GNB-2']), st(['GNP']),
        st(['GNG']), st(['GND']),
        st(['NT'], base='#efeae0'),
        st(['NW']),
        st(['NB-1']), st(['NB-2']), st(['NP']),
        st(['S1', 'S1B-1', 'S1B-2', 'S1D', 'S1C-1', 'S1C-2'], base='#ffffff'),
    )


def _gd_howto_box(title, body_html):
    return '<div class="hm-howto"><strong>%s:</strong> %s</div>' % (esc(title), body_html)


def _gd_pilot_world(p):
    for h in p['holes']:
        if h['kind'] == 'FACE' and h['d'] == 5 and h.get('pilot'):
            return _hole_world(p, h)
    return None


def _render_gd_compare_strip(otwory, f18, f16, model):
    """01B-0: Sylwetki wszystkich płyt garderoby (N, GN, L, GL, S1/S2) w JEDNEJ globalnej skali 1:1."""
    by_code = {p['code']: p for p in otwory}
    s = 0.16  # globalna skala px/mm dla całego paska porównawczego
    W, H = 1060, 795
    x_grid0 = 44.0

    out = [
        '<div class="hm-card hm-card-wide hm-ruler-card">',
        '<div class="hm-title"><span>01B-0. Sylwetki wszystkich płyt garderoby w JEDNEJ wspólnej skali 1:1</span><span class="hm-pill hm-pill-scale">1:1 • %.2f px/mm</span></div>' % s,
        '<div class="hm-sub">Zobacz od razu różnice szerokości i proporcji: <code>LB1/LB2 (698)</code> są o <code>127 mm</code> szersze od <code>NB-1/2 (571)</code>, <code>NP (553)</code> jest mniejsza od boków <code>N</code>, <code>S1D (492×490)</code> to prawie kwadrat (różnica 2 mm), a <code>NW/GND/GNG</code> to <strong>3 identyczne formatki 1086×571</strong>!</div>',
        '<div class="scroll-hint">← Przewiń w bok, aby zobaczyć wszystkie płyty →</div>',
        '<div class="svg-scroll">',
        '<svg viewBox="0 0 %d %d" class="hm-strip-svg" style="min-width:760px">' % (W, H),
    ]
    # Siatka co 250 mm
    for mm in range(0, 6501, 250):
        gx = x_grid0 + mm * s
        if gx > W - 12:
            break
        col = '#cbd5e1' if mm % 500 == 0 else '#e5e7eb'
        out.append('<line x1="%.1f" y1="36" x2="%.1f" y2="%d" stroke="%s" stroke-width="%.1f"/>' % (gx, gx, H - 14, col, 1.0 if mm % 500 == 0 else 0.6))

    # Pozioma podziałka milimetrowa 0 — 500 — 1000 — 1500 — 2000 mm
    out.append('<line x1="%.1f" y1="28" x2="%.1f" y2="28" stroke="#141413" stroke-width="1.4"/>' % (x_grid0, x_grid0 + 2000 * s))
    for mm in (0, 500, 1000, 1500, 2000):
        tx_p = x_grid0 + mm * s
        out.append('<line x1="%.1f" y1="21" x2="%.1f" y2="34" stroke="#141413" stroke-width="1.3"/>' % (tx_p, tx_p))
        lbl = '%d mm' % mm if mm == 2000 else '%d' % mm
        out.append('<text x="%.1f" y="17" text-anchor="middle" font-size="9.0" font-weight="800" fill="#141413">%s</text>' % (tx_p, lbl))
    out.append('<text x="%.1f" y="17" text-anchor="end" font-size="8.6" font-weight="800" fill="#475569">WSPÓLNA SKALA 1:1 (osie X i Y identyczne)</text>' % (W - 18))

    # Pionowa linijka 0..2000 mm obok rzędu wysokich płyt
    y1 = 408.0
    out.append('<line x1="30" y1="%.1f" x2="30" y2="%.1f" stroke="#141413" stroke-width="1.1"/>' % (y1 - 2000 * s, y1))
    for mm in (0, 500, 1000, 1500, 2000):
        ty_p = y1 - mm * s
        out.append('<line x1="25" y1="%.1f" x2="34" y2="%.1f" stroke="#141413" stroke-width="1.0"/>' % (ty_p, ty_p))
        out.append('<text x="23" y="%.1f" text-anchor="end" font-size="6.8" font-weight="800" fill="#475569">%d</text>' % (ty_p + 2.3, mm))

    def draw_sil(code, w_mm, h_mm, x_left, y_bot, fill, stroke, dash, abs_edges, lbl_dim, lbl_task, inner_fn=None, qty_txt='×1', txt_col=None):
        bw, bh = w_mm * s, h_mm * s
        y_top = y_bot - bh
        da = ' stroke-dasharray="%s"' % dash if dash else ''
        out.append(
            '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" data-board="%s" data-mm-w="%g" data-mm-h="%g" fill="%s" stroke="%s" stroke-width="1.9"%s/>'
            % (x_left, y_top, bw, bh, esc(code), w_mm, h_mm, fill, stroke, da)
        )
        for edge in abs_edges:
            if edge == 'bottom':
                out.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#ea580c" stroke-width="4.0"/>' % (x_left, y_bot, x_left + bw, y_bot))
            elif edge == 'top':
                out.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#ea580c" stroke-width="4.0"/>' % (x_left, y_top, x_left + bw, y_top))
            elif edge == 'left':
                out.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#ea580c" stroke-width="4.0"/>' % (x_left, y_top, x_left, y_bot))
            elif edge == 'right':
                out.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#ea580c" stroke-width="4.0"/>' % (x_left + bw, y_top, x_left + bw, y_bot))
        if inner_fn:
            out.append(inner_fn(x_left, y_top, bw, bh))
        cx = x_left + bw / 2.0
        out.append('<text x="%.1f" y="%.1f" text-anchor="middle" font-size="9.0" font-weight="900" fill="#141413">%s <tspan fill="#475569" font-size="7.8">%s</tspan></text>' % (cx, y_bot + 13, esc(code), esc(qty_txt)))
        out.append('<text x="%.1f" y="%.1f" text-anchor="middle" font-size="7.8" font-weight="700" fill="#334155">%s</text>' % (cx, y_bot + 24, esc(lbl_dim)))
        out.append('<text x="%.1f" y="%.1f" text-anchor="middle" font-size="7.4" font-weight="800" fill="%s">%s</text>' % (cx, y_bot + 35, txt_col or stroke, esc(lbl_task)))

    # Rząd 1: wysokie 18 mm
    out.append('<text x="48" y="54" font-size="8.8" font-weight="900" fill="#475569">RZĄD 1 — WYSOKIE PŁYTY 18 MM U702 (porównaj szerokość LB1/LB2 698 mm vs NB-1/NB-2 571 mm!)</text>')
    x_c = 52.0
    gap1 = 56.0
    draw_sil('NB-1', 571, 2120, x_c, y1, '#dcfce7', '#166534', '', ['right', 'bottom'], '571 × 2120', '21× Ø7 (4 rzędy)')
    x_c += 571 * s + gap1
    draw_sil('NP', 553, 2102, x_c, y1, '#dcfce7', '#166534', '', ['left', 'bottom'], '553 × 2102', '12× Ø7 (+6× pominąć)')
    x_c += 553 * s + gap1
    draw_sil('NB-2', 571, 2120, x_c, y1, '#dcfce7', '#166534', '', ['left', 'bottom'], '571 × 2120', '15× Ø7 (2 rzędy)')
    x_c += 571 * s + gap1
    draw_sil('NT', 1086, 1767, x_c, y1, '#dcfce7', '#166534', '', [], '1086 × 1767', '24× Ø7 (bez okl.)')
    x_c += 1086 * s + gap1
    def in_lb1(xl, yt, bw, bh):
        return '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="#fee2e2" stroke="#b91c1c" stroke-width="1.2" stroke-dasharray="3,2"/>' % (xl, yt + (2120 - 335) * s, 184 * s, 335 * s)
    draw_sil('LB1', 698, 2120, x_c, y1, '#fef2f2', '#b91c1c', '5,3', ['right', 'bottom'], '698 × 2120', '0× konf.! 184×335', in_lb1)
    x_c += 698 * s + gap1
    lb2_p = _gd_pilot_world(by_code['LB2'])
    def in_lb2(xl, yt, bw, bh):
        cx = xl + (lb2_p['x'] - 5) * s
        cy = yt + (2120 - lb2_p['y']) * s
        return (
            '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="#fee2e2" stroke="#b91c1c" stroke-width="1.2" stroke-dasharray="3,2"/>'
            '<circle cx="%.1f" cy="%.1f" r="%.2f" data-mm-r="33.5" fill="#e0f2fe" stroke="#0369a1" stroke-width="1.2" stroke-dasharray="2,1.5"/>'
        ) % (xl, yt + (2120 - 335) * s, 129 * s, 335 * s, cx, cy, 33.5 * s)
    draw_sil('LB2', 698, 2120, x_c, y1, '#fef2f2', '#b91c1c', '5,3', ['right', 'bottom'], '698 × 2120', '0× konf.! + Ø66–68', in_lb2)

    # Rząd 2: mniejsze 18 mm
    out.append('<text x="48" y="468" font-size="8.8" font-weight="900" fill="#475569">RZĄD 2 — MNIEJSZE PŁYTY 18 MM U702 (3 identyczne 1086×571 + GN + GLB1 Ø127)</text>')
    y2 = 576.0
    x_c = 52.0
    draw_sil('NW/GND/GNG', 1086, 571, x_c, y2, '#dcfce7', '#166534', '', ['bottom'], '1086 × 571 (1DL)', '3× 7× Ø7 (identyczne!)', qty_txt='×3')
    x_c += 1086 * s + 76.0
    draw_sil('GNT', 1086, 426, x_c, y2, '#dcfce7', '#166534', '', [], '1086 × 426', '2× Ø7 (bez okl.)')
    x_c += 1086 * s + 76.0
    draw_sil('GNB-1/2', 571, 462, x_c, y2, '#dcfce7', '#166534', '', ['right'], '571 × 462', '8× Ø7 + 4× Ø3', qty_txt='×2')
    x_c += 571 * s + 76.0
    glb1_p = _gd_pilot_world(by_code['GLB1'])
    def in_glb1(xl, yt, bw, bh):
        cx = xl + (glb1_p['x'] - 5) * s
        cy = yt + (2582 - glb1_p['y']) * s
        return '<circle cx="%.1f" cy="%.1f" r="%.2f" data-mm-r="63.5" fill="#e0f2fe" fill-opacity="0.9" stroke="#0369a1" stroke-width="1.4" stroke-dasharray="3,2"/>' % (cx, cy, 63.5 * s)
    draw_sil('GLB1', 698, 462, x_c, y2, '#e0f2fe', '#0369a1', '5,3', ['right'], '698 × 462', 'Ø127 • 0× konf.!', in_glb1)

    # Mini-legenda w prawym rogu rzędu 2
    lx, ly = 858.0, 476.0
    out.append('<rect x="%.1f" y="%.1f" width="186" height="106" rx="6" fill="#ffffff" stroke="#d4cfc4" stroke-width="1"/>' % (lx, ly))
    out.append('<text x="%.1f" y="%.1f" font-size="8.0" font-weight="900" fill="#141413">LEGENDA SYLWETEK</text>' % (lx + 10, ly + 16))
    leg_items = [
        ('#dcfce7', '#166534', '', 'Ø5 → Ø7 (+ fazownik 10,4)'),
        ('#e0f2fe', '#0369a1', '4,2', 'Ø127 / Ø66–68 (bez konf.)'),
        ('#fef3c7', '#b45309', '', '16 mm — tylko fazka 5×40'),
        ('#fef2f2', '#b91c1c', '4,2', 'STOP: 0× Ø7 (łączniki 1D.9)'),
        ('#ffedd5', '#ea580c', '', 'Krawędź z okleiną ABS'),
    ]
    for i, (fl, sk, da, txt) in enumerate(leg_items):
        yy = ly + 25 + i * 15.5
        if i == 4:
            out.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#ea580c" stroke-width="4.0"/>' % (lx + 10, yy + 5, lx + 26, yy + 5))
        else:
            dstr = ' stroke-dasharray="%s"' % da if da else ''
            out.append('<rect x="%.1f" y="%.1f" width="16" height="9" fill="%s" stroke="%s" stroke-width="1.5"%s/>' % (lx + 10, yy, fl, sk, dstr))
        out.append('<text x="%.1f" y="%.1f" font-size="7.4" font-weight="700" fill="#1f2937">%s</text>' % (lx + 32, yy + 7.8, esc(txt)))

    # Rząd 3: białe 16 mm (SZ1 i SZ2)
    out.append('<text x="48" y="636" font-size="8.8" font-weight="900" fill="#92400e">RZĄD 3 — BIAŁE SKRZYNKI 16 MM W960 (STOP: NIE Ø7 — wyłącznie fazownik pod konfirmat 5×40! Bez okleiny)</text>')
    y3 = 744.0
    x_c = 52.0
    gap3 = 58.0
    draw_sil('S1B', 490, 180, x_c, y3, '#ffffff', '#b45309', '', [], '490 × 180', '6× (5×40)', qty_txt='×2')
    x_c += 490 * s + gap3
    draw_sil('S1D', 492, 490, x_c, y3, '#ffffff', '#b45309', '', [], '492 × 490', '4× + 2× Ø6 (~kwadrat)')
    x_c += 492 * s + gap3
    draw_sil('S2B', 590, 180, x_c, y3, '#ffffff', '#b45309', '', [], '590 × 180', '6× (5×40)', qty_txt='×2')
    x_c += 590 * s + gap3
    draw_sil('S2D', 834, 590, x_c, y3, '#ffffff', '#b45309', '', [], '834 × 590', '6× + 2× Ø6 (tył)')
    x_c += 834 * s + gap3
    draw_sil('S1C', 492, 151, x_c, y3, '#ffffff', '#b45309', '', [], '492 × 151', 'krawędzie Ø4', qty_txt='×2')
    x_c += 492 * s + gap3
    draw_sil('S2C', 834, 151, x_c, y3, '#ffffff', '#b45309', '', [], '834 × 151', 'krawędzie Ø4', qty_txt='×2')

    out.append('</svg></div></div>')
    return '\n'.join(out)


def _render_gd_face_svg(
    p,
    side_filter,
    w_ax,
    h_ax,
    labels,
    scale,
    csv_map,
    flip_w=False,
    flip_h=False,
    box16=False,
    cap_partners=None,
    skip_partners=None,
    opp_markers=None,
    hook_edge=None,
    width=348,
    height=478,
    ml=76.0,
    mr=76.0,
    mt=46.0,
    mb=56.0,
    extra_note='',
):
    """Rysuje widok jednego lica formatki garderoby w ŚCISŁEJ skali izotropowej 1:1 (sx == sy == scale)."""
    x0, x1 = p['lo'][w_ax], p['hi'][w_ax]
    y0, y1 = p['lo'][h_ax], p['hi'][h_ax]
    dw = x1 - x0
    dh = y1 - y0
    s = float(scale)
    bw = dw * s
    bh = dh * s
    avail_w = width - ml - mr
    avail_h = height - mt - mb
    assert bw <= avail_w + 0.5 and bh <= avail_h + 0.5, 'Formatka %s nie mieści się w SVG (%g×%g > %g×%g)' % (p['code'], bw, bh, avail_w, avail_h)
    ox = ml + (avail_w - bw) / 2.0
    oy = mt + (avail_h - bh) / 2.0

    def tx(wx):
        frac = (wx - x0) / dw
        if flip_w:
            frac = 1.0 - frac
        return ox + frac * bw

    def ty(wy):
        frac = (wy - y0) / dh
        if flip_h:
            return oy + frac * bh
        return oy + (1.0 - frac) * bh

    band_map = _gd_band_edges(p['code'], csv_map)
    board_fill = '#ffffff' if box16 else '#e9e3d7'
    out = [
        '<svg viewBox="0 0 %d %d" class="hm-svg" data-scale="%.4f">' % (width, height, s),
        '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" data-board="%s" data-mm-w="%g" data-mm-h="%g" fill="%s" stroke="#141413" stroke-width="1.6"/>'
        % (ox, oy, bw, bh, esc(p['code']), dw, dh, board_fill),
    ]

    if band_map:
        out.append(_draw_abs_band_edges(w_ax, h_ax, band_map, ox, oy, bw, bh, flip_w=flip_w, flip_h=flip_h))
    else:
        no_band_y = oy - 31.0 if hook_edge else oy - 26.0
        out.append(
            '<text x="%.1f" y="%.1f" text-anchor="middle" font-size="6.8" font-weight="900" fill="#64748b">BEZ OKLEINY — 4 KRAWĘDZIE SUROWE</text>'
            % (ox + bw / 2.0, no_band_y)
        )

    lbl_l, lbl_r, lbl_t, lbl_b = labels
    lbl_t_y = oy - 20.5 if hook_edge else oy - 15.0
    out.append('<text x="%.1f" y="%.1f" text-anchor="middle" font-size="7.6" font-weight="800" fill="#374151">%s</text>' % (ox + bw / 2.0, lbl_t_y, esc(lbl_t)))
    out.append('<text x="%.1f" y="%.1f" text-anchor="middle" font-size="7.6" font-weight="800" fill="#374151">%s</text>' % (ox + bw / 2.0, oy + bh + 23.0, esc(lbl_b)))
    out.append('<text x="%.1f" y="%.1f" text-anchor="middle" font-size="7.2" font-weight="700" fill="#4b5563" transform="rotate(-90 %.1f %.1f)">%s</text>' % (ox - 54.0, oy + bh / 2.0, ox - 54.0, oy + bh / 2.0, esc(lbl_l)))
    out.append('<text x="%.1f" y="%.1f" text-anchor="middle" font-size="7.2" font-weight="700" fill="#4b5563" transform="rotate(90 %.1f %.1f)">%s</text>' % (ox + bw + 54.0, oy + bh / 2.0, ox + bw + 54.0, oy + bh / 2.0, esc(lbl_r)))

    # Linie wymiarowe gabarytu
    out.append(_draw_dim_line_h(ox, ox + bw, oy + bh + 13.0, '%s mm' % _fmt_mm(dw)))
    out.append(_draw_dim_line_v(oy, oy + bh, ox + bw + 38.0, '%s mm' % _fmt_mm(dh), side='right'))

    # Otwory krawędziowe (EDGE) z pełnym uwzględnieniem rh == False
    for h in p['holes']:
        if h['kind'] != 'EDGE':
            continue
        pos, n_ax, n_sign = _edge_hole_world(p, h)
        if n_ax not in (w_ax, h_ax):
            continue
        px1, py1 = tx(pos[w_ax]), ty(pos[h_ax])
        pos2 = dict(pos)
        pos2[n_ax] += n_sign * min(h['depth'], 35.0)
        px2, py2 = tx(pos2[w_ax]), ty(pos2[h_ax])
        out.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#15803d" stroke-width="1.5"/>' % (px1, py1, px2, py2))

    # Dodatkowe 2× Ø6×10 w tylnej krawędzi dna (S1D/S2D pod haki MOVENTO, 11 mm od boków)
    if hook_edge:
        h_ax_val, w_lo, w_hi = hook_edge  # (rear_world_coord, w_inner_lo, w_inner_hi)
        hy = ty(h_ax_val)
        for wx in (w_lo + 11.0, w_hi - 11.0):
            hx = tx(wx)
            out.append('<circle cx="%.1f" cy="%.1f" r="3.4" fill="#fee2e2" stroke="#b91c1c" stroke-width="1.3"/>' % (hx, hy))
            out.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#b91c1c" stroke-width="1.8"/>' % (hx, hy, hx, hy + 10.0 * s))
        out.append('<text x="%.1f" y="%.1f" text-anchor="middle" font-size="6.4" font-weight="900" fill="#b91c1c">2× Ø6×10 (11 mm od boków — haki MOVENTO)</text>' % (ox + bw / 2.0, hy - 9.0))

    # Orientacyjne otwory z przeciwnego lica (np. 4× Ø3×12 w GNB-1/2)
    if opp_markers:
        for h in p['holes']:
            if h['kind'] == 'FACE' and h['side'] != side_filter and opp_markers(h):
                pos = _hole_world(p, h)
                cx, cy = tx(pos[w_ax]), ty(pos[h_ax])
                out.append('<circle cx="%.1f" cy="%.1f" r="2.6" fill="#e2e8f0" stroke="#475569" stroke-width="1.0" stroke-dasharray="2,1.2"/>' % (cx, cy))

    # Otwory na rysowanym licu
    face_holes = [h for h in p['holes'] if h['kind'] == 'FACE' and h['side'] == side_filter]
    pilots = [h for h in face_holes if h['d'] == 3]
    no_holes = [h for h in face_holes if h['d'] == 5 and (h.get('pin') or h.get('pilot'))]
    skip_set = set(skip_partners or ())
    cand_ok = [h for h in face_holes if h['d'] == 5 and not h.get('pin') and not h.get('pilot')]
    skip_holes = [h for h in cand_ok if h.get('partner') in skip_set]
    ok_holes = [h for h in cand_ok if h.get('partner') not in skip_set]

    for h in pilots:
        pos = _hole_world(p, h)
        cx, cy = tx(pos[w_ax]), ty(pos[h_ax])
        out.append('<circle cx="%.1f" cy="%.1f" r="2.3" fill="#e5e7eb" stroke="#475569" stroke-width="1.0"/>' % (cx, cy))

    for h in no_holes + skip_holes:
        pos = _hole_world(p, h)
        cx, cy = tx(pos[w_ax]), ty(pos[h_ax])
        out.append('<circle cx="%.1f" cy="%.1f" r="3.8" fill="#fee2e2" stroke="#b91c1c" stroke-width="1.3"/>' % (cx, cy))
        out.append('<path d="M%.1f %.1f L%.1f %.1f M%.1f %.1f L%.1f %.1f" stroke="#b91c1c" stroke-width="1.1"/>' % (cx - 2.0, cy - 2.0, cx + 2.0, cy + 2.0, cx + 2.0, cy - 2.0, cx - 2.0, cy + 2.0))

    for h in ok_holes:
        pos = _hole_world(p, h)
        cx, cy = tx(pos[w_ax]), ty(pos[h_ax])
        if box16:
            out.append('<circle cx="%.1f" cy="%.1f" r="3.9" fill="#fef3c7" stroke="#b45309" stroke-width="1.4"/>' % (cx, cy))
            out.append('<path d="M%.1f %.1f L%.1f %.1f M%.1f %.1f L%.1f %.1f" stroke="#b45309" stroke-width="1.0"/>' % (cx - 1.8, cy - 1.8, cx + 1.8, cy + 1.8, cx + 1.8, cy - 1.8, cx - 1.8, cy + 1.8))
        else:
            is_cap = cap_partners and h['partner'] in cap_partners
            stroke = '#0369a1' if is_cap else '#14532d'
            fill = '#0284c7' if is_cap else '#16a34a'
            out.append('<circle cx="%.1f" cy="%.1f" r="4.0" fill="%s" stroke="%s" stroke-width="1.2"/>' % (cx, cy, fill, stroke))
            out.append('<circle cx="%.1f" cy="%.1f" r="1.4" fill="#f0fdf4"/>' % (cx, cy))

    # Antykolizyjne znaczniki współrzędnych mm na marginesach
    lbl_holes = ok_holes if ok_holes else skip_holes
    if lbl_holes:
        y_items = []
        x_items = []
        for h in lbl_holes:
            pos = _hole_world(p, h)
            y_mm = (y1 - pos[h_ax]) if flip_h else (pos[h_ax] - y0)
            x_mm = pos[w_ax] - x0
            y_items.append((y_mm, ty(pos[h_ax])))
            x_items.append((x_mm, tx(pos[w_ax])))
        y_dec = _decollide_labels(y_items, min_gap=13.0, lo_bound=oy + 4.0, hi_bound=oy + bh - 2.0)
        if len(y_dec) <= 10:
            for lbl_t, orig_y, plac_y in y_dec:
                out.append('<path d="M%.1f %.1f L%.1f %.1f L%.1f %.1f" fill="none" stroke="#94a3b8" stroke-width="0.7"/>' % (ox - 2.0, orig_y, ox - 8.0, orig_y, ox - 13.0, plac_y))
                out.append('<text x="%.1f" y="%.1f" text-anchor="end" font-size="6.6" font-weight="800" fill="#1e293b">%s</text>' % (ox - 15.0, plac_y + 2.2, esc(lbl_t)))
        x_dec = _decollide_labels(x_items, min_gap=20.0, lo_bound=ox - 26.0, hi_bound=ox + bw + 26.0)
        if len(x_dec) <= 6 and not hook_edge:
            for lbl_t, orig_x, plac_x in x_dec:
                out.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#94a3b8" stroke-width="0.7"/>' % (orig_x, oy - 1.5, plac_x, oy - 5.5))
                out.append('<text x="%.1f" y="%.1f" text-anchor="middle" font-size="6.3" font-weight="800" fill="#1e293b">%s</text>' % (plac_x, oy - 6.8, esc(lbl_t)))

    if box16:
        foot = 'STOP — NIE Ø7! Tylko fazownik 5×40: %d×' % len(ok_holes)
    else:
        parts = []
        if ok_holes:
            parts.append('TAK Ø5→Ø7: %d×' % len(ok_holes))
        if skip_holes:
            parts.append('POMINĄĆ (komandorki 1D.9): %d×' % len(skip_holes))
        if no_holes:
            parts.append('NIE ślepe Ø5: %d×' % len(no_holes))
        if pilots:
            parts.append('Ø3 piloty: %d×' % len(pilots))
        foot = ' • '.join(parts) if parts else 'Brak otworów'
    out.append('<text x="%.1f" y="%d" text-anchor="middle" font-size="7.3" font-weight="800" fill="#1f2937">%s</text>' % (width / 2.0, height - 15, esc(foot)))
    if extra_note:
        out.append('<text x="%.1f" y="%d" text-anchor="middle" font-size="6.7" font-weight="700" fill="#b91c1c">%s</text>' % (width / 2.0, height - 4, esc(extra_note)))
    out.append('</svg>')
    return '\n'.join(out)


def build_cutout_sheet_garderoba(otwory, f18, f16, model):
    """Rysunki wycięć ręcznych garderoby (Krok 01) generowane programowo w ŚCISŁEJ skali 1:1."""
    by_code = {p['code']: p for p in otwory}
    csv_map = _get_csv_map(f18, f16)

    s_lb_full = 0.125  # 2120 × 698 -> 87.3 × 265 px
    s_lb_zoom = 0.36   # dolny narożnik 400 × 460 mm -> 144 × 165.6 px
    s_glb = 0.36       # GLB1 698 × 462 -> 251.3 × 166.3 px
    s_s = 0.25         # wspólna skala S1D/S2D (S1D: 123×122.5 kwadrat, S2D: 208.5×147.5)

    def _lb_card(code, title, cut_w, cut_h, foot_txt, has_socket=False):
        p = by_code[code]
        dw, dh = p['SZ'], p['DL']  # 698 szer. (x), 2120 wys. (y)
        band_map = _gd_band_edges(code, csv_map)
        W, H = 430, 342
        fw, fh = dw * s_lb_full, dh * s_lb_full
        fx, fy = 28.0 + (110.0 - fw) / 2.0, 24.0 + (266.0 - fh) / 2.0
        # Zoom dolny lewy narożnik: x=5..405 (400 mm), y=0..460 (460 mm)
        zw_mm, zh_mm = 400.0, 460.0
        zw, zh = zw_mm * s_lb_zoom, zh_mm * s_lb_zoom
        zx, zy = 188.0 + (210.0 - zw) / 2.0, 42.0 + (186.0 - zh) / 2.0

        parts = [
            '<div class="ortho-card">',
            '<div class="ortho-title">%s</div>' % title,
            '<svg viewBox="0 0 %d %d" class="ortho-svg">' % (W, H),
            '<text x="%.1f" y="15" text-anchor="middle" font-size="7.4" font-weight="800" fill="#475569">CAŁA 1:1 (%.3f px/mm)</text>' % (fx + fw / 2.0, s_lb_full),
            '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" data-board="%s" data-mm-w="%g" data-mm-h="%g" fill="#e9e3d7" stroke="#141413" stroke-width="1.5"/>' % (fx, fy, fw, fh, esc(code), dw, dh),
            # Wycięcie narożnika na pełnej sylwetce
            '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="#fee2e2" fill-opacity="0.88" stroke="#b91c1c" stroke-width="1.3" stroke-dasharray="3,2"/>' % (fx, fy + fh - cut_h * s_lb_full, cut_w * s_lb_full, cut_h * s_lb_full),
            # Ramka zoomu
            '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="none" stroke="#0369a1" stroke-width="1.0" stroke-dasharray="3,2"/>' % (fx - 2, fy + fh - zh_mm * s_lb_full, zw_mm * s_lb_full + 2, zh_mm * s_lb_full + 2),
            # Okleina: przód (prawa) + dół (od końca wycięcia do przodu!)
            '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#ea580c" stroke-width="4.0"/>' % (fx + fw, fy, fx + fw, fy + fh),
            '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#ea580c" stroke-width="4.0"/>' % (fx + cut_w * s_lb_full, fy + fh, fx + fw, fy + fh),
            _draw_dim_line_h(fx, fx + fw, fy + fh + 14.0, '%g' % dw),
            _draw_dim_line_v(fy, fy + fh, fx - 10.0, '%g' % dh, side='left'),
            # Zoom dolnego narożnika (1:1!)
            '<text x="%.1f" y="15" text-anchor="middle" font-size="7.4" font-weight="800" fill="#0369a1">DOLNY NAROŻNIK 1:1 (%.2f px/mm)</text>' % (zx + zw / 2.0, s_lb_zoom),
            '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" data-board="%s-ZOOM" data-mm-w="%g" data-mm-h="%g" fill="#e9e3d7" stroke="#141413" stroke-width="1.6"/>' % (zx, zy, zw, zh, esc(code), zw_mm, zh_mm),
            '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="#fee2e2" fill-opacity="0.88" stroke="#b91c1c" stroke-width="1.6" stroke-dasharray="4,2"/>' % (zx, zy + zh - cut_h * s_lb_zoom, cut_w * s_lb_zoom, cut_h * s_lb_zoom),
            # Okleina dolna na fragmencie od cut_w do zw_mm
            '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#ea580c" stroke-width="4.5"/>' % (zx + cut_w * s_lb_zoom, zy + zh, zx + zw, zy + zh),
            '<text x="%.1f" y="%.1f" text-anchor="middle" font-size="6.0" font-weight="900" fill="#991b1b" stroke="#fee2e2" stroke-width="2.0" paint-order="stroke">%g×%g</text>' % (zx + cut_w * s_lb_zoom / 2.0, zy + zh - cut_h * s_lb_zoom / 2.0 + 2.2, cut_w, cut_h),
            _draw_dim_line_h(zx, zx + cut_w * s_lb_zoom, zy + zh - cut_h * s_lb_zoom - 8.0, '%g' % cut_w, '#b91c1c'),
            _draw_dim_line_v(zy + zh - cut_h * s_lb_zoom, zy + zh, zx - 10.0, '%g' % cut_h, '#b91c1c', side='left'),
            _draw_dim_line_h(zx, zx + zw, zy + zh + 13.0, 'wycinek 400 mm (z 698)'),
            '<text x="%.1f" y="%.1f" text-anchor="middle" font-size="6.8" font-weight="800" fill="#9a3412">DÓŁ: ABS (od %g do 698 mm)</text>' % (zx + zw / 2.0, zy + zh + 25.5, cut_w),
        ]
        if has_socket:
            lb2_p = _gd_pilot_world(p)
            scx_f = fx + (lb2_p['x'] - 5.0) * s_lb_full
            scy_f = fy + fh - lb2_p['y'] * s_lb_full
            scx_z = zx + (lb2_p['x'] - 5.0) * s_lb_zoom
            scy_z = zy + zh - lb2_p['y'] * s_lb_zoom
            r_f = 33.5 * s_lb_full
            r_z = 33.5 * s_lb_zoom
            parts.extend([
                '<circle cx="%.1f" cy="%.1f" r="%.2f" data-mm-r="33.5" fill="#e0f2fe" stroke="#0369a1" stroke-width="1.2" stroke-dasharray="2.5,1.5"/>' % (scx_f, scy_f, r_f),
                '<circle cx="%.1f" cy="%.1f" r="%.2f" data-mm-r="33.5" fill="#e0f2fe" fill-opacity="0.9" stroke="#0369a1" stroke-width="1.6" stroke-dasharray="3,2"/>' % (scx_z, scy_z, r_z),
                '<circle cx="%.1f" cy="%.1f" r="2.2" fill="#0369a1"/>' % (scx_z, scy_z),
                '<text x="%.1f" y="%.1f" text-anchor="middle" font-size="7.4" font-weight="900" fill="#0369a1" stroke="#e9e3d7" stroke-width="2.4" paint-order="stroke">Ø66–68</text>' % (scx_z + 20, scy_z - r_z - 12),
                '<text x="%.1f" y="%.1f" text-anchor="middle" font-size="6.1" font-weight="800" fill="#b45309" stroke="#e9e3d7" stroke-width="2.4" paint-order="stroke">PO PRZYMIARCE!</text>' % (scx_z + 20, scy_z - r_z - 3),
                _draw_dim_line_h(zx, scx_z, scy_z + r_z + 13.0, '205', '#0369a1'),
            ])
        parts.append('<text x="215" y="%d" text-anchor="middle" font-size="7.8" font-weight="800" fill="#1e293b">%s</text>' % (H - 18, esc(foot_txt[0])))
        parts.append('<text x="215" y="%d" text-anchor="middle" font-size="7.3" font-weight="700" fill="#b91c1c">%s</text>' % (H - 6, esc(foot_txt[1])))
        parts.append('</svg></div>')
        return '\n'.join(parts)

    # GLB1 Ø127 (698 × 462 mm, 1:1 s=0.36)
    glb1 = by_code['GLB1']
    glb1_p = _gd_pilot_world(glb1)
    gw, gh = glb1['DL'] * s_glb, glb1['SZ'] * s_glb
    g_cx = 46.0 + (glb1_p['x'] - glb1['lo']['x']) * s_glb
    g_cy = 42.0 + (glb1['hi']['y'] - glb1_p['y']) * s_glb
    g_r = 63.5 * s_glb

    # S1D (492×490) i S2D (834×590) w jednej wspólnej skali s_s = 0.25 + schemat krawędzi 16 mm
    s1d = by_code['S1D']
    s2d = by_code['S2D']
    s1w, s1h = s1d['DL'] * s_s, s1d['SZ'] * s_s
    s2w, s2h = s2d['DL'] * s_s, s2d['SZ'] * s_s

    return '\n'.join([
        '<div class="ortho-grid">',
        _lb_card('LB1', 'LB1 (2120 × 698) — WYCIĘCIE 184 × 335', 184, 335,
                 ('Gzyms + rura (GR4=55) • 2 okleiny ABS: przód (698) + dół (od 184)', '0× konfirmatów! Wyrzynarka + brzeszczot Bosch'), False),
        _lb_card('LB2', 'LB2 (2120 × 698) — 129 × 335 + Ø66–68 (PO PRZYMIARCE!)', 129, 335,
                 ('Pilot CNC: E1=210 od ściany (205 od krawędzi), E2=195 od dołu', 'NIE wycinać Ø66–68 przed przymiarką nad puszką (Krok 05)!'), True),
        '''
        <div class="ortho-card ortho-card-wide">
          <div class="ortho-title">GLB1 (698 × 462 mm) — OTWÓR Ø127 MM (WENTYLACJA, SKALA 1:1 = %.2f px/mm)</div>
          <svg viewBox="0 0 760 246" class="ortho-svg">
            <text x="172" y="18" text-anchor="middle" font-size="8.0" font-weight="800" fill="#475569">WIDOK +Z (OD WNĘTRZA GL) • 1:1</text>
            <rect x="46" y="42" width="%.1f" height="%.1f" data-board="GLB1" data-mm-w="698" data-mm-h="462" fill="#e9e3d7" stroke="#141413" stroke-width="1.6"/>
            <line x1="%.1f" y1="42" x2="%.1f" y2="%.1f" stroke="#ea580c" stroke-width="4.5"/>
            <circle cx="%.1f" cy="%.1f" r="%.2f" data-mm-r="63.5" fill="#e0f2fe" fill-opacity="0.88" stroke="#0369a1" stroke-width="1.8" stroke-dasharray="4,2"/>
            <circle cx="%.1f" cy="%.1f" r="2.8" fill="#0369a1"/>
            <text x="%.1f" y="%.1f" text-anchor="middle" font-size="9.5" font-weight="900" fill="#075985">Ø127</text>
            <text x="%.1f" y="%.1f" text-anchor="middle" font-size="6.8" font-weight="800" fill="#0369a1">⊕ 312; 295</text>
            %s
            %s
            %s
            %s
            <text x="%.1f" y="236" text-anchor="middle" font-size="7.4" font-weight="800" fill="#9a3412">PRZÓD Z OKLEINĄ ABS (X=703)</text>
            <rect x="348" y="34" width="388" height="184" rx="8" fill="#fef2f2" stroke="#b91c1c" stroke-width="1.6"/>
            <text x="542" y="58" text-anchor="middle" font-size="10.5" font-weight="900" fill="#b91c1c">STOP: TRZPIEŃ HEX 11 MM — SDS+ BEZ UDARU!</text>
            <text x="366" y="84" font-size="9.0" font-weight="700" fill="#141413">• Futerko wkrętarki = 10 mm → HEX 11 mm NIE WEJDZIE!</text>
            <text x="366" y="106" font-size="9.2" font-weight="900" fill="#166534">• Młotowiertarka SDS+ 13 mm: OBOWIĄZKOWO BEZ UDARU!</text>
            <text x="366" y="128" font-size="9.0" font-weight="700" fill="#141413">• Wiercić z obu stron (płyta podparta), środek CNC Ø5×5:</text>
            <text x="378" y="146" font-size="8.6" font-weight="800" fill="#0369a1">312 mm od ściany lewej (X=317) • 295 mm od dołu (Y=2415)</text>
            <text x="366" y="170" font-size="8.8" font-weight="700" fill="#141413">• Przewód wentylacyjny dociąć na 573 mm od tyłu</text>
            <text x="378" y="186" font-size="8.4" fill="#475569">(3 mm przed GLB1; 0× konfirmatów — łączniki 1D.9!)</text>
            <text x="366" y="206" font-size="8.4" font-weight="800" fill="#b45309">Otwornica BiM Ø127 (S.3) • Tuleja spiro Ø125 (60–80 mm)</text>
          </svg>
        </div>
        ''' % (
            s_glb, gw, gh, 46.0 + gw, 46.0 + gw, 42.0 + gh,
            g_cx, g_cy, g_r, g_cx, g_cy, g_cx, g_cy - 6.0, g_cx, g_cy + g_r + 11.0,
            _draw_dim_line_h(46.0, g_cx, 32.0, '312', '#0369a1'),
            _draw_dim_line_v(g_cy, 42.0 + gh, 36.0, '295', '#0369a1', side='left'),
            _draw_dim_line_h(46.0, 46.0 + gw, 42.0 + gh + 14.0, '698 mm'),
            _draw_dim_line_v(42.0, 42.0 + gh, 46.0 + gw + 14.0, '462 mm', side='right'),
            46.0 + gw,
        ),
        '''
        <div class="ortho-card ortho-card-wide">
          <div class="ortho-title">S1D (492 × 490) i S2D (834 × 590) — BIAŁE DNA 16 MM W960 (SKALA 1:1 = %.2f px/mm) + TYLNA KRAWĘDŹ MOVENTO</div>
          <svg viewBox="0 0 760 226" class="ortho-svg">
            <text x="%.1f" y="13" text-anchor="middle" font-size="8.0" font-weight="800" fill="#b45309">S1D: 492 × 490 (prawie kwadrat,</text>
            <text x="%.1f" y="22.5" text-anchor="middle" font-size="6.8" font-weight="700" fill="#b45309">różnica 2 mm)</text>
            <rect x="34" y="42" width="%.1f" height="%.1f" data-board="S1D" data-mm-w="492" data-mm-h="490" fill="#ffffff" stroke="#b45309" stroke-width="1.8"/>
            <circle cx="%.1f" cy="42" r="3.4" fill="#fee2e2" stroke="#b91c1c" stroke-width="1.2"/>
            <circle cx="%.1f" cy="42" r="3.4" fill="#fee2e2" stroke="#b91c1c" stroke-width="1.2"/>
            <text x="%.1f" y="34" text-anchor="middle" font-size="6.4" font-weight="800" fill="#b91c1c">TYŁ: 2× Ø6×10 (11 mm)</text>
            <text x="%.1f" y="%.1f" text-anchor="middle" font-size="7.4" font-weight="800" fill="#475569">492 × 490 mm</text>
            <text x="%.1f" y="%.1f" text-anchor="middle" font-size="6.6" font-weight="700" fill="#64748b">BEZ OKLEINY</text>

            <text x="%.1f" y="18" text-anchor="middle" font-size="8.0" font-weight="800" fill="#b45309">S2D: 834 × 590 (PROSTOKĄT — NL=600)</text>
            <rect x="196" y="42" width="%.1f" height="%.1f" data-board="S2D" data-mm-w="834" data-mm-h="590" fill="#ffffff" stroke="#b45309" stroke-width="1.8"/>
            <circle cx="%.1f" cy="42" r="3.4" fill="#fee2e2" stroke="#b91c1c" stroke-width="1.2"/>
            <circle cx="%.1f" cy="42" r="3.4" fill="#fee2e2" stroke="#b91c1c" stroke-width="1.2"/>
            <text x="%.1f" y="34" text-anchor="middle" font-size="6.4" font-weight="800" fill="#b91c1c">TYŁ: 2× Ø6×10 (11 mm od boków)</text>
            <text x="%.1f" y="%.1f" text-anchor="middle" font-size="7.4" font-weight="800" fill="#475569">834 × 590 mm</text>
            <text x="%.1f" y="%.1f" text-anchor="middle" font-size="6.6" font-weight="700" fill="#64748b">BEZ OKLEINY</text>

            <!-- Powiększony schemat tylnej krawędzi 16 mm (NIE w skali 1:1) -->
            <rect x="436" y="28" width="308" height="176" rx="8" fill="#fffdf7" stroke="#d4cfc4" stroke-width="1.4"/>
            <text x="590" y="46" text-anchor="middle" font-size="8.5" font-weight="900" fill="#141413">TYLNA KRAWĘDŹ 16 MM — POWIĘKSZENIE (NIE 1:1)</text>
            <rect x="458" y="64" width="264" height="48" fill="#ffffff" stroke="#141413" stroke-width="1.7"/>
            <circle cx="486" cy="91" r="9.5" fill="#fee2e2" stroke="#b91c1c" stroke-width="1.8"/>
            <circle cx="694" cy="91" r="9.5" fill="#fee2e2" stroke="#b91c1c" stroke-width="1.8"/>
            <text x="590" y="88" text-anchor="middle" font-size="8.0" font-weight="800" fill="#475569">KRAWĘDŹ DNA 16 MM</text>
            <text x="590" y="101" text-anchor="middle" font-size="6.8" font-weight="700" fill="#b91c1c">2× Ø6 × 10 mm (haki MOVENTO)</text>
            <line x1="458" y1="57" x2="486" y2="57" stroke="#b91c1c" stroke-width="1.2"/>
            <text x="472" y="54" text-anchor="middle" font-size="7.2" font-weight="800" fill="#b91c1c">11 mm</text>
            <line x1="694" y1="57" x2="722" y2="57" stroke="#b91c1c" stroke-width="1.2"/>
            <text x="708" y="54" text-anchor="middle" font-size="7.2" font-weight="800" fill="#b91c1c">11 mm</text>
            <text x="452" y="99" text-anchor="end" font-size="6.4" font-weight="800" fill="#166534">7</text>
            <text x="590" y="132" text-anchor="middle" font-size="8.2" font-weight="800" fill="#b91c1c">7 mm nad spodem dna • 11 mm od wewnętrznego lica boku</text>
            <text x="590" y="148" text-anchor="middle" font-size="7.6" font-weight="700" fill="#141413">(20 mm nad dołem boków S1B / S2B — bez podcięć tyłu!)</text>
            <text x="590" y="166" text-anchor="middle" font-size="7.6" font-weight="800" fill="#166534">Wzornik 3D: Blum T65.1000.02</text>
            <text x="590" y="186" text-anchor="middle" font-size="7.6" font-weight="800" fill="#b45309">STOP: NIE wiercić Ø7! Tylko fazka pod konfirmat 5×40 (5.15)</text>
          </svg>
        </div>
        ''' % (
            s_s,
            34.0 + s1w / 2.0, 34.0 + s1w / 2.0, s1w, s1h,
            34.0 + 11.0 * s_s, 34.0 + s1w - 11.0 * s_s, 34.0 + s1w / 2.0,
            34.0 + s1w / 2.0, 42.0 + s1h + 14.0, 34.0 + s1w / 2.0, 42.0 + s1h + 25.0,
            196.0 + s2w / 2.0, s2w, s2h,
            196.0 + 11.0 * s_s, 196.0 + s2w - 11.0 * s_s, 196.0 + s2w / 2.0,
            196.0 + s2w / 2.0, 42.0 + s2h + 14.0, 196.0 + s2w / 2.0, 42.0 + s2h + 25.0,
        ),
        '</div>',
    ])


def build_widening_map_html(otwory, f18, f16, model):
    _verify_all_holes(otwory)
    by_code = {p['code']: p for p in otwory}
    csv_map = _get_csv_map(f18, f16)
    n_codes = ('NB-1', 'NB-2', 'NP', 'NT', 'NW')
    gn_codes = ('GNB-1', 'GNB-2', 'GND', 'GNG', 'GNT')
    s_codes = ('S1B-1', 'S1B-2', 'S1D', 'S2B-1', 'S2B-2', 'S2D')

    def cnt_thru(code):
        return sum(1 for h in by_code[code]['holes'] if h['kind'] == 'FACE' and h['d'] == 5 and not h.get('pin') and not h.get('pilot'))

    tot_n = sum(cnt_thru(c) for c in n_codes)
    tot_gn = sum(cnt_thru(c) for c in gn_codes)
    tot_s = sum(cnt_thru(c) for c in s_codes)
    assert (tot_n, tot_gn, tot_s) == (85, 32, 34), (tot_n, tot_gn, tot_s)

    # Wspólne ścisłe skale 1:1 w obrębie grup
    s_n_tall = 0.175  # NB-1/NB-2 (371 px wys.), NP (368 px), NT (309×190 px)
    s_gn = 0.22       # NW, GND, GNG (239×126 px), GNT (239×94 px), GNB-1/2 (126×102 px)
    s_box16 = 0.25    # S1B-1 (123×45), S1D (123×122.5), S2B-1 (148×45), S2D (209×148)

    # Weryfikacja identyczności otworów NW / GND / GNG
    nw_u = sorted({round(h['u']) for h in by_code['NW']['holes'] if h['kind'] == 'FACE'})
    assert nw_u == [50, 379, 543, 707, 1036], nw_u
    assert nw_u == sorted({round(h['u']) for h in by_code['GND']['holes'] if h['kind'] == 'FACE'})
    assert nw_u == sorted({round(h['u']) for h in by_code['GNG']['holes'] if h['kind'] == 'FACE'})

    return '''
    <section id="otwory-powiekszenie" class="inv-section">
      <div class="inv-head">
        <h2>01B. Mapa otworów do powiększenia (Ø5 → Ø7 + fazownik) i lista „NIE RUSZAĆ”</h2>
        <span class="badge">111× Ø5→Ø7 (N + GN) • 6× NP→NS-4/5 POMINĄĆ • 34× Ø5 w 16 mm (NIE Ø7!)</span>
      </div>
      <div class="taknie-grid" style="margin-top:8px">
        <div class="tak-box">
          <div class="tn-badge tak-badge">TAK &#10003; — POWIĘKSZYĆ (111 OTWORÓW)</div>
          <p><strong>Wyłącznie 10 kaszmirowych formatek 18 mm z korpusów <code>N</code> (79×) i <code>GN</code> (32×):</strong> przewierć przelotowe <code>Ø5</code> na wylot wiertłem <code>Maro 7 × 50</code> (<code>6.5a</code>) i sfazuj ok. <strong><code>0,5 mm</code></strong> fazownikiem <code>10,4 mm</code> (<code>6.5b</code>) po stronie zielonych/niebieskich kółek (w <code>NP</code> tylko <code>12×</code> od prawego lica <code>+X</code>!).</p>
        </div>
        <div class="nie-box">
          <div class="tn-badge nie-badge">NIE &#10007; — NIE WIERCIĆ Ø7!</div>
          <p><strong><code>6×</code> w lewym licu <code>-X</code> przegrody <code>NP</code> (<code>NS-4/5</code>):</strong> zasłonięte przez <code>NS-1/2</code> — pominąć (pod półki idą komandorki <code>1D.9</code> od spodu!). <strong>Białe skrzynki <code>16 mm W960</code> (<code>S1/S2</code>, 34× Ø5):</strong> NIE poszerzać! To konfirmaty <strong><code>5 × 40</code> (<code>5.15</code>)</strong> — tylko lekko sfazować gniazdo pod łeb. NIE ruszać też <code>Ø5×5</code> w <code>LB2</code>/<code>GLB1</code>, pilotów <code>Ø3×12</code> w <code>GNB-1/2</code> ani <strong><code>Ø4</code> w krawędziach</strong>!</p>
        </div>
      </div>
      <div class="hm-legend">
        <span class="hm-lg-item"><span class="hm-dot hm-dot-ok"></span><strong>POSZERZYĆ Ø5 → Ø7 na wylot + fazownik na TYM licu</strong></span>
        <span class="hm-lg-item"><span class="hm-dot" style="background:#0284c7;border:2px solid #0369a1"></span><strong>POSZERZYĆ Ø5 → Ø7</strong> (6 widocznych łbów w <code>NP</code> → zaślepki <code>U702</code>!)</span>
        <span class="hm-lg-item"><span class="hm-dot hm-dot-no">×</span><strong>POMINĄĆ (6× w <code>NP</code> <code>-X</code> dla <code>NS-4/5</code> → komandorki <code>1D.9</code>)</strong></span>
        <span class="hm-lg-item"><span class="hm-dot hm-dot-box16"></span><strong>Białe 16 mm (5×40): NIE Ø7 — tylko sfazować!</strong></span>
        <span class="hm-lg-item"><span class="hm-dot hm-dot-pilot"></span>NIE RUSZAĆ (piloty Ø3×12 pod prowadniki)</span>
        <span class="hm-lg-item"><span class="hm-bar-abs"></span>Okleina ABS</span>
      </div>
      %s
      <div class="scroll-hint">← Przewiń tabelę w bok, aby zobaczyć wszystkie kolumny →</div>
      <div class="table-wrap">
        <table class="inv-table">
          <thead>
            <tr><th>KORPUS / FORMATKA</th><th>Ø5 → Ø7</th><th>PO KTÓREJ STRONIE FAZOWNIK 10,4 MM</th><th>UWAGI / NIE RUSZAĆ</th></tr>
          </thead>
          <tbody>
            <tr><td><strong><code>N</code> — <code>NB-1</code></strong> (2120×571)</td><td><strong>21×</strong></td><td><strong>Od zewnątrz / pionu (-X)</strong>: 6× tył (<code>NT</code>), 3× góra (<code>NW</code>), 3× <code>NK</code>, 9× półki <code>NS-1/2/3</code></td><td>2 okleiny ABS (dół <code>571</code> + przód <code>2120</code>)</td></tr>
            <tr><td><strong><code>N</code> — <code>NB-2</code></strong> (2120×571)</td><td><strong>15×</strong></td><td><strong>Od zewnątrz / prawej ściany (+X)</strong>: 6× tył (<code>NT</code>), 3× góra (<code>NW</code>), 6× półki <code>NS-4/5</code></td><td>2 okleiny ABS (dół <code>571</code> + przód <code>2120</code>)</td></tr>
            <tr><td><strong><code>N</code> — <code>NP</code></strong> (2102×553)</td><td><strong>12×</strong> <em>(+6× pominąć)</em></td><td><strong>Prawa (+X, w stronę F2):</strong> 12× (<code>NS-1/2/3</code> + <code>NK</code>) • <strong>Lewa (-X, <code>NS-4/5</code>):</strong> <strong>POMINĄĆ</strong> (zasłonięte przez <code>NS-1/2</code>!)</td><td><code>6×</code> <code>NS-1/2</code> <strong>zlicować na <code>-0,5 mm</code></strong> pod krawędź <code>NS-4/5</code> • <code>6×</code> <code>NS-3/NK</code> → zaślepki <code>1D.6</code> • pod <code>NS-4/5</code> idą komandorki <code>1D.9</code>!</td></tr>
            <tr><td><strong><code>N</code> — <code>NT</code></strong> (1767×1086)</td><td><strong>24×</strong></td><td><strong>Od zewnątrz / ściany tylnej (-Z)</strong>: 6× <code>NP</code> + 18× półki (<code>NS-1..5</code>, <code>NK</code>)</td><td><strong>BEZ okleiny</strong>; podkładki 5 mm</td></tr>
            <tr><td><strong><code>N</code> — <code>NW</code></strong> (1086×571)</td><td><strong>7×</strong></td><td><strong>Od góry (+Y)</strong>: 3× <code>NP</code> + 4× <code>NT</code> (9 mm od tyłu)</td><td><strong>3 identyczne formatki</strong> z <code>GND</code> i <code>GNG</code>!</td></tr>
            <tr><td><strong><code>GN</code> — <code>GNB-1</code></strong> (571×462)</td><td><strong>8×</strong></td><td><strong>Od zewnątrz / pionu (-X)</strong>: 3× <code>GND</code>, 3× <code>GNG</code>, 2× <code>GNT</code></td><td>Od środka 4× piloty <strong><code>Ø3×12</code></strong> (do stołu!)</td></tr>
            <tr><td><strong><code>GN</code> — <code>GNB-2</code></strong> (571×462)</td><td><strong>8×</strong></td><td><strong>Od zewnątrz / prawej ściany (+X)</strong>: 3× <code>GND</code>, 3× <code>GNG</code>, 2× <code>GNT</code></td><td>Od środka 4× piloty <strong><code>Ø3×12</code></strong> (do stołu!)</td></tr>
            <tr><td><strong><code>GN</code> — <code>GND</code></strong> (1086×571)</td><td><strong>7×</strong></td><td><strong>Od dołu (-Y)</strong>: 3× <code>GNP</code> + 4× <code>GNT</code></td><td>Zlicować łby (leży na <code>NW</code>!) • identyczna z <code>NW</code>/<code>GNG</code></td></tr>
            <tr><td><strong><code>GN</code> — <code>GNG</code></strong> (1086×571)</td><td><strong>7×</strong></td><td><strong>Od góry (+Y)</strong>: 3× <code>GNP</code> + 4× <code>GNT</code></td><td>Luz pod sufitem 4 mm • identyczna z <code>NW</code>/<code>GND</code></td></tr>
            <tr><td><strong><code>GN</code> — <code>GNT</code></strong> (1086×426)</td><td><strong>2×</strong></td><td><strong>Od zewnątrz / ściany tylnej (-Z)</strong>: 2× <code>GNP</code></td><td><strong>BEZ okleiny</strong>; środek płyty (<code>x = 543 mm</code>)</td></tr>
            <tr style="background:#fef2f2"><td><strong><code>S1B-1/2, S1D, S2B-1/2, S2D</code></strong> (16 mm)</td><td><strong>0× Ø7!</strong></td><td>Tylko lekkie sfazowanie gniazda pod łeb <strong><code>5×40</code> (<code>5.15</code>)</strong>!</td><td><strong>34× Ø5 zostaje Ø5!</strong> NIE wiercić Ø7 (konfirmat wpadnie luźno!) + <code>2× Ø6×10</code> tył dna!</td></tr>
            <tr><td><strong><code>L</code>, <code>GL</code>, <code>NO-1/2</code>, <code>F1–F4</code>, półki</strong></td><td><strong>0× Ø7</strong></td><td>— (składane na łącznikach <code>1D.9</code>, bez konfirmatów)</td><td><strong><code>LB2</code>:</strong> 1× <code>Ø5×5</code> środek <code>Ø66–68</code>; <strong><code>GLB1</code>:</strong> 1× <code>Ø5×5</code> środek <code>Ø127</code>; wszystkie krawędzie <code>Ø4</code> zostawić!</td></tr>
          </tbody>
        </table>
      </div>
      <div class="hm-grid">
        <div class="hm-card">
          <div class="hm-head-row">
            %s
            <div style="flex:1;min-width:0">
              <div class="hm-title"><span><code>NB-1</code> (2120 × 571 mm)</span><span class="hm-pill hm-pill-ok">21× Ø5→Ø7</span></div>
              <div class="hm-sub">Skala 1:1 (%.3f px/mm). 6× tył (<code>NT</code>), 3× góra (<code>NW</code>), 12× półki (<code>NS-1/2/3</code>, <code>NK</code>).</div>
            </div>
          </div>
          %s
          <div class="hm-face-lbl">Strona zewnętrzna / pion (-X) — 1) Wiertło Ø7 na wylot + 2) Fazownik 10,4 mm NA TYM LICU (21×)</div>
          %s
        </div>
        <div class="hm-card">
          <div class="hm-head-row">
            %s
            <div style="flex:1;min-width:0">
              <div class="hm-title"><span><code>NB-2</code> (2120 × 571 mm)</span><span class="hm-pill hm-pill-ok">15× Ø5→Ø7</span></div>
              <div class="hm-sub">Skala 1:1 (%.3f px/mm). 6× tył (<code>NT</code>), 3× góra (<code>NW</code>), 6× półki (<code>NS-4/5</code>).</div>
            </div>
          </div>
          %s
          <div class="hm-face-lbl">Strona zewnętrzna / ściana prawa (+X) — 1) Wiertło Ø7 na wylot + 2) Fazownik 10,4 mm NA TYM LICU (15×)</div>
          %s
        </div>
        <div class="hm-card hm-card-wide">
          <div class="hm-head-row">
            %s
            <div style="flex:1;min-width:0">
              <div class="hm-title"><span><code>NP</code> (2102 × 553 mm) — TYLKO PRAWA STRONA! (skala 1:1 = %.3f px/mm)</span><span class="hm-pill hm-pill-ok">12× Ø5→Ø7 • 6× POMINĄĆ</span></div>
              <div class="hm-sub"><strong>Prawa (+X):</strong> <code>6×</code> niebieskie (<code>NS-3/NK</code>) → zaślepki <code>1D.6</code>; <code>6×</code> zielone (<code>NS-1/2</code>) → dobrze sfazować i <strong>zlicować na <code>-0,5 mm</code></strong> pod krawędź <code>NS-4/5</code>! <strong>Lewa (-X, <code>NS-4/5</code>):</strong> <code>6×</code> przesunięte o <code>+25 mm</code> — <strong>POMINĄĆ (NIE wiercić <code>Ø7</code></strong>; jeśli już rozwiercone — nic nie szkodzi, zakryją je krawędzie obu półek).</div>
            </div>
          </div>
          %s
          <div class="hm-subgrid">
            <div><div class="hm-face-lbl">Strona prawa (+X, w stronę F2) — 1) Ø7 na wylot + 2) Fazownik 10,4 mm (12×; dolne 6× ZLICOWAĆ!)</div>%s</div>
            <div><div class="hm-face-lbl">Strona lewa (-X, w stronę SZ1) — POMINĄĆ 6× (zasłonięte przez NS-1/2 → komandorki 1D.9)</div>%s</div>
          </div>
        </div>
        <div class="hm-card">
          <div class="hm-head-row">
            %s
            <div style="flex:1;min-width:0">
              <div class="hm-title"><span><code>NT</code> (1767 × 1086 mm)</span><span class="hm-pill hm-pill-ok">24× Ø5→Ø7</span></div>
              <div class="hm-sub">Skala 1:1 (%.3f px/mm). Pionowy rząd 6× w <code>NP</code> + poziome rzędy w półki. <strong>BEZ okleiny!</strong></div>
            </div>
          </div>
          %s
          <div class="hm-face-lbl">Strona od ściany tylnej (-Z) — 1) Wiertło Ø7 na wylot + 2) Fazownik 10,4 mm NA TYM LICU (24×)</div>
          %s
        </div>
        <div class="hm-card">
          <div class="hm-head-row">
            %s
            <div style="flex:1;min-width:0">
              <div class="hm-title"><span><code>NW</code> (1086 × 571 mm)</span><span class="hm-pill hm-pill-ok">7× Ø5→Ø7</span></div>
              <div class="hm-sub">Skala 1:1 (%.2f px/mm). Wspólna skala z <code>GN</code>! 4× tył (<code>NT</code>) + 3× środek (<code>NP</code>). Łby zlicować!</div>
            </div>
          </div>
          %s
          <div class="hm-face-lbl">Strona od góry (+Y) — 1) Wiertło Ø7 na wylot + 2) Fazownik 10,4 mm NA TYM LICU (7×)</div>
          %s
          <div class="hm-howto" style="background:#e0f2fe;border-color:#0284c7;border-left-color:#0369a1;color:#0c4a6e;margin-top:8px">
            <strong>3 FIZYCZNIE IDENTYCZNE FORMATKI 1086 × 571 MM (<code>1DL</code>):</strong><br>
            <code>NW</code>, <code>GND</code> i <code>GNG</code> mają dokładnie ten sam gabaryt, okleinę <code>1DL</code> i symetryczny rozkład otworów (<strong><code>x = 50, 379, 543, 707, 1036 mm</code></strong>) — na etykietach kalkulatora: <strong><code>2</code> szt. pod kodem <code>NW</code> (czyli <code>1× NW</code> + <code>1× GNG</code>) i <code>1</code> szt. <code>GND</code></strong>! Na każdej fazujesz tylko <strong>jedno lico</strong>:
            <br>• <code>NW</code> i <code>GNG</code>: fazuj od góry (<code>+Y</code>)
            <br>• <code>GND</code>: fazuj od dołu (<code>-Y</code>, łby zlicować na równo!)
          </div>
        </div>
        <div class="hm-card hm-card-wide">
          <div class="hm-head-row">
            %s
            <div style="flex:1;min-width:0">
              <div class="hm-title"><span>Korpus górny <code>GN</code> (razem 32× Ø5→Ø7 • wspólna skala 1:1 = %.2f px/mm)</span><span class="hm-pill hm-pill-ok">GNB-1/2 • GND • GNG • GNT</span></div>
              <div class="hm-sub">Wspólna skala z <code>NW</code>! W <code>GNB-1</code>/<code>GNB-2</code> od środka zostaw nietknięte <code>4×</code> piloty <code>Ø3×12</code> pod prowadniki <code>173H7100</code> (na rysunku pokazane przerywanymi kółkami jako znacznik „do stołu”).</div>
            </div>
          </div>
          %s
          <div class="hm-subgrid">
            <div><div class="hm-face-lbl"><code>GNB-1</code> (-X od pionu) — 1) Wiertło Ø7 + 2) Fazownik NA TYM LICU (8×)</div>%s</div>
            <div><div class="hm-face-lbl"><code>GNB-2</code> (+X od ściany) — 1) Wiertło Ø7 + 2) Fazownik NA TYM LICU (8×)</div>%s</div>
            <div><div class="hm-face-lbl"><code>GND</code> (-Y od dołu, zlicować!) — 1) Wiertło Ø7 + 2) Fazownik NA TYM LICU (7×)</div>%s</div>
            <div><div class="hm-face-lbl"><code>GNG</code> (+Y od góry) — 1) Wiertło Ø7 + 2) Fazownik NA TYM LICU (7×)</div>%s</div>
            <div><div class="hm-face-lbl"><code>GNT</code> (-Z od ściany) — 1) Wiertło Ø7 + 2) Fazownik NA TYM LICU (2×)</div>%s</div>
            <div class="hm-howto" style="align-self:stretch;display:flex;flex-direction:column;justify-content:center;gap:6px;background:#e0f2fe;border-color:#0284c7;border-left-color:#0369a1;color:#0c4a6e;margin:4px 0 0;padding:12px 14px;font-size:12px">
              <strong>JAK ODRÓŻNIĆ <code>NW</code>, <code>GND</code>, <code>GNG</code> OD <code>GNT</code>:</strong>
              <span>• <strong><code>NW / GND / GNG</code></strong>: <code>1086 × 571 mm</code>, <strong>okleina <code>1DL</code></strong> (pomarańczowa z przodu), <strong><code>7× Ø5</code></strong> (symetryczne <code>x = 50, 379, 543, 707, 1036 mm</code>) — <strong>3 fizycznie identyczne płyty!</strong></span>
              <span>• <strong><code>GNT</code></strong>: węższa (<code>1086 × 426 mm</code>), <strong>BEZ okleiny</strong>, tylko <strong><code>2× Ø5</code></strong> w środku (<code>x = 543 mm</code>)!</span>
              <span>• <strong><code>GNB-1</code> vs <code>GNB-2</code></strong>: obie mają od spodu <code>4× Ø3×12</code> (do stołu!). <code>GNB-1</code>: okleina <code>462 mm</code> <strong>po prawej</strong>; <code>GNB-2</code>: <strong>po lewej</strong>.</span>
            </div>
          </div>
        </div>
        <div class="hm-card hm-card-wide hm-card-stop">
          <div class="hm-head-row">
            %s
            <div style="flex:1;min-width:0">
              <div class="hm-title"><span>STOP: Białe skrzynki szuflad <code>16 mm W960</code> (<code>S1</code> / <code>S2</code>, skala 1:1 = %.2f px/mm)</span><span class="hm-pill hm-pill-no">0× Ø7 — TYLKO FAZOWNIK 5×40!</span></div>
              <div class="hm-sub">Wszystkie <strong>34 otwory <code>Ø5</code></strong> w białych płytach <code>16 mm</code> są pod cieńsze konfirmaty <strong><code>5 × 40 mm</code> (<code>5.15</code>)</strong>. Wiertło <code>7 mm</code> zniszczyłoby połączenie! Użyj wyłącznie fazownika <code>10,4 mm</code> na wolnych obrotach, żeby zlicować łeb równo z płytą. Zwróć uwagę na proporcje: <strong><code>S1D (492×490)</code> to prawie kwadrat (różnica 2 mm)!</strong></div>
            </div>
          </div>
          %s
          <div class="hm-subgrid">
            <div><div class="hm-face-lbl"><code>S1B-1</code> (490×180) — STOP: NIE Ø7! Tylko fazownik 5×40 (6×)</div>%s</div>
            <div><div class="hm-face-lbl"><code>S1D</code> (492×490, prawie kwadrat — różnica 2 mm) — STOP: NIE Ø7! Fazownik 5×40 (4×) + 2× Ø6</div>%s</div>
            <div><div class="hm-face-lbl"><code>S2B-1</code> (590×180) — STOP: NIE Ø7! Tylko fazownik 5×40 (6×)</div>%s</div>
            <div><div class="hm-face-lbl"><code>S2D</code> (834×590) — STOP: NIE Ø7! Fazownik 5×40 (6×) + 2× Ø6</div>%s</div>
          </div>
          <div class="hm-sub" style="margin-top:8px;text-align:center">Analogicznie <strong>NIE poszerzać</strong> na lustrzanych/bliźniaczych bokach: <strong><code>S1B-2</code></strong> (<code>490×180</code>, <code>6× 5×40</code>) oraz <strong><code>S2B-2</code></strong> (<code>590×180</code>, <code>6× 5×40</code>).</div>
        </div>
      </div>
    </section>
    ''' % (
        _render_gd_compare_strip(otwory, f18, f16, model),
        _render_gd_mini_loc('NB-1'), s_n_tall,
        _gd_howto_box('Jak rozpoznać i jak położyć na stole', '<strong><code>NB-1</code> = <code>21×</code> przelotowe</strong> (<code>4</code> poziome rzędy półek: <code>NS-1/2/3 + NK</code>). Połóż <strong>okleina dolna <code>571 mm</code> do siebie</strong>, długa okleina <code>2120 mm</code> <strong>po prawej</strong> → wszystkie <code>21× Ø5→Ø7</code> u góry!'),
        _render_gd_face_svg(by_code['NB-1'], 'B', 'z', 'y', ('TYŁ (NT)', 'PRZÓD (OKLEINA)', 'GÓRA (NW)', 'DÓŁ (OKLEINA)'), s_n_tall, csv_map, flip_w=False),
        _render_gd_mini_loc('NB-2'), s_n_tall,
        _gd_howto_box('Jak rozpoznać i jak położyć na stole', '<strong><code>NB-2</code> = <code>15×</code> przelotowe</strong> (tylko <code>2</code> dolne rzędy półek: <code>NS-4/5</code>). Połóż <strong>okleina dolna <code>571 mm</code> do siebie</strong>, długa okleina <code>2120 mm</code> <strong>po lewej</strong> → wszystkie <code>15× Ø5→Ø7</code> u góry!'),
        _render_gd_face_svg(by_code['NB-2'], 'A', 'z', 'y', ('PRZÓD (OKLEINA)', 'TYŁ (NT)', 'GÓRA (NW)', 'DÓŁ (OKLEINA)'), s_n_tall, csv_map, flip_w=True),
        _render_gd_mini_loc('NP'), s_n_tall,
        _gd_howto_box('Jak rozpoznać i jak położyć na stole', '<code>NP</code> jest <strong>o 18 mm krótsza i płytsza</strong> od <code>NB-1/2</code> (<code>2102×553</code>, <code>2</code> okleiny ABS). Połóż okleiną dolną <code>553 mm</code> do siebie: długa po <strong>lewej</strong> = lico <code>+X</code> (<code>12×</code> → wiercić <code>Ø7</code>, dolne <code>6×</code> zlicować na <code>-0,5 mm</code>, górne <code>6×</code> niebieskie pod zaślepki!); długa po <strong>prawej</strong> = lico <code>-X</code> (<code>6×</code> → <strong>POMINĄĆ</strong>, idą komandorki <code>1D.9</code>!).'),
        _render_gd_face_svg(by_code['NP'], 'A', 'z', 'y', ('PRZÓD (OKLEINA)', 'TYŁ (NT)', 'GÓRA (NW)', 'DÓŁ (OKLEINA)'), s_n_tall, csv_map, flip_w=True, cap_partners={'NK', 'NS-3'}, extra_note='6× niebieskie → zaślepki 1D.6 • 6× dolne (NS-1/2) ZLICOWAĆ!'),
        _render_gd_face_svg(by_code['NP'], 'B', 'z', 'y', ('TYŁ (NT)', 'PRZÓD (OKLEINA)', 'GÓRA (NW)', 'DÓŁ (OKLEINA)'), s_n_tall, csv_map, flip_w=False, cap_partners={'NK', 'NS-3'}, skip_partners={'NS-4', 'NS-5'}, extra_note='STOP: 6× POMINĄĆ (zasłonięte przez NS-1/2 → komandorki 1D.9)!'),
        _render_gd_mini_loc('NT'), s_n_tall,
        _gd_howto_box('Jak rozpoznać i jak położyć na stole', '<code>NT</code> (<code>1767×1086</code>) = <strong>szeroki portret BEZ okleiny</strong>. Pionowy rząd <code>6× Ø5</code> (<code>NP</code>) leży dokładnie w środku. Połóż licem <code>-Z</code> (od ściany) do góry — łby zlicować pod podkładki <code>5 mm</code>!'),
        _render_gd_face_svg(by_code['NT'], 'B', 'x', 'y', ('PRAWA (NB-2)', 'LEWA (NB-1)', 'GÓRA (NW)', 'DÓŁ'), s_n_tall, csv_map, flip_w=True),
        _render_gd_mini_loc('NW'), s_gn,
        _gd_howto_box('Jak rozpoznać i jak położyć na stole', 'Jedna z <strong>3 identycznych formatek <code>1086×571</code></strong> (<code>1DL</code>). Połóż pomarańczową okleiną <code>1086 mm</code> do siebie, a fazuj <strong>jedno lico (<code>+Y</code>)</strong>. Łby zlicować na równo — na <code>NW</code> stoi <code>GND</code>!'),
        _render_gd_face_svg(by_code['NW'], 'A', 'x', 'z', ('LEWA (NB-1)', 'PRAWA (NB-2)', 'TYŁ (NT)', 'PRZÓD (OKLEINA)'), s_gn, csv_map, flip_w=False, flip_h=True, width=370, height=248, ml=65, mr=65, mt=46, mb=54),
        _render_gd_mini_loc(['GNB-1', 'GNB-2', 'GND', 'GNG', 'GNT']), s_gn,
        _gd_howto_box('Jak rozpoznać i jak położyć na stole', '<code>GNB-1</code> i <code>GNB-2</code> (<code>571×462</code>): obie mają od środka <strong><code>4× Ø3×12</code></strong> → połóż tymi <code>4</code> małymi dziurkami <strong>DO STOŁU</strong>! Wtedy <code>GNB-1</code> ma okleinę <code>462 mm</code> <strong>po prawej</strong>, a <code>GNB-2</code> <strong>po lewej</strong>. Fazuj po jednym licu w <code>GND</code> (od dołu <code>-Y</code>) i <code>GNG</code> (od góry <code>+Y</code>).'),
        _render_gd_face_svg(by_code['GNB-1'], 'B', 'z', 'y', ('TYŁ (GNT)', 'PRZÓD (OKLEINA)', 'GÓRA (GNG)', 'DÓŁ (GND)'), s_gn, csv_map, flip_w=False, opp_markers=lambda h: h['d'] == 3, width=370, height=248, ml=65, mr=65, mt=46, mb=54, extra_note='4× Ø3×12 OD SPODU (DO STOŁU!)'),
        _render_gd_face_svg(by_code['GNB-2'], 'A', 'z', 'y', ('PRZÓD (OKLEINA)', 'TYŁ (GNT)', 'GÓRA (GNG)', 'DÓŁ (GND)'), s_gn, csv_map, flip_w=True, opp_markers=lambda h: h['d'] == 3, width=370, height=248, ml=65, mr=65, mt=46, mb=54, extra_note='4× Ø3×12 OD SPODU (DO STOŁU!)'),
        _render_gd_face_svg(by_code['GND'], 'B', 'x', 'z', ('+X (GNB-2)', '-X (GNB-1)', 'TYŁ (GNT)', 'PRZÓD (OKLEINA)'), s_gn, csv_map, flip_w=True, flip_h=True, width=370, height=248, ml=65, mr=65, mt=46, mb=54, extra_note='Łby zlicować na równo — stoi na NW!'),
        _render_gd_face_svg(by_code['GNG'], 'A', 'x', 'z', ('LEWA (GNB-1)', 'PRAWA (GNB-2)', 'TYŁ (GNT)', 'PRZÓD (OKLEINA)'), s_gn, csv_map, flip_w=False, flip_h=True, width=370, height=248, ml=65, mr=65, mt=46, mb=54),
        _render_gd_face_svg(by_code['GNT'], 'B', 'x', 'y', ('PRAWA (GNB-2)', 'LEWA (GNB-1)', 'GÓRA (GNG)', 'DÓŁ (GND)'), s_gn, csv_map, flip_w=True, width=370, height=248, ml=65, mr=65, mt=46, mb=54),
        _render_gd_mini_loc(['S1', 'S2']), s_box16,
        _gd_howto_box('Jak rozpoznać i jak położyć na stole', 'Białe płyty <strong><code>16 mm W960</code> BEZ okleiny</strong> — od razu odłóż wiertło <code>Ø7</code>! Połóż otworami do góry, zrób wyłącznie lekką fazkę pod łeb konfirmatu <code>5×40</code> (łby zlicowane!). Na dnach <code>S1D</code> i <code>S2D</code> zaznaczono też <strong><code>2× Ø6×10</code> w tylnej krawędzi</strong> pod haki <code>MOVENTO</code>.'),
        _render_gd_face_svg(by_code['S1B-1'], 'B', 'z', 'y', ('TYŁ (S1C-2)', 'PRZÓD (S1C-1)', 'GÓRA', 'DÓŁ'), s_box16, csv_map, flip_w=False, box16=True, width=360, height=264, ml=72, mr=72, mt=48, mb=58, extra_note='+ lustrzany S1B-2 (6× 5×40)'),
        _render_gd_face_svg(by_code['S1D'], 'B', 'x', 'z', ('LEWA (S1B-1)', 'PRAWA (S1B-2)', 'TYŁ (S1C-2)', 'PRZÓD (S1C-1)'), s_box16, csv_map, flip_w=False, flip_h=True, box16=True, hook_edge=(68.0, 742.0, 1234.0), width=360, height=264, ml=72, mr=72, mt=48, mb=58, extra_note='Tył: 2× Ø6×10 (7 mm nad spodem)'),
        _render_gd_face_svg(by_code['S2B-1'], 'B', 'x', 'y', ('TYŁ (S2C-2)', 'PRZÓD (S2C-1)', 'GÓRA', 'DÓŁ'), s_box16, csv_map, flip_w=False, box16=True, width=360, height=264, ml=72, mr=72, mt=48, mb=58, extra_note='+ lustrzany S2B-2 (6× 5×40)'),
        _render_gd_face_svg(by_code['S2D'], 'B', 'z', 'x', ('BOK S2B-1', 'BOK S2B-2', 'TYŁ (S2C-2)', 'PRZÓD (S2C-1)'), s_box16, csv_map, flip_w=False, flip_h=True, box16=True, hook_edge=(95.0, 615.0, 1449.0), width=360, height=264, ml=72, mr=72, mt=48, mb=58, extra_note='Tył: 2× Ø6×10 (7 mm nad spodem)'),
    )


def main():
    model = load_model()
    otwory = load_otwory()
    f18 = load_csv(FORMATKI_CSV)
    f16 = load_csv(FORMATKI16_CSV)
    podsum = load_podsumowanie()
    stan = git_stamp()

    toc_chips = ['<a id="toc-inv" class="toc-chip" href="#inwentarz"><span class="tn">00</span> Inwentarz</a>']
    cards_html = []
    widening_html = build_widening_map_html(otwory, f18, f16, model)
    cutout_html = build_cutout_sheet_garderoba(otwory, f18, f16, model)
    for i, st in enumerate(STEPS):
        toc_chips.append(
            '<a id="toc-%s" class="toc-chip" href="#krok-%s"><span class="tn">%s</span> %s</a>'
            % (st['num'], st['num'], st['num'], esc(st['title'].split('(')[0].strip()))
        )
        cards_html.append(render_step_card(model, i, st, extra_override=cutout_html if st['num'] == '01' else None))
        if st['num'] == '01':
            toc_chips.append('<a class="toc-chip" href="#otwory-powiekszenie"><span class="tn">01B</span> Otwory Ø5→Ø7</a>')
            cards_html.append(widening_html)

    doc = '''<!DOCTYPE html>
<html lang="pl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Garderoba — Instrukcja montażu krok po kroku (styl IKEA)</title>
<style>%s</style>
</head>
<body>
<main class="page">
  <section class="cover">
    <div class="cover-top">
      <div>
        <div class="brand-row">
          <span class="ikea-badge">GARDEROBA • WARIANT A</span>
          <span class="ikea-badge" style="background:#ffe299;color:#141413">11 KROKÓW • OFFLINE</span>
        </div>
        <h1>Instrukcja montażu garderoby — książeczka 2D</h1>
        <p class="cover-sub">Zabudowa w kształcie L: korpusy <code>N + GN</code> (konfirmaty <code>7×50</code>) oraz <code>L + GL</code> (składane na miejscu na łącznikach narożnych <code>U702</code>), szuflady <code>MOVENTO SZ1/SZ2</code> (białe <code>16 mm W960</code>) i fronty chowane <code>F1–F4</code>.</p>
      </div>
      <div class="cover-actions">
        <a class="btn" href="montaz_3d.html">Otwórz podgląd 3D</a>
        <button id="btn-warn" class="btn" type="button">Tylko kroki z ostrzeżeniami TAK/NIE</button>
        <button id="btn-print" class="btn btn-primary" type="button">Drukuj / Zapisz PDF</button>
      </div>
    </div>
    <div class="order-ribbon">
      Kolejność montażu (bez kolizji w małym pomieszczeniu):
      Przygotowanie → Skrzynki SZ1/SZ2 (16 mm) → N (0–2120) → GN (PRZED L!) → L (łączniki 1D.9) → GL (a→b→c→d) → Wentylacja + Gniazdo → Osłony NO-1/2 → MOVENTO + F3/F4 → Drążki Ø25 → Fronty F1/F2.
    </div>
  </section>

  <nav id="spis" class="toc-bar" aria-label="Spis treści kroków">
    <div class="toc-head">
      <span>SPIS TREŚCI (KLIKNIJ KROK, ABY PRZEJŚĆ)</span>
      <span id="prog-txt">0 / 11 ukończono</span>
    </div>
    <div class="toc-chips">%s</div>
  </nav>

  %s

  %s

  <footer class="footer">
    Wygenerowano z <code>garderoba/model.js</code>, <code>wyniki/formatki.csv</code>, <code>wyniki/formatki_16mm.csv</code>, <code>wyniki/otwory.json</code> i <code>OKUCIA-01</code> (stan modelu: %s). Zero zewnętrznych CDN — działa w pełni offline.
  </footer>
</main>
<a class="back-top" href="#spis">&#8593; Spis</a>
<script>%s</script>
</body>
</html>
''' % (
        CSS,
        '\n'.join(toc_chips),
        build_inventory_html(f18, f16, otwory, podsum),
        '\n'.join(cards_html),
        esc(stan),
        JS,
    )

    with open(WYJ, 'w', encoding='utf-8') as f:
        f.write(doc)
    print('zapisano', WYJ, len(STEPS), 'kroków,', len(doc), 'bajtów')


if __name__ == '__main__':
    main()
