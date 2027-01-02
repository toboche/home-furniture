"""Kuchnia: wizualna książeczka montażowa 2D w stylu IKEA (HTML + SVG, bez CDN).
Czyta bezpośrednio kuchnia/model.js, kuchnia/wyniki/otwory.json, kuchnia/wyniki/formatki.csv i podsumowanie.json.
Uruchom z katalogu głównego: python3 kuchnia/montaz/instrukcja_ikea.py
Zatwierdzona kolejność (2026-12-29): WS → SO → Kanał → Okap → Półki/WSZ/F1 → Pręty M8 → Półka LED P1+P3."""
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


def load_formatki():
    with open(FORMATKI_CSV, encoding='utf-8-sig', newline='') as f:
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


# ---------- Piktogramy narzędzi (styl kreskowy IKEA) ----------
TOOL_ICONS = {
    'wkretarka': ('Wkrętarka (futerko 10 mm)', '<svg viewBox="0 0 36 36"><path d="M5 13h15l3 3v4l-3 2h-4l-1 8h-5l1-8H5z" fill="#fff" stroke="#141413" stroke-width="1.8" stroke-linejoin="round"/><path d="M23 16h5v4h-5zM28 18h5" fill="none" stroke="#141413" stroke-width="1.8" stroke-linecap="round"/><circle cx="10" cy="17" r="1.4" fill="#141413"/></svg>'),
    'udar': ('Młotowiertarka (kafelki BEZ UDARU!)', '<svg viewBox="0 0 36 36"><path d="M4 12h16l3 2v5l-3 2h-3l-1 9h-4l1-9H4z" fill="#fff" stroke="#141413" stroke-width="1.8" stroke-linejoin="round"/><path d="M23 15h4v4h-4zM27 17h6" fill="none" stroke="#141413" stroke-width="2" stroke-linecap="round"/><path d="M18 21v7" stroke="#141413" stroke-width="2" stroke-linecap="round"/></svg>'),
    'frezarka': ('Frezarka + frez Ø10', '<svg viewBox="0 0 36 36"><rect x="7" y="25" width="22" height="4" rx="1" fill="#fff" stroke="#141413" stroke-width="1.8"/><rect x="12" y="10" width="12" height="15" rx="2" fill="#fff" stroke="#141413" stroke-width="1.8"/><path d="M7 18h5M24 18h5M18 29v5" stroke="#141413" stroke-width="1.8" stroke-linecap="round"/></svg>'),
    'hex': ('Bity HEX 4 / TX30 / PZ2', '<svg viewBox="0 0 36 36"><path d="M11 30V11l4-4h12" fill="none" stroke="#141413" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/><circle cx="27" cy="7" r="2" fill="#141413"/></svg>'),
    'poziomica': ('Poziomica / laser', '<svg viewBox="0 0 36 36"><rect x="3" y="13" width="30" height="10" rx="2" fill="#fff" stroke="#141413" stroke-width="1.8"/><rect x="14" y="15" width="8" height="6" rx="1" fill="#ffe299" stroke="#141413" stroke-width="1.4"/><circle cx="18" cy="18" r="1.6" fill="#141413"/></svg>'),
    'sciski': ('Ściski 90° + jednoręczne', '<svg viewBox="0 0 36 36"><path d="M7 7v22h22" fill="none" stroke="#141413" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/><path d="M14 14l12 12M23 11l3 3" stroke="#141413" stroke-width="1.8" stroke-linecap="round"/><rect x="12" y="11" width="6" height="6" fill="#ffe299" stroke="#141413" stroke-width="1.5"/></svg>'),
    'mlotek': ('Młotek gumowy (biały obuch)', '<svg viewBox="0 0 36 36"><path d="M17 15v16" stroke="#141413" stroke-width="2.6" stroke-linecap="round"/><rect x="8" y="6" width="18" height="9" rx="2" fill="#fff" stroke="#141413" stroke-width="1.8"/><line x1="17" y1="6" x2="17" y2="15" stroke="#141413" stroke-width="1.4"/></svg>'),
    'wyciskacz': ('Wyciskacz Yato YT-6753', '<svg viewBox="0 0 36 36"><path d="M5 17h18v5H5z" fill="#fff" stroke="#141413" stroke-width="1.8"/><path d="M23 18l8 1.5-8 1.5M9 22l-2 8M14 22l2 7" fill="none" stroke="#141413" stroke-width="1.8" stroke-linecap="round"/></svg>'),
    'pila': ('Piła kabłąkowa + ucios 3D', '<svg viewBox="0 0 36 36"><path d="M5 24h26M6 24V12c0-2 2-3 4-3h16c2 0 4 1 4 3v12" fill="none" stroke="#141413" stroke-width="1.8" stroke-linejoin="round"/><path d="M8 24l2 2 2-2 2 2 2-2 2 2 2-2 2 2 2-2 2 2" fill="none" stroke="#141413" stroke-width="1.3"/></svg>'),
    'lutownica': ('Lutownica + cyna', '<svg viewBox="0 0 36 36"><path d="M6 30l12-12 4 4-12 12z" fill="#fff" stroke="#141413" stroke-width="1.8" stroke-linejoin="round"/><path d="M20 16l8-8 2-2" stroke="#141413" stroke-width="2" stroke-linecap="round"/></svg>'),
    'chemia': ('IPA 99,9% / klej / silikon', '<svg viewBox="0 0 36 36"><rect x="12" y="13" width="12" height="18" rx="2" fill="#fff" stroke="#141413" stroke-width="1.8"/><path d="M15 13V8h6v5M14 8h9l2 3" fill="none" stroke="#141413" stroke-width="1.8" stroke-linecap="round"/></svg>'),
    'druk3d': ('Przyrządy druk 3D PET-G', '<svg viewBox="0 0 36 36"><rect x="6" y="7" width="24" height="22" rx="2" fill="#fff" stroke="#141413" stroke-width="1.8"/><path d="M6 23h24M18 11v6l-2 2h4l-2-2" fill="none" stroke="#141413" stroke-width="1.6" stroke-linejoin="round"/></svg>'),
    'miarka': ('Miarka + ołówek', '<svg viewBox="0 0 36 36"><rect x="4" y="12" width="28" height="12" rx="1.5" fill="#ffe299" stroke="#141413" stroke-width="1.8"/><path d="M9 12v5M14 12v4M19 12v5M24 12v4M29 12v5" stroke="#141413" stroke-width="1.5"/></svg>'),
    'nozyce': ('Nożyce do blachy + wałek', '<svg viewBox="0 0 36 36"><circle cx="10" cy="25" r="4" fill="#fff" stroke="#141413" stroke-width="1.8"/><circle cx="20" cy="27" r="4" fill="#fff" stroke="#141413" stroke-width="1.8"/><path d="M13 22L27 7M18 24L29 12" stroke="#141413" stroke-width="2" stroke-linecap="round"/></svg>'),
}


def render_tool_pill(key):
    label, svg = TOOL_ICONS[key]
    return '<span class="tool-pill">%s<span>%s</span></span>' % (svg, esc(label))


# ---------- Silnik wektorowych rysunków izometrycznych SVG (czysty stdlib) ----------
class IsoSvg:
    def __init__(self, az_deg=-34.0, el_deg=20.0, width=680, height=430, pad=44):
        self.az = math.radians(az_deg)
        self.el = math.radians(el_deg)
        self.width = width
        self.height = height
        self.pad = pad
        ca, sa = math.cos(self.az), math.sin(self.az)
        ce, se = math.cos(self.el), math.sin(self.el)
        # Baza kamery ortograficznej patrzącej z kierunku oka (ca*ce ... ) w stronę początku układu
        self.view_dir = (ce * sa, se, ce * ca)
        self.right = (ca, 0.0, -sa)
        self.up = (-se * sa, ce, -se * ca)
        self.light = self._norm((0.35, 0.80, 0.50))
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
        d = self._dot(p, self.view_dir)  # większe = bliżej kamery
        return u, v, d

    def _shade(self, base_hex, nrm, is_ghost=False):
        if is_ghost:
            return base_hex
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
            'ghost': (0xf0ede6, '#b0aaa0', 0.65, 0.45, '3,2'),
            'installed': (0xf3efe6, '#2b2926', 1.05, 0.96, ''),
            'new': (0xffe39a, '#141413', 1.65, 0.98, ''),
            'front': (0xd8efe9, '#141413', 1.5, 0.72, ''),
            'okap': (0xd7dde2, '#141413', 1.5, 0.96, ''),
            'led': (0xffcf40, '#8a5a00', 1.2, 0.95, ''),
            'wire': (0xf07a4a, '#9e2b0e', 1.2, 0.95, ''),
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
                fill = '#f2efe9' if is_ghost else self._shade(base_hex, nrm)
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
                dm = 0.5 * (qa[2] + qb[2]) + 2.5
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
            if ax == 'x':
                rot = 'x'
            elif ax == 'z':
                rot = 'z'
            elif it.get('rx'):
                rot = 'rx'
            else:
                rot = 'y'
        rx = float(it.get('rx', 0.0) or 0.0)
        cos_x, sin_x = math.cos(rx), math.sin(rx)

        def xf(p):
            x, y, z = p
            if rot == 'x':
                return (-y + cx, x + cy, z + cz)
            if rot == 'z':
                return (x + cx, -z + cy, y + cz)
            if rot == 'rx':
                return (x + cx, y * cos_x - z * sin_x + cy, y * sin_x + z * cos_x + cz)
            return (x + cx, y + cy, z + cz)

        def xn(n):
            x, y, z = n
            if rot == 'x':
                return self._norm((-y, x, z))
            if rot == 'z':
                return self._norm((x, -z, y))
            if rot == 'rx':
                return self._norm((x, y * cos_x - z * sin_x, y * sin_x + z * cos_x))
            return self._norm((x, y, z))

        pal = {
            'pipe': (0xd8dde3, '#1f2937', 1.25),
            'new': (0xffe08a, '#141413', 1.55),
            'ghost': (0xe8e4dc, '#9a948a', 0.8),
            'rod': (0x7c858f, '#141413', 1.1),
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

    def add_arrow_3d(self, p0, p1, label='', color='#d97706'):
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


def circle_pts_yz(x_const, cy, cz, r, n=24):
    return [(x_const, cy + r * math.cos(2 * math.pi * i / n), cz + r * math.sin(2 * math.pi * i / n)) for i in range(n)]


def u_cutout_yz(x_const, cy, z_back, z_center, r, n=12):
    pts = [(x_const, cy - r, z_back)]
    for i in range(n + 1):
        ang = -math.pi * 0.5 + math.pi * (i / n)
        pts.append((x_const, cy + r * math.sin(ang), z_center + r * math.cos(ang)))
    pts.append((x_const, cy + r, z_back))
    return pts


def u_cutout_xz(y_const, cx, z_back, z_center, r, n=12):
    pts = [(cx - r, y_const, z_back)]
    for i in range(n + 1):
        ang = math.pi - math.pi * (i / n)
        pts.append((cx + r * math.cos(ang), y_const, z_center + r * math.sin(ang)))
    pts.append((cx + r, y_const, z_back))
    return pts


def starts(name, prefixes):
    return any(name.startswith(p) for p in prefixes)


def build_kuchnia_iso(model, step_idx):
    items = model['items']
    # Kolejność kroków (0-indexed: 0..11)
    # 0: Przygotowanie, 1: WS złożenie, 2: WS ustawienie, 3: SO złożenie, 4: SO powieszenie + spięcie z WS,
    # 5: Kanał spiro + redukcja, 6: Okap DUO 55, 7: Półki SOD/SOP/WSP, 8: WSZ, 9: F1, 10: Pręty M8, 11: P1+P3+LED
    step_nowe = [
        [],
        ['WSB-2', 'WST:', 'WSD:', 'WSS:', 'WSW:'],
        [],
        ['SOB-1', 'SOB-2', 'SOT:', 'SOW:'],
        [],
        ['Króciec', 'Przejście do pionu', 'Rura spiro', 'Kolano 90', 'Redukcja'],
        ['Okap DUO 55'],
        ['SOD:', 'SOP:', 'WSP-'],
        ['Listwa oporowa', 'Zatrzask', 'WSZ:'],
        ['F1:', 'Zawias'],
        ['Pręt M8'],
        ['P1:', 'P3:', 'Profil LED', 'Kołnierz profilu'],
    ]

    # Wybór kadru i kąta kamery dla każdego kroku
    if step_idx in (0,):
        iso = IsoSvg(az_deg=-26, el_deg=18, width=680, height=400)
        # Pokaż całość kuchni z podświetlonymi formatkami obrabianymi ręcznie
        for it in items:
            if it.get('layer') in ('Ścianka', 'Kuchnia istniejąca'):
                continue
            if it.get('t') in ('cyl3', 'cyl'):
                if it['n'].startswith('Rura okapu ze ścianki'):
                    iso.add_cyl(it, 'pipe')
                continue
            st = 'new' if starts(it['n'], ['SOB-2', 'WSB-2', 'WST:', 'SOD:', 'SOP:', 'SOT:', 'P1:', 'P3:']) else 'installed'
            iso.add_box(it, st)
        iso.add_cutout_poly(circle_pts_yz(2912, 2564, 109.5, 80))
        iso.add_cutout_poly(u_cutout_yz(3186, 2564, 0, 97, 70))
        iso.add_callout_3d((2912, 2564, 109.5), 'SOB-2: Ø160 (CYRKIEL 3D)', (-115, -35), '#b91c1c')
        iso.add_callout_3d((3186, 2564, 97), 'WSB-2 + WST: WYCIĘCIA', (-80, -68), '#141413')
        iso.add_callout_3d((2654, 1795, 140), 'SOD: U OD TYŁU (KU9-02!)', (-130, 26), '#b91c1c')
        iso.add_callout_3d((1200, 1529, 100), 'P1 + P3: Ø8×85 + ROWKI LED', (25, -45), '#141413')
        return iso.render()

    if step_idx in (1, 2):
        # Krok 2 i 3: WS po prawej PRZED SO!
        iso = IsoSvg(az_deg=-42, el_deg=20, width=680, height=400)
        shift_ws = (0.0, 0.0, 380.0) if step_idx == 1 else (0.0, 0.0, 0.0)
        for it in items:
            n = it['n']
            if n.startswith('Rura okapu ze ścianki'):
                iso.add_cyl(it, 'pipe')
            elif n.startswith('Ścianka'):
                iso.add_box({'x': 3206, 'y': 1420, 'z': 0, 'w': 120, 'h': 1250, 'd': 620}, 'ghost', track_bounds=False)
            elif starts(n, ['WSB-2', 'WST:', 'WSD:', 'WSS:', 'WSW:']):
                iso.add_box(it, 'new', shift=shift_ws)
        # Narysuj wycięcia WSB-2 i WST bezpośrednio na bryle WS
        sz = shift_ws[2]
        iso.add_cutout_poly(u_cutout_yz(3186, 2564, sz, 97 + sz, 70))
        iso.add_cutout_poly([
            (3086, 2494, 18 + sz), (3186, 2494, 18 + sz),
            (3186, 2634, 18 + sz), (3086, 2634, 18 + sz)
        ])
        if step_idx == 1:
            iso.add_callout_3d((3186, 2000, 150 + sz), 'WSB-2 (ŁBY -0,5 MM!)', (28, 12))
            iso.add_callout_3d((3020, 2655, 160 + sz), 'WSW', (-45, -24))
            iso.add_callout_3d((3020, 2475, 160 + sz), 'WSS', (-55, 12))
            iso.add_callout_3d((3020, 1520, 160 + sz), 'WSD', (-55, 22))
            iso.add_callout_3d((3135, 2564, 97), 'RU Ø130 (WYSTAJE 115)', (-110, -45), '#b91c1c')
        else:
            iso.add_arrow_3d((3040, 2150, 520), (3040, 2150, 180), 'WSUŃ -Z (PRZED SO!)', '#b45309')
            iso.add_callout_3d((3186, 2564, 97), 'WSB-2 U 140/R70 OMIJA RU', (-125, -42), '#b91c1c')
            iso.add_callout_3d((3110, 2550, 18), 'WST 100×140', (-100, -10), '#b91c1c')
            iso.add_callout_3d((3000, 2320, 18), '4× DUOPOWER 8×65 + CPW 6×100', (-130, 35), '#141413')
            iso.add_callout_3d((3050, 1511, 150), 'PODPORA NA BLACIE Y=1511', (-120, 34), '#141413')
        return iso.render()

    if step_idx in (3, 4):
        # Krok 4 i 5: SO złożenie + powieszenie i spięcie z WS
        iso = IsoSvg(az_deg=-34, el_deg=19, width=680, height=400)
        shift_so = (0.0, 0.0, 420.0) if step_idx == 3 else (0.0, 0.0, 0.0)
        for it in items:
            n = it['n']
            if n.startswith('Rura okapu ze ścianki'):
                iso.add_cyl(it, 'pipe')
            elif n.startswith('Przewód zasilający okap'):
                iso.add_box(it, 'wire')
            elif starts(n, ['WSB-2', 'WST:', 'WSD:', 'WSS:', 'WSW:']):
                iso.add_box(it, 'installed')
            elif starts(n, ['SOB-1', 'SOB-2', 'SOT:', 'SOW:']):
                iso.add_box(it, 'new', shift=shift_so)
        sz = shift_so[2]
        iso.add_cutout_poly(circle_pts_yz(2912, 2564, 109.5 + sz, 80))
        if step_idx == 3:
            iso.add_callout_3d((2378, 2120, 160 + sz), 'SOB-1: MINIFIX B24 + KOŁKI Ø8×30', (-40, -50), '#b91c1c')
            iso.add_callout_3d((2912, 2564, 109.5 + sz), 'SOB-2: Ø160 + KONFIRMATY', (20, -40), '#141413')
            iso.add_callout_3d((2650, 2655, 160 + sz), 'SOW', (-20, -35), '#141413')
        else:
            iso.add_arrow_3d((2640, 2050, 560), (2640, 2050, 220), 'DOSUŃ -Z DO WS', '#b45309')
            iso.add_callout_3d((2850, 2180, 18), 'KU9-06: PRZEWÓD PRZEZ Ø25!', (30, -30), '#b91c1c')
            iso.add_callout_3d((2912, 1650, 140), '4× KONFIRMAT SOB-2→WSD/WSS', (32, 36), '#141413')
            iso.add_callout_3d((2378, 1540, 240), 'KONTROLA ≥ 2378,5 MM OD ŚCIANY!', (-20, 40), '#b91c1c')
        return iso.render()

    if step_idx in (5, 6):
        # Krok 6 (Kanał przed okapem) i Krok 7 (Okap DUO 55 od dołu)
        iso = IsoSvg(az_deg=-36, el_deg=17 if step_idx == 5 else 12, width=680, height=400)
        for it in items:
            n = it['n']
            if n.startswith('Rura okapu ze ścianki'):
                iso.add_cyl(it, 'pipe')
            elif starts(n, ['WSB-2', 'WST:', 'WSD:', 'WSS:', 'WSW:', 'SOB-1', 'SOB-2', 'SOT:', 'SOW:']):
                iso.add_box(it, 'ghost' if n.startswith('SOB-1') else 'installed')
            elif starts(n, step_nowe[5]):
                iso.add_cyl(it, 'new' if step_idx == 5 else 'pipe')
            elif step_idx == 6 and n.startswith('Okap DUO 55'):
                iso.add_box(it, 'new', shift=(0.0, -70.0, 0.0))
        if step_idx == 5:
            iso.add_arrow_3d((3020, 2564, 150), (3130, 2564, 150), '1) REDUKCJA +X', '#b45309')
            iso.add_arrow_3d((2654, 1850, 220), (2654, 2320, 220), '4) PION +Y', '#b45309')
            iso.add_callout_3d((3020, 2564, 110), 'REDUKCJA 3D 150/125 (-Y DO WST)', (-30, -52), '#141413')
            iso.add_callout_3d((2780, 2564, 110), '2) POZIOM Ø150 (BEZ PIANKI POD SOW)', (-100, -32), '#b91c1c')
            iso.add_callout_3d((2654, 2200, 110), 'TAŚMA FIXO TMP (16,5 MM — KU9-04)', (-130, 14), '#141413')
        else:
            iso.add_arrow_3d((2654, 1340, 170), (2654, 1560, 170), 'WSUŃ OKAP OD DOŁU (+Y)', '#b45309')
            iso.add_callout_3d((2654, 1805, 138), 'KRÓCIEC: SCAPA 2501 + FIXO (BEZ OPASKI!)', (-90, -40), '#b91c1c')
            iso.add_callout_3d((2410, 1580, 220), 'EPDM 3 MM + 4× Ø4,0×20 (5.7a)', (-45, 36), '#141413')
        return iso.render()

    if step_idx in (7, 8, 9):
        # Krok 8 (Półki), 9 (WSZ), 10 (F1)
        iso = IsoSvg(az_deg=-34 if step_idx != 8 else -42, el_deg=18, width=680, height=400)
        for it in items:
            n = it['n']
            if n.startswith('Rura okapu ze ścianki'):
                iso.add_cyl(it, 'pipe')
            elif starts(n, step_nowe[5]):
                iso.add_cyl(it, 'pipe')
            elif n.startswith('Okap DUO 55'):
                iso.add_box(it, 'okap')
            elif starts(n, ['WSB-2', 'WST:', 'WSD:', 'WSS:', 'WSW:', 'SOB-1', 'SOB-2', 'SOT:', 'SOW:']):
                iso.add_box(it, 'installed')
            elif step_idx >= 7 and starts(n, ['SOD:', 'SOP:', 'WSP-']):
                iso.add_box(it, 'new' if step_idx == 7 else 'installed')
            elif step_idx >= 8 and starts(n, ['Listwa oporowa', 'Zatrzask', 'WSZ:']):
                iso.add_box(it, 'new' if step_idx == 8 else 'installed')
            elif step_idx >= 9 and starts(n, ['F1:', 'Zawias']):
                iso.add_box(it, 'front' if n.startswith('F1:') else 'new')
        if step_idx == 7:
            iso.add_cutout_poly(u_cutout_xz(1804, 2654, 18, 138, 85))
            iso.add_cutout_poly(u_cutout_xz(2122, 2654, 18, 109.5, 85))
            iso.add_arrow_3d((2654, 1795, 420), (2654, 1795, 290), 'WSUŃ SOD (-Z)', '#b45309')
            iso.add_callout_3d((2654, 1804, 140), 'SOD: 4× KOŁKI 1D.10 (BEZ WKRĘTÓW!)', (-120, 42), '#b91c1c')
            iso.add_callout_3d((2654, 2122, 160), 'SOP + WSP-1/2: 12× 1D.11 + Ø3×12', (-115, -35), '#141413')
        elif step_idx == 8:
            iso.add_arrow_3d((3058, 2560, 420), (3058, 2560, 225), 'OSADŹ WSZ', '#b45309')
            iso.add_callout_3d((3058, 2640, 195), '2× ATM PG-040-T1 (1D.14) + LINKA (1D.15)', (-145, -35), '#141413')
            iso.add_callout_3d((3058, 2480, 195), 'LISTWA 10×10 PET-G (MAMUT)', (-130, 35), '#141413')
        else:
            iso.add_callout_3d((2900, 2210, 306), '3× 173H7100 (1B.5) — NIE 173L6100!', (18, -32), '#b91c1c')
            iso.add_callout_3d((2396, 1850, 295), 'TIP-ON 956.1004 (1E.2) Y=1850', (-25, 42), '#141413')
            iso.add_callout_3d((2654, 2520, 324), 'F1: 3× 70T3550.TL (Ø3,5×15)', (-40, -42), '#141413')
        return iso.render()

    # Kroki 11 i 12 (Pręty M8 i Półki P1 + P3 + LED)
    iso = IsoSvg(az_deg=34, el_deg=24, width=680, height=400)
    for it in items:
        n = it['n']
        if starts(n, ['SOB-1', 'SOB-2', 'SOT:', 'SOW:', 'F1:', 'WSB-2', 'WST:', 'WSD:', 'WSS:', 'WSW:', 'WSZ:', 'WSP-']):
            iso.add_box(it, 'ghost', track_bounds=False)
        elif n.startswith('Pas płytek'):
            iso.add_box(it, 'ghost', track_bounds=False)
        elif n.startswith('Pręt M8'):
            iso.add_cyl(it, 'new' if step_idx == 10 else 'rod')
        elif step_idx == 11 and starts(n, ['P1:', 'P3:']):
            iso.add_box(it, 'new')
        elif step_idx == 11 and starts(n, ['Profil LED', 'Kołnierz profilu']):
            iso.add_box(it, 'led')
    if step_idx == 10:
        iso.add_callout_3d((2230, 1520, 0), 'SKRAJNY PRAWY X=2230 (148 OD SOB-1)', (-90, -52), '#b91c1c')
        iso.add_callout_3d((970, 1520, 0), '5× M8 KL. 8.8 (Ø10×80, BEZ UDARU 4 MM NAD PŁYTKAMI)', (-20, -40), '#141413')
        iso.add_callout_3d((0, 1520, 400), '3× M8 KL. 8.8 (ŚCIANA LEWA)', (35, 38), '#141413')
    else:
        iso.add_arrow_3d((540, 1545, 520), (240, 1545, 520), '1) P1 (-X)', '#b45309')
        iso.add_arrow_3d((1400, 1545, 420), (1400, 1545, 190), '2) P3 (-Z)', '#b45309')
        iso.add_callout_3d((180, 1529, 790), '3× Ø4×40 (X ≤ 335 MM!)', (30, 42), '#b91c1c')
        iso.add_callout_3d((400, 1511, 100), '2× ŁĄCZNIK 120×20 (5.13d)', (40, -45), '#141413')
        iso.add_callout_3d((1400, 1511, 160), '3) PROFILE MASTERLED OD SPODU (KU9-03)', (-20, 48), '#b91c1c')
    return iso.render()


# ---------- Lupki / schematy detali 2D dla każdego kroku (Kuchnia) ----------
def lupka_wrap(title, body_svg, vb='0 0 360 280'):
    return (
        '<div class="lupka-box">'
        '<div class="lupka-head"><span class="lupka-ico" aria-hidden="true">&#9906;</span> %s</div>'
        '<svg viewBox="%s" class="lupka-svg">%s</svg>'
        '</div>'
    ) % (esc(title), vb, body_svg)


def kuchnia_lupka(step_idx):
    if step_idx == 0:
        return lupka_wrap(
            'KROK 01: CYRKIEL Ø160 + PROWADNICA Ø8 (3D)',
            '''
            <rect x="12" y="14" width="156" height="122" rx="6" fill="#fffdf7" stroke="#141413" stroke-width="1.5"/>
            <text x="90" y="30" text-anchor="middle" font-size="10.5" font-weight="800" fill="#141413">SOB-2: CYRKIEL Ø160</text>
            <circle cx="90" cy="82" r="38" fill="#ffe39a" stroke="#141413" stroke-width="1.6" stroke-dasharray="4,2"/>
            <circle cx="90" cy="82" r="3" fill="#b91c1c"/>
            <line x1="90" y1="82" x2="128" y2="82" stroke="#b91c1c" stroke-width="1.5"/>
            <text x="108" y="77" text-anchor="middle" font-size="9.5" font-weight="700" fill="#b91c1c">R=75+5</text>
            <circle cx="123" cy="82" r="5" fill="#fff" stroke="#141413" stroke-width="1.5"/>
            <text x="90" y="131" text-anchor="middle" font-size="8.4" font-weight="800" fill="#b91c1c">WYJĄĆ TULEJKĘ PRZED STARTEM</text>

            <rect x="184" y="14" width="164" height="122" rx="6" fill="#fffdf7" stroke="#141413" stroke-width="1.5"/>
            <text x="266" y="30" text-anchor="middle" font-size="10.2" font-weight="800" fill="#141413">P1 / P3: Ø8×35 → 85 MM</text>
            <text x="226" y="61" text-anchor="middle" font-size="8.6" font-weight="800" fill="#141413">PŁYTA 18</text>
            <rect x="196" y="67" width="60" height="24" fill="#f3efe6" stroke="#141413" stroke-width="1.5"/>
            <rect x="256" y="60" width="38" height="38" rx="3" fill="#ffe39a" stroke="#141413" stroke-width="1.5"/>
            <line x1="205" y1="79" x2="338" y2="79" stroke="#141413" stroke-width="3.2"/>
            <rect x="314" y="70" width="10" height="18" fill="#b91c1c"/>
            <text x="275" y="53" text-anchor="middle" font-size="8.6" font-weight="700" fill="#141413">2× 608-2Z</text>
            <text x="266" y="114" text-anchor="middle" font-size="9.2" font-weight="800" fill="#b91c1c">FLAGA TAŚMY: 140,0 MM</text>
            <text x="266" y="129" text-anchor="middle" font-size="8.4" fill="#4b5563">Drel Ø8×250 (6.2) + prowadnica 3D</text>

            <rect x="12" y="148" width="336" height="118" rx="6" fill="#fef2f2" stroke="#b91c1c" stroke-width="1.5"/>
            <text x="180" y="166" text-anchor="middle" font-size="9.8" font-weight="800" fill="#b91c1c">KONTROLA WYCIĘCIA SOD (KU9-02: OTWARTE OD TYŁU!)</text>
            <path d="M52 246 H308 V184 H222 V208 A42 26 0 0 1 138 208 V184 H52 Z" fill="#ffe39a" stroke="#141413" stroke-width="1.8"/>
            <line x1="52" y1="246" x2="308" y2="246" stroke="#166534" stroke-width="3"/>
            <text x="180" y="259" text-anchor="middle" font-size="9.2" font-weight="800" fill="#166534">PRZÓD Z OKLEINĄ (CAŁY — NIE PRZECINAĆ!)</text>
            <text x="180" y="198" text-anchor="middle" font-size="9.2" font-weight="800" fill="#b91c1c">U: 170 / R85 OD TYŁU</text>
            <rect x="288" y="184" width="20" height="16" fill="#fef2f2" stroke="#b91c1c" stroke-dasharray="3,2"/>
            <text x="294" y="179" text-anchor="middle" font-size="8.5" font-weight="700" fill="#b91c1c">25×25</text>
            '''
        )
    if step_idx == 1:
        return lupka_wrap(
            'KROK 02: ŁBY W WSB-2 (-0,5 MM) + KRATKA KR',
            '''
            <rect x="20" y="16" width="320" height="122" rx="6" fill="#fffdf7" stroke="#141413" stroke-width="1.4"/>
            <text x="180" y="33" text-anchor="middle" font-size="10.2" font-weight="800" fill="#141413">PRZEKRÓJ PRZY ŚCIANCE PO PRAWEJ (LUZ 2 MM!)</text>
            <rect x="44" y="60" width="120" height="58" fill="#f3efe6" stroke="#141413" stroke-width="1.6"/>
            <text x="104" y="77" text-anchor="middle" font-size="9.2" font-weight="700">WSD / WSS / WSW</text>
            <rect x="164" y="54" width="34" height="72" fill="#ffe39a" stroke="#141413" stroke-width="1.8"/>
            <text x="181" y="118" text-anchor="middle" font-size="8.8" font-weight="800">WSB-2</text>
            <rect x="216" y="54" width="96" height="72" fill="#e5e2dc" stroke="#141413" stroke-width="1.5" stroke-dasharray="4,2"/>
            <text x="264" y="94" text-anchor="middle" font-size="9.2" font-weight="700">ŚCIANKA X=3206</text>
            <path d="M196 96 L191 91 L191 101 Z" fill="#141413"/>
            <line x1="126" y1="96" x2="195" y2="96" stroke="#141413" stroke-width="3"/>
            <text x="207" y="48" text-anchor="middle" font-size="8.8" font-weight="800" fill="#b91c1c">2 MM</text>
            <line x1="198" y1="51" x2="216" y2="51" stroke="#b91c1c" stroke-width="1.4"/>
            <text x="180" y="151" text-anchor="middle" font-size="9.6" font-weight="700" fill="#141413">ŁEB KONFIRMATU 7×50 WPUSZCZONY 0,5 MM</text>

            <rect x="20" y="162" width="320" height="98" rx="6" fill="#fef2f2" stroke="#b91c1c" stroke-width="1.5"/>
            <text x="180" y="182" text-anchor="middle" font-size="10.5" font-weight="800" fill="#b91c1c">ZDJĄĆ RAMKĘ KRATKI KR PRZED WSUWANIEM!</text>
            <rect x="52" y="196" width="144" height="44" fill="#e5e2dc" stroke="#141413" stroke-width="1.5"/>
            <text x="124" y="222" text-anchor="middle" font-size="9.5" font-weight="700">ŚCIANKA (OTWÓR KR)</text>
            <rect x="196" y="200" width="22" height="36" fill="#fecaca" stroke="#b91c1c" stroke-width="1.6" stroke-dasharray="3,2"/>
            <path d="M224 218 H282" stroke="#b91c1c" stroke-width="2.4"/>
            <polygon points="282,213 292,218 282,223" fill="#b91c1c"/>
            <text x="264" y="208" text-anchor="middle" font-size="9.2" font-weight="800" fill="#b91c1c">WYSTAJE ~8 MM</text>
            <text x="264" y="236" text-anchor="middle" font-size="8.6" fill="#141413">ZDEJMIJ NA MONTAŻ</text>
            '''
        )
    if step_idx == 2:
        return lupka_wrap(
            'KROK 03: OMIJANIE RURY RU + KOTWIENIE WST',
            '''
            <rect x="14" y="14" width="332" height="128" rx="6" fill="#fffdf7" stroke="#141413" stroke-width="1.4"/>
            <text x="180" y="31" text-anchor="middle" font-size="10.2" font-weight="800" fill="#141413">RZUT Z GÓRY (Y=2564): WSUWANIE WS PRZED SO!</text>
            <rect x="24" y="42" width="290" height="14" fill="#e5e2dc" stroke="#141413" stroke-width="1.4"/>
            <text x="115" y="53" font-size="9" font-weight="700">ŚCIANA GŁÓWNA Z=0</text>
            <rect x="298" y="42" width="36" height="90" fill="#e5e2dc" stroke="#141413" stroke-width="1.4"/>
            <rect x="218" y="66" width="80" height="32" rx="4" fill="#cbd5e1" stroke="#b91c1c" stroke-width="1.8"/>
            <text x="258" y="86" text-anchor="middle" font-size="9" font-weight="800" fill="#b91c1c">RU Ø130 (115)</text>
            <path d="M134 56 H220 V64 H134 Z" fill="#ffe39a" stroke="#141413" stroke-width="1.4"/>
            <text x="172" y="76" text-anchor="middle" font-size="8.6" font-weight="700">WST (100×140)</text>
            <path d="M134 114 V90" stroke="#b45309" stroke-width="2.6"/>
            <polygon points="129,94 134,84 139,94" fill="#b45309"/>
            <text x="74" y="106" text-anchor="middle" font-size="9" font-weight="800" fill="#166534">WOLNY DOSTĘP Z LEWEJ</text>
            <text x="74" y="119" text-anchor="middle" font-size="8.4" fill="#166534">(SO JESZCZE NIE MA!)</text>

            <rect x="14" y="152" width="332" height="114" rx="6" fill="#ecfdf3" stroke="#166534" stroke-width="1.5"/>
            <text x="180" y="170" text-anchor="middle" font-size="10.2" font-weight="800" fill="#166534">4× KOTWA W WST (ZOSTAWIĆ ~1 OBRÓT LUZU!)</text>
            <rect x="34" y="182" width="120" height="50" fill="#e5e2dc" stroke="#141413" stroke-width="1.5"/>
            <text x="94" y="196" text-anchor="middle" font-size="9" font-weight="800">ŻELBET H1=80–90</text>
            <rect x="154" y="180" width="26" height="54" fill="#ffe39a" stroke="#141413" stroke-width="1.6"/>
            <text x="167" y="245" text-anchor="middle" font-size="8.8" font-weight="700">WST 18</text>
            <rect x="74" y="204" width="80" height="14" rx="2" fill="#dc2626" fill-opacity="0.35" stroke="#b91c1c" stroke-width="1.4"/>
            <line x1="60" y1="211" x2="196" y2="211" stroke="#141413" stroke-width="3.2"/>
            <rect x="181" y="199" width="5" height="24" fill="#166534"/>
            <text x="266" y="198" text-anchor="middle" font-size="9.2" font-weight="700" fill="#141413">5.1 DuoPower 8×65</text>
            <text x="266" y="214" text-anchor="middle" font-size="9.2" font-weight="700" fill="#141413">5.2a CPW 6,0×100 TX30</text>
            <text x="266" y="230" text-anchor="middle" font-size="9.2" font-weight="700" fill="#166534">5.2b M6 DIN 9021</text>
            <text x="180" y="259" text-anchor="middle" font-size="8.6" fill="#141413">Płytki wiercić BEZ UDARU wiertłem Bosch CYL-9 Ø8×250 (6.3)</text>
            '''
        )
    if step_idx == 3:
        return lupka_wrap(
            'KROK 04: MINIFIX B24 (1D.2) + KOŁKI Ø8×30 (1D.8)',
            '''
            <rect x="14" y="14" width="160" height="124" rx="6" fill="#ecfdf3" stroke="#166534" stroke-width="1.8"/>
            <text x="94" y="32" text-anchor="middle" font-size="10.5" font-weight="800" fill="#166534">TAK ✓ — MONTOWAĆ</text>
            <rect x="30" y="48" width="26" height="66" fill="#ffe39a" stroke="#141413" stroke-width="1.5"/>
            <text x="43" y="126" text-anchor="middle" font-size="8.8" font-weight="700">SOB-1</text>
            <rect x="56" y="64" width="102" height="34" fill="#f3efe6" stroke="#141413" stroke-width="1.5"/>
            <circle cx="96" cy="81" r="10" fill="#fff" stroke="#166534" stroke-width="2"/>
            <line x1="44" y1="81" x2="96" y2="81" stroke="#166534" stroke-width="3.2"/>
            <text x="112" y="56" text-anchor="middle" font-size="9.2" font-weight="800" fill="#166534">B24 (1D.2)</text>
            <text x="112" y="114" text-anchor="middle" font-size="9" font-weight="800" fill="#166534">KOŁEK Ø8×30 (1D.8)</text>

            <rect x="186" y="14" width="160" height="124" rx="6" fill="#fef2f2" stroke="#b91c1c" stroke-width="1.8"/>
            <text x="266" y="32" text-anchor="middle" font-size="10.5" font-weight="800" fill="#b91c1c">NIE ✗ — ODRZUCIĆ!</text>
            <line x1="204" y1="68" x2="328" y2="68" stroke="#b91c1c" stroke-width="3.5"/>
            <text x="266" y="58" text-anchor="middle" font-size="8.8" font-weight="800" fill="#b91c1c">B34 z 1D.3 (ZA DŁUGI!)</text>
            <line x1="214" y1="100" x2="318" y2="100" stroke="#b91c1c" stroke-width="5" stroke-linecap="round"/>
            <text x="266" y="90" text-anchor="middle" font-size="8.6" font-weight="800" fill="#b91c1c">8×40 (1D.16) / 8×35 (1D.7)</text>
            <text x="266" y="124" text-anchor="middle" font-size="8.8" font-weight="700" fill="#b91c1c">PRZEBIJE LICO SOB-1!</text>

            <rect x="14" y="150" width="332" height="114" rx="6" fill="#fffdf7" stroke="#141413" stroke-width="1.4"/>
            <text x="180" y="170" text-anchor="middle" font-size="10.2" font-weight="800" fill="#141413">ROZMIESZCZENIE ZŁĄCZ W SOB-1 (CZYSTE LICO!)</text>
            <text x="180" y="192" text-anchor="middle" font-size="9.5" fill="#141413">SOT ↔ SOB-1: 3× Minifix B24 (Y=1580, 2040, 2610)</text>
            <text x="180" y="210" text-anchor="middle" font-size="9.5" fill="#141413">+ 2× kołek Ø8×30 z klejem Wikol (Y=1830, 2350)</text>
            <text x="180" y="232" text-anchor="middle" font-size="9.5" fill="#141413">SOW ↔ SOB-1: 1× Minifix B24 (Z=159) + 2× kołek (Z=60, 260)</text>
            <text x="180" y="252" text-anchor="middle" font-size="9" font-weight="700" fill="#4b5563">Puszka 15/18 (1D.3) = 4 szt. | Trzpień B24 (1D.2) = 4 szt.</text>
            '''
        )
    if step_idx == 4:
        return lupka_wrap(
            'KROK 05: PRZEWÓD Ø25 (KU9-06) + DYSTANS ≥ 2378,5',
            '''
            <rect x="14" y="14" width="332" height="116" rx="6" fill="#fef2f2" stroke="#b91c1c" stroke-width="1.6"/>
            <text x="180" y="33" text-anchor="middle" font-size="10.2" font-weight="800" fill="#b91c1c">KU9-06: PRZEWÓD PRZEZ Ø25 PRZED DOSUNIĘCIEM!</text>
            <rect x="34" y="48" width="24" height="68" fill="#e5e2dc" stroke="#141413" stroke-width="1.4"/>
            <rect x="94" y="48" width="20" height="68" fill="#ffe39a" stroke="#141413" stroke-width="1.6"/>
            <rect x="94" y="74" width="20" height="16" fill="#fff" stroke="#b91c1c" stroke-width="1.4"/>
            <path d="M58 82 C75 82, 80 82, 162 82" fill="none" stroke="#d9480f" stroke-width="4" stroke-linecap="round"/>
            <text x="104" y="125" text-anchor="middle" font-size="8.8" font-weight="700">SOT (Ø25)</text>
            <text x="242" y="72" text-anchor="middle" font-size="9.5" font-weight="800" fill="#141413">X=2850, Y=2180</text>
            <text x="242" y="88" text-anchor="middle" font-size="8.8" fill="#b91c1c">NIE WIERCIĆ KOTWY</text>
            <text x="242" y="102" text-anchor="middle" font-size="8.8" fill="#b91c1c">NA LINII X=2850 ANI</text>
            <text x="242" y="116" text-anchor="middle" font-size="8.8" fill="#b91c1c">W PIONIE X=2571–2741!</text>

            <rect x="14" y="142" width="332" height="122" rx="6" fill="#ecfdf3" stroke="#166534" stroke-width="1.6"/>
            <text x="180" y="162" text-anchor="middle" font-size="10.2" font-weight="800" fill="#166534">KONTROLA KRYTYCZNA PRZED DOKRĘCENIEM KOTEW</text>
            <line x1="34" y1="184" x2="34" y2="238" stroke="#141413" stroke-width="3"/>
            <text x="40" y="182" font-size="8.8" font-weight="700">ŚCIANA LEWA X=0</text>
            <rect x="236" y="184" width="18" height="54" fill="#ffe39a" stroke="#141413" stroke-width="1.6"/>
            <text x="245" y="250" text-anchor="middle" font-size="8.8" font-weight="700">SOB-1</text>
            <rect x="254" y="184" width="70" height="54" fill="#f3efe6" stroke="#141413" stroke-width="1.4"/>
            <text x="289" y="214" text-anchor="middle" font-size="9.5" font-weight="700">SO + WS</text>
            <line x1="38" y1="212" x2="232" y2="212" stroke="#166534" stroke-width="2.4"/>
            <polygon points="38,212 46,207 46,217" fill="#166534"/>
            <polygon points="232,212 224,207 224,217" fill="#166534"/>
            <text x="135" y="205" text-anchor="middle" font-size="11.2" font-weight="800" fill="#166534">≥ 2378,5 MM</text>
            <text x="135" y="228" text-anchor="middle" font-size="8.8" fill="#141413">(P1 400 + P3 1978 = 2378 MM)</text>
            <text x="135" y="248" text-anchor="middle" font-size="8.6" fill="#166534">LUB PRZYŁÓŻ NA SUCHO P1 + P3!</text>
            '''
        )
    if step_idx == 5:
        return lupka_wrap(
            'KROK 06: KOLEJNOŚĆ (1)→(4) + STREFY BEZ PIANKI',
            '''
            <rect x="14" y="14" width="332" height="128" rx="6" fill="#fffdf7" stroke="#141413" stroke-width="1.4"/>
            <text x="180" y="32" text-anchor="middle" font-size="10" font-weight="800" fill="#141413">MONTAŻ OD PRAWEJ DO LEWEJ (KU9-01: PRZED OKAPEM)</text>
            <rect x="260" y="54" width="68" height="32" rx="4" fill="#cbd5e1" stroke="#141413" stroke-width="1.5"/>
            <text x="294" y="74" text-anchor="middle" font-size="8.8" font-weight="800">1) REDUKCJA</text>
            <rect x="150" y="50" width="106" height="40" rx="3" fill="#ffe39a" stroke="#141413" stroke-width="1.6"/>
            <text x="203" y="74" text-anchor="middle" font-size="8.8" font-weight="800">2) POZIOM Ø150</text>
            <rect x="92" y="50" width="54" height="42" rx="10" fill="#ffe39a" stroke="#141413" stroke-width="1.6"/>
            <text x="119" y="74" text-anchor="middle" font-size="8.8" font-weight="800">3) 90°</text>
            <rect x="96" y="96" width="42" height="38" rx="3" fill="#ffe39a" stroke="#141413" stroke-width="1.6"/>
            <text x="117" y="119" text-anchor="middle" font-size="8.4" font-weight="800">4) PION</text>
            <text x="242" y="114" text-anchor="middle" font-size="8.8" font-weight="700" fill="#141413">4) PION + 2×15° (OBRÓT 20–30°)</text>
            <text x="242" y="128" text-anchor="middle" font-size="8.4" fill="#4b5563">WSUŃ OD DOŁU (+Y) NA KOLANO 90°</text>

            <rect x="14" y="152" width="160" height="112" rx="6" fill="#fef2f2" stroke="#b91c1c" stroke-width="1.5"/>
            <text x="94" y="169" text-anchor="middle" font-size="9.6" font-weight="800" fill="#b91c1c">POD WIEŃCEM SOW</text>
            <rect x="26" y="178" width="136" height="14" fill="#f3efe6" stroke="#141413" stroke-width="1.4"/>
            <text x="94" y="189" text-anchor="middle" font-size="8.4" font-weight="700">SOW (LUZ TYLKO 8 MM!)</text>
            <circle cx="94" cy="224" r="22" fill="#cbd5e1" stroke="#141413" stroke-width="1.8"/>
            <path d="M74 211 A24 24 0 0 1 114 211" fill="none" stroke="#b91c1c" stroke-width="3.2"/>
            <text x="94" y="258" text-anchor="middle" font-size="8.2" font-weight="800" fill="#b91c1c">SAM ALUBUTYL 2 MM (BEZ K6s)</text>

            <rect x="186" y="152" width="160" height="112" rx="6" fill="#ecfdf3" stroke="#166534" stroke-width="1.5"/>
            <text x="266" y="169" text-anchor="middle" font-size="9.6" font-weight="800" fill="#166534">KU9-04: TAŚMA FIXO TMP</text>
            <rect x="198" y="180" width="16" height="62" fill="#f3efe6" stroke="#141413" stroke-width="1.4"/>
            <text x="206" y="214" text-anchor="middle" font-size="7.8" font-weight="800" transform="rotate(-90 206 214)">SOT</text>
            <circle cx="276" cy="212" r="26" fill="#cbd5e1" stroke="#141413" stroke-width="1.6"/>
            <path d="M214 188 Q288 176 306 212 Q288 248 214 236" fill="none" stroke="#166534" stroke-width="2.4" stroke-dasharray="4,2"/>
            <text x="276" y="215" text-anchor="middle" font-size="8.6" font-weight="800">Ø150</text>
            <text x="232" y="215" text-anchor="middle" font-size="8.2" font-weight="800" fill="#b91c1c">16,5</text>
            <text x="266" y="258" text-anchor="middle" font-size="8.4" font-weight="700" fill="#166534">4.7 + EPDM + 5.7b (4×16)</text>
            '''
        )
    if step_idx == 6:
        return lupka_wrap(
            'KROK 07: DYSTANS EPDM 3 MM (KU9-05) + KRÓCIEC',
            '''
            <rect x="14" y="14" width="332" height="122" rx="6" fill="#fffdf7" stroke="#141413" stroke-width="1.5"/>
            <text x="180" y="32" text-anchor="middle" font-size="10" font-weight="800" fill="#141413">MOCOWANIE BOKU OKAPU (4× Ø4,0×20 = 5.7a)</text>
            <rect x="30" y="48" width="54" height="72" fill="#f3efe6" stroke="#141413" stroke-width="1.6"/>
            <text x="57" y="112" text-anchor="middle" font-size="8.8" font-weight="700">SOB-1 (18)</text>
            <rect x="84" y="54" width="14" height="60" fill="#374151" stroke="#141413" stroke-width="1.2"/>
            <rect x="98" y="48" width="8" height="72" fill="#9ca3af" stroke="#141413" stroke-width="1.2"/>
            <rect x="106" y="70" width="12" height="28" fill="#374151" stroke="#141413" stroke-width="1.2"/>
            <line x1="44" y1="84" x2="128" y2="84" stroke="#b91c1c" stroke-width="3.4"/>
            <rect x="118" y="73" width="7" height="22" fill="#b91c1c"/>
            <text x="234" y="64" text-anchor="middle" font-size="9.2" font-weight="800" fill="#141413">LITA GUMA EPDM 3,0 MM (3.4)</text>
            <text x="234" y="80" text-anchor="middle" font-size="8.6" fill="#141413">Dystans 3,0 + blacha 0,8 + podkł. 3,0</text>
            <text x="234" y="96" text-anchor="middle" font-size="8.6" font-weight="700" fill="#166534">= 6,8 mm → 13,2 mm w płycie 18!</text>
            <text x="234" y="113" text-anchor="middle" font-size="8.5" font-weight="700" fill="#b91c1c">MAKS. 3–3,5 MM (ŚWIATŁO 516 MM)</text>

            <rect x="14" y="148" width="332" height="116" rx="6" fill="#fef2f2" stroke="#b91c1c" stroke-width="1.6"/>
            <text x="180" y="168" text-anchor="middle" font-size="10.5" font-weight="800" fill="#b91c1c">STYK KRÓĆCA Ø148,5 / RURY Ø150</text>
            <text x="180" y="190" text-anchor="middle" font-size="9.5" font-weight="800" fill="#166534">TAK ✓: SCAPA 2501 (6.15) + TAŚMA ALU FIXO (4.8)</text>
            <text x="180" y="212" text-anchor="middle" font-size="9.5" font-weight="800" fill="#b91c1c">NIE ✗: BEZ STALOWEJ OPASKI FIXO (4.9)!</text>
            <text x="180" y="230" text-anchor="middle" font-size="9.2" font-weight="700" fill="#b91c1c">NIE ✗: BEZ BLACHOWKRĘTÓW (DRGANIA)!</text>
            <text x="180" y="252" text-anchor="middle" font-size="8.8" fill="#141413">Zamek opaski zablokowałby wsuwanie półki SOD (R85).</text>
            '''
        )
    if step_idx == 7:
        return lupka_wrap(
            'KROK 08: PODPÓRKI 1D.10 (SOD) vs 1D.11 (SOP/WSP)',
            '''
            <rect x="14" y="14" width="160" height="130" rx="6" fill="#ecfdf3" stroke="#166534" stroke-width="1.8"/>
            <text x="94" y="32" text-anchor="middle" font-size="10.2" font-weight="800" fill="#166534">POD SOD: 4× 1D.10</text>
            <rect x="30" y="48" width="22" height="72" fill="#f3efe6" stroke="#141413" stroke-width="1.5"/>
            <rect x="52" y="64" width="96" height="18" fill="#ffe39a" stroke="#141413" stroke-width="1.5"/>
            <text x="100" y="77" text-anchor="middle" font-size="8.8" font-weight="700">SOD (WYJMOWANA)</text>
            <rect x="44" y="82" width="26" height="6" rx="2" fill="#166534"/>
            <text x="94" y="106" text-anchor="middle" font-size="8.8" font-weight="800" fill="#166534">PROSTY KOŁEK Ø5</text>
            <text x="94" y="120" text-anchor="middle" font-size="8.4" fill="#141413">BEZ ŁOPATKI I WKRĘTÓW</text>
            <text x="94" y="134" text-anchor="middle" font-size="8.4" font-weight="700" fill="#166534">7,5 MM LUZU NAD OKAPEM</text>

            <rect x="186" y="14" width="160" height="130" rx="6" fill="#fffdf7" stroke="#141413" stroke-width="1.6"/>
            <text x="266" y="32" text-anchor="middle" font-size="10.2" font-weight="800" fill="#141413">SOP / WSP: 12× 1D.11</text>
            <rect x="202" y="48" width="22" height="72" fill="#f3efe6" stroke="#141413" stroke-width="1.5"/>
            <text x="275" y="59" text-anchor="middle" font-size="8.4" font-weight="700">SOP / WSP-1 / WSP-2</text>
            <rect x="224" y="64" width="102" height="18" fill="#ffe39a" stroke="#141413" stroke-width="1.5"/>
            <path d="M214 82 H254 V90 H224 V102 H214 Z" fill="#6b7280" stroke="#141413" stroke-width="1.2"/>
            <line x1="242" y1="96" x2="242" y2="73" stroke="#b91c1c" stroke-width="2.4"/>
            <text x="266" y="116" text-anchor="middle" font-size="8.8" font-weight="800" fill="#141413">ŁOPATKOWA Z OTWOREM</text>
            <text x="266" y="132" text-anchor="middle" font-size="8.6" font-weight="700" fill="#b91c1c">+ WKRĘT Ø3,0×12 (5.11)</text>

            <rect x="14" y="156" width="332" height="108" rx="6" fill="#fef2f2" stroke="#b91c1c" stroke-width="1.5"/>
            <text x="180" y="176" text-anchor="middle" font-size="10.2" font-weight="800" fill="#b91c1c">KU9-02: WSUWANIE SOD OD PRZODU (-Z)</text>
            <text x="180" y="198" text-anchor="middle" font-size="9" fill="#141413">Wycięcie U (170 / R85) w SOD jest otwarte OD TYŁU —</text>
            <text x="180" y="216" text-anchor="middle" font-size="9" fill="#141413">obejmuje rurę Ø150, a przednia okleina zostaje cała.</text>
            <text x="180" y="236" text-anchor="middle" font-size="8.8" font-weight="700" fill="#166534">W SOP poszerz U o 15–20 mm w prawo po przymiarce.</text>
            '''
        )
    if step_idx == 8:
        return lupka_wrap(
            'KROK 09: PRZEKRÓJ SKRZYNKI WSZ (PRZEŚWIT 51,5 MM)',
            '''
            <rect x="14" y="14" width="332" height="250" rx="6" fill="#fffdf7" stroke="#141413" stroke-width="1.5"/>
            <text x="180" y="34" text-anchor="middle" font-size="10.5" font-weight="800" fill="#141413">PRZEKRÓJ BOK-TYŁ SKRZYNKI WS</text>
            <rect x="34" y="50" width="24" height="190" fill="#e5e2dc" stroke="#141413" stroke-width="1.4"/>
            <text x="46" y="146" text-anchor="middle" font-size="8.8" font-weight="700" transform="rotate(-90 46 146)">WST</text>
            <rect x="58" y="50" width="246" height="18" fill="#f3efe6" stroke="#141413" stroke-width="1.6"/>
            <text x="181" y="63" text-anchor="middle" font-size="9.2" font-weight="700">WSW (GÓRA SKRZYNKI)</text>
            <rect x="58" y="222" width="246" height="18" fill="#f3efe6" stroke="#141413" stroke-width="1.6"/>
            <text x="181" y="235" text-anchor="middle" font-size="9.2" font-weight="700">WSS (DNO SKRZYNKI)</text>
            <circle cx="132" cy="144" r="64" fill="#cbd5e1" stroke="#141413" stroke-width="1.8"/>
            <text x="132" y="148" text-anchor="middle" font-size="10" font-weight="800">RURA Ø150</text>
            <rect x="198" y="68" width="44" height="14" rx="2" fill="#bbf7d0" stroke="#166534" stroke-width="1.5"/>
            <text x="219" y="95" text-anchor="middle" font-size="7.8" font-weight="800" fill="#166534">ATM PG-040</text>
            <text x="219" y="105" text-anchor="middle" font-size="7.6" font-weight="700" fill="#166534">(49 mm)</text>
            <rect x="232" y="210" width="12" height="12" fill="#ffe39a" stroke="#141413" stroke-width="1.4"/>
            <text x="202" y="204" text-anchor="middle" font-size="8.4" font-weight="700">LISTWA 10×10</text>
            <rect x="244" y="72" width="18" height="148" fill="#ffe39a" stroke="#141413" stroke-width="1.8"/>
            <text x="253" y="150" text-anchor="middle" font-size="9" font-weight="800" transform="rotate(-90 253 150)">WSZ (Z=195)</text>
            <path d="M242 82 C272 110, 272 140, 262 150" fill="none" stroke="#b91c1c" stroke-width="1.8" stroke-dasharray="3,2"/>
            <text x="302" y="122" text-anchor="middle" font-size="8.6" font-weight="800" fill="#b91c1c">LINKA 1D.15</text>
            <text x="302" y="135" text-anchor="middle" font-size="8" fill="#b91c1c">(OCHRONA</text>
            <text x="302" y="146" text-anchor="middle" font-size="8" fill="#b91c1c">NAD PŁYTĄ!)</text>
            '''
        )
    if step_idx == 9:
        return lupka_wrap(
            'KROK 10: PROWADNIK 173H7100 vs 173L6100 + F1',
            '''
            <rect x="14" y="14" width="160" height="128" rx="6" fill="#ecfdf3" stroke="#166534" stroke-width="1.8"/>
            <text x="94" y="32" text-anchor="middle" font-size="10.5" font-weight="800" fill="#166534">TAK ✓ — 173H7100</text>
            <rect x="44" y="48" width="100" height="44" rx="4" fill="#fff" stroke="#166534" stroke-width="1.6"/>
            <circle cx="94" cy="70" r="10" fill="#bbf7d0" stroke="#166534" stroke-width="1.8"/>
            <line x1="88" y1="70" x2="100" y2="70" stroke="#166534" stroke-width="2"/>
            <text x="94" y="108" text-anchor="middle" font-size="9.2" font-weight="800" fill="#166534">MIMOŚRÓD ±2 MM (1B.5)</text>
            <text x="94" y="124" text-anchor="middle" font-size="8.8" fill="#141413">Wkręty Ø4,0×16 (5.4)</text>
            <text x="94" y="136" text-anchor="middle" font-size="8.4" fill="#4b5563">w pilotach CNC Ø3×12</text>

            <rect x="186" y="14" width="160" height="128" rx="6" fill="#fef2f2" stroke="#b91c1c" stroke-width="1.8"/>
            <text x="266" y="32" text-anchor="middle" font-size="10.5" font-weight="800" fill="#b91c1c">NIE ✗ — 173L6100</text>
            <rect x="216" y="48" width="100" height="44" rx="4" fill="#fff" stroke="#b91c1c" stroke-width="1.6"/>
            <rect x="248" y="64" width="36" height="12" rx="6" fill="#fecaca" stroke="#b91c1c" stroke-width="1.5"/>
            <line x1="204" y1="44" x2="328" y2="96" stroke="#b91c1c" stroke-width="2.5"/>
            <text x="266" y="108" text-anchor="middle" font-size="9.2" font-weight="800" fill="#b91c1c">FASOLKOWE Z 1C.1</text>
            <text x="266" y="124" text-anchor="middle" font-size="8.8" fill="#b91c1c">ODŁOŻYĆ — NIE MONTOWAĆ!</text>

            <rect x="14" y="152" width="332" height="112" rx="6" fill="#fffdf7" stroke="#141413" stroke-width="1.4"/>
            <text x="180" y="172" text-anchor="middle" font-size="10.2" font-weight="800" fill="#141413">FRONT F1 (18 MM) + TIP-ON 956.1004 (1E.2)</text>
            <text x="180" y="194" text-anchor="middle" font-size="9.4" fill="#141413">3× zawias 70T3550.TL (1A.2): puszki Y=1850 / 2210 / 2563,5</text>
            <text x="180" y="213" text-anchor="middle" font-size="9.4" font-weight="800" fill="#b91c1c">We front F1 WYŁĄCZNIE krótkie Ø3,5×15 (5.5b)!</text>
            <text x="180" y="232" text-anchor="middle" font-size="9.2" fill="#141413">TIP-ON na SOB-1 ok. Y=1850 (Ø3,5×15) | Szczelina: 2,0–2,5 mm</text>
            <text x="180" y="250" text-anchor="middle" font-size="8.8" fill="#4b5563">(do 2,5–3 mm jeśli dół F1 wymaga mocniejszego dobicia)</text>
            '''
        )
    if step_idx == 10:
        return lupka_wrap(
            'KROK 11: PRĘT M8 KL. 8.8 (80 W ŚCIANIE + 80 W PÓŁCE)',
            '''
            <rect x="14" y="14" width="332" height="132" rx="6" fill="#fffdf7" stroke="#141413" stroke-width="1.5"/>
            <text x="180" y="33" text-anchor="middle" font-size="10.2" font-weight="800" fill="#141413">PRĘT M8×160 KL. 8.8 (5.3) NAD PŁYTKAMI</text>
            <rect x="26" y="48" width="110" height="84" fill="#e5e2dc" stroke="#141413" stroke-width="1.5"/>
            <text x="81" y="64" text-anchor="middle" font-size="8.8" font-weight="700">ŻELBET (Ø10×80)</text>
            <rect x="136" y="88" width="14" height="44" fill="#cbd5e1" stroke="#141413" stroke-width="1.4"/>
            <text x="160" y="126" font-size="8.4" font-weight="700" fill="#b91c1c">PŁYTKI (4 MM POD OTWOREM!)</text>
            <rect x="150" y="70" width="176" height="18" fill="#ffe39a" stroke="#141413" stroke-width="1.6"/>
            <text x="274" y="83" text-anchor="middle" font-size="8.8" font-weight="700">P1/P3 (18 MM)</text>
            <rect x="64" y="75" width="72" height="8" fill="#dc2626" fill-opacity="0.35"/>
            <line x1="66" y1="79" x2="232" y2="79" stroke="#141413" stroke-width="4"/>
            <text x="81" y="106" text-anchor="middle" font-size="8.6" font-weight="800" fill="#141413">80 MM KOTWA</text>
            <text x="192" y="64" text-anchor="middle" font-size="9" font-weight="800" fill="#166534">80 MM (TAŚMA!)</text>

            <rect x="14" y="156" width="332" height="108" rx="6" fill="#ecfdf3" stroke="#166534" stroke-width="1.5"/>
            <text x="180" y="175" text-anchor="middle" font-size="10.2" font-weight="800" fill="#166534">KARTUSZ 300 ML + YATO YT-6753 (6.12)</text>
            <text x="180" y="195" text-anchor="middle" font-size="9.2" fill="#141413">1. Ogrzej żywicę do 20–25°C (inaczej zbyt gęsta!)</text>
            <text x="180" y="213" text-anchor="middle" font-size="9.2" fill="#141413">2. Skrajny prawy otwór P3: X=2230 (148 mm od SOB-1)</text>
            <text x="180" y="231" text-anchor="middle" font-size="9.2" fill="#141413">3. Zaczynać Ø10 BEZ UDARU 4 mm nad krawędzią płytek</text>
            <text x="180" y="249" text-anchor="middle" font-size="9.2" font-weight="800" fill="#166534">4. Wyrównaj górne lica P1 i P3 PRZED związaniem!</text>
            '''
        )
    return lupka_wrap(
        'KROK 12: STREFA X ≤ 335 W P1 + MASTERLED PO NASUNIĘCIU',
        '''
        <rect x="14" y="14" width="332" height="130" rx="6" fill="#fef2f2" stroke="#b91c1c" stroke-width="1.6"/>
        <text x="180" y="32" text-anchor="middle" font-size="10.2" font-weight="800" fill="#b91c1c">P1 PRZY SŁUPKU (Z=805): 3× Ø4,0×40 (5.10)</text>
        <rect x="34" y="52" width="260" height="44" fill="#ffe39a" stroke="#141413" stroke-width="1.6"/>
        <rect x="34" y="52" width="208" height="44" fill="#bbf7d0" fill-opacity="0.55"/>
        <rect x="258" y="52" width="16" height="44" fill="#141413"/>
        <text x="138" y="70" text-anchor="middle" font-size="9.8" font-weight="800" fill="#166534">STREFA WKRĘTÓW: X ≤ 335 MM</text>
        <circle cx="80" cy="82" r="4" fill="#166534"/><circle cx="145" cy="82" r="4" fill="#166534"/><circle cx="210" cy="82" r="4" fill="#166534"/>
        <text x="266" y="112" text-anchor="middle" font-size="8.6" font-weight="800" fill="#b91c1c">ROWEK 352,3–369,5</text>
        <text x="180" y="132" text-anchor="middle" font-size="8.6" font-weight="700" fill="#141413">Wkręcać z wnętrza słupka (-Z) — NIE TRAFIĆ W ROWEK!</text>

        <rect x="14" y="154" width="332" height="110" rx="6" fill="#fffdf7" stroke="#141413" stroke-width="1.5"/>
        <text x="180" y="173" text-anchor="middle" font-size="10.2" font-weight="800" fill="#141413">KU9-03: PROFILE MASTERLED WCISKAĆ NA KOŃCU!</text>
        <text x="180" y="193" text-anchor="middle" font-size="9" fill="#141413">1. Kabel 24V w rowek P1 przy ścianie → nasuń P1 (-X)</text>
        <text x="180" y="211" text-anchor="middle" font-size="9" fill="#141413">2. Nasuń P3 (-Z) → 2× 120×20 (5.13d + 5.8) + silikon</text>
        <text x="180" y="229" text-anchor="middle" font-size="9" font-weight="800" fill="#166534">3. DOPIERO TERAZ od spodu: profile 45° + COB + klosz</text>
        <text x="180" y="249" text-anchor="middle" font-size="8.5" fill="#4b5563">Narożniki 90°: ucios 45° w skrzynce 3D + lutowanie 3 żył</text>
        '''
    )


# ---------- Definicja 12 kroków (Kuchnia, zatwierdzona kolejność 2026-12-29) ----------
STEPS = [
    dict(
        num='01',
        title='Przygotowanie formatek na stole',
        subtitle='Sprawdzenie wycięć ręcznych + otwór Ø160 (SOB-2) + pogłębianie P1/P3 + rowki LED',
        parts=['SOB-2', 'WSB-2', 'WST', 'SOD', 'SOP', 'SOT', 'P1', 'P3'],
        hardware=['1D.10 (1× kołek do cyrkla)', '6.5a Maro 7×50', '6.5b fazownik 10,4', '6.2 Drel Ø8×250', '6.7 2× SKF 608-2Z'],
        tools=['frezarka', 'wkretarka', 'druk3d', 'sciski', 'chemia'],
        bullets=[
            '<strong>STOP PRZED SKRĘCENIEM <code>WS</code> i <code>SO</code> — brak okleiny na dolnych krawędziach (<code>Y = 1511 mm</code>, <code>1,68 mb</code> <code>H3710</code>):</strong> zanim złożysz korpusy, doklej obrzeże <code>ABS Egger H3710 ST12 23 × 0,8 mm</code> (na klej kontaktowy) lub cienką melaminę z klejem (<code>~0,35 mm</code>) na dolne krawędzie (<code>-Y</code>): <code>WSB-2</code> (<code>300</code>), <code>SOB-1</code> (<code>304</code>), <code>SOB-2</code> (<code>304</code>), <code>WST</code> (<code>256</code>), <code>SOT</code> (<code>516</code>) <em>(+ opcjonalnie obwód <code>WSZ</code> = <code>0,84 mb</code>)</em>. <strong>KRYTYCZNE — luz <code>2,0 mm</code> pod sufitem (<code>KU9-07</code>):</strong> najpierw przymierz na sucho goły bok <code>WSB-2</code>/<code>SOB-1</code> na płytkach pod sufitem. Jeśli luz <code>&lt; 1,5–2 mm</code>, klej <code>ABS 0,8 mm</code> od przodu tylko do <code>13 mm</code> przed tyłem (<code>z = 13..304</code>, przed kafelkami → <code>0 mm</code> przyrostu wysokości!) albo zeszlifuj <code>~0,8 mm</code> z surowej góry.',
            '<strong>Wycięcia już wykonane przez użytkownika (kontrola przed montażem):</strong> sprawdź wymiary wycięć ręcznych w <code>WSB-2</code> (<code>U 140 / R70</code> od tyłu), <code>WST</code> (<code>100 × 140</code> od prawej, pasek <code>31 mm</code> od góry), <code>SOP</code> (<code>U 170</code> od tyłu + podcięcie <code>25 × 25</code>), <code>SOT</code> (<code>Ø25</code> w <code>X=2850, Y=2180</code>) oraz <strong><code>SOD</code>: wycięcie <code>U</code> otwarte OD TYŁU (<code>170 / R85</code>, środek <code>120 mm</code> od tylnej krawędzi — <code>KU9-02</code>!) + podcięcie <code>25 × 25</code></strong>.',
            '<strong>Otwór <code>Ø160 mm</code> w <code>SOB-2</code> (do wykonania):</strong> przewierć środek CNC <code>Ø5</code> na wylot; wyosiuj płytkę cyrkla 3D <code>druk3d/cyrkiel_frezarka_fi160.stl</code> na frezie <code>Ø10 mm</code> tulejką <code>tulejka_centrujaca_frez10.stl</code>, przykręć do stopy frezarki, <strong>WYJMIJ tulejkę przed włączeniem!</strong> Włóż kołek <code>Ø5</code> z <code>1D.10</code> w gniazdo <code>R=75 mm</code> i wyfrezuj <code>Ø160</code> z obu stron (płyta podparta!), schodząc po <code>~3 mm</code> na przejście.',
            '<strong>Poszerzenie i pogłębienie konfirmatów (28 otworów):</strong> przelotowe <code>Ø5 → Ø7</code> poszerz wiertłem stopniowym <code>Maro 7 × 50</code> (<code>6.5a</code>) i pogłęb łby fazownikiem <code>10,4 mm</code> (<code>6.5b</code>) o <code>~0,5 mm</code> w <strong>4 formatkach</strong>: <code>SOB-2</code> (<code>10×</code>), <code>SOT</code> (<code>3×</code>), <code>WSB-2</code> (<code>9×</code>) i <code>WST</code> (<code>6×</code>) — dokładne pozycje i lista otworów, których <strong>NIE wolno ruszać</strong> (<code>24×</code> ślepe <code>Ø5</code> + <code>Ø3</code> + krawędzie <code>Ø4</code>), znajdują się na mapie poniżej: <a href="#otwory-powiekszenie"><strong>01B Mapa otworów Ø5 → Ø7</strong></a>.',
            '<strong>Pogłębienie <code>Ø8 × 35 → 85 mm</code> w <code>P1</code> i <code>P3</code>:</strong> złóż prowadnicę 3D <code>prowadnica_wiertla_8mm.stl</code> z <code>2× SKF 608-2Z</code> (<code>6.7</code>) + tuleją <code>34,1 mm</code>; naklej flagę z taśmy na wiertle <code>Drel Ø8 × 250</code> (<code>6.2</code>) dokładnie na <strong><code>140,0 mm</code></strong>; wsuń wiertło w otwór CNC do wycentrowania, zaciśnij ściskiem i pogłębiaj partiami.',
            '<strong>Rowki LED i impregnacja:</strong> wyfrezuj rowki <code>17,2 × 6 mm</code> (oś <code>39,1 mm</code> od krawędzi) w spodzie <code>P1</code> i <code>P3</code> (w tym przejście narożne <code>48,2 mm</code> w <code>P1</code>). Krawędzie wycięć przy okapie (<code>SOD</code>, <code>SOP</code>) i rowki zabezpiecz silikonem bezbarwnym lub lakierem.',
        ],
        tak_nie=(
            'Okleić dolne krawędzie <code>WSB-2, SOB-1, SOB-2, WST, SOT</code> (<code>1,68 mb</code> <code>H3710</code>) po przymiarce luzu <code>2,0 mm</code> pod sufitem PRZED skręceniem <code>WS</code>/<code>SO</code>; WYJĄĆ <code>tulejka_centrujaca_frez10.stl</code> przed włączeniem frezarki; frezować <code>Ø160</code> z obu stron po <code>~3 mm</code>; sprawdzić, czy wycięcie <code>U</code> w <code>SOD</code> jest otwarte <strong>OD TYŁU</strong> (<code>KU9-02</code>).',
            'NIE skręcać ani nie wieszać <code>WS</code>/<code>SO</code> z surowym wiórem od dołu nad parą z płyty; NIE włączać frezarki z założoną tulejką centrującą; NIE pogłębiać otworów w <code>P1</code>/<code>P3</code> z ręki bez prowadnicy 3D (zostaje tylko <code>5 mm</code> ścianki z każdej strony!).'
        ),
        extra_html=None,
    ),
    dict(
        num='02',
        title='Złożenie skrzyni otwartej WS (bez lewego boku)',
        subtitle='Składanie na podłodze + zdjęcie ramki kratki wentylacyjnej KR',
        parts=['WST', 'WSB-2', 'WSD', 'WSS', 'WSW'],
        hardware=['15× konfirmat 7×50 (1D.4)'],
        tools=['wkretarka', 'hex', 'sciski', 'mlotek'],
        bullets=[
            'Skręć na podłodze korpus <code>WS</code> bez lewego boku (lewą ścianką będzie później <code>SOB-2</code>): połącz <code>WST</code>, <code>WSB-2</code>, <code>WSD</code>, <code>WSS</code> i <code>WSW</code> <code>15×</code> konfirmatami <code>7 × 50 mm</code> (<code>1D.4</code>).',
            'Wszystkie łby konfirmatów na zewnętrznym licu <code>WSB-2</code> wpuść na <code>~0,5 mm</code> poniżej płaszczyzny płyty — po wsunięciu do ścianki po prawej zostaje tylko <code>2 mm</code> luzu!',
            'Zdejmij ramkę kratki wentylacyjnej <code>KR</code> na ściance po prawej — wystaje ok. <code>8 mm</code> i zahaczyłaby o bok <code>WSB-2</code> w trakcie wsuwania skrzyni.',
        ],
        tak_nie=None,
    ),
    dict(
        num='03',
        title='Ustawienie i wstępne zamocowanie WS po prawej (PRZED SO!)',
        subtitle='Swobodny dostęp z lewej strony przy mijaniu rury RU Ø130 i kotwieniu WST',
        parts=['WS (cała skrzynia)'],
        hardware=['4× Fischer DuoPower 8×65 (5.1)', '4× Domax CPW 6,0×100 TX30 (5.2a)', '4× M6 DIN 9021 (5.2b)', 'Bosch CYL-9 Ø8×250 (6.3)'],
        tools=['poziomica', 'udar', 'wkretarka', 'hex', 'miarka'],
        bullets=[
            '<strong>Kontrola wstępna (<code>KU9-07</code>):</strong> sprawdź poziomicą górną krawędź płytek, sufit (<code>M = 1156 mm</code>, luz <code>2 mm</code>) i pion ścianki po prawej. Ustaw na osłoniętym blacie tymczasową podporę na wysokości <strong><code>Y = 1511 mm</code></strong>.',
            '<strong>Wsuwanie <code>WS</code> od przodu (<code>-Z</code>):</strong> wsuń skrzynię po podporze — wycięcie <code>U</code> w <code>WSB-2</code> (<code>140 / R70</code>) oraz wycięcie <code>100 × 140</code> w <code>WST</code> mijają wystającą rurę <code>RU Ø130</code> (<code>Z = 32..162</code>, wystaje <code>115 mm</code> ze ścianki), a <code>WSS</code> i <code>WSW</code> przechodzą pod i nad rurą.',
            '<strong>Trasowanie i wiercenie (wolny dostęp z lewej!):</strong> ponieważ <code>SO</code> jeszcze nie wisi, zaznacz wygodnie <code>4</code> otwory przez plecy <code>WST</code> (oba górne na lewo od wycięcia <code>100 × 140</code>). Wysuń <code>WS</code>, wywierć otwory <code>H1 = 80–90 mm</code> (przez płytki/krawędź <strong>BEZ UDARU</strong> wiertłem <code>Bosch CYL-9 Ø8 × 250</code> <code>6.3</code>) i wbij <code>4× Fischer DuoPower 8 × 65</code> (<code>5.1</code>).',
            '<strong>Wstępne złapanie z luzem:</strong> wsuń <code>WS</code> ponownie i przykręć <code>4× Domax CPW 6,0 × 100 TX30</code> (<code>5.2a</code>) + podkładki <code>M6 DIN 9021</code> (<code>5.2b</code>), zostawiając <strong><code>~1</code> obrót luzu</strong> do idealnego zgrania z <code>SO</code> w kroku 05.',
        ],
        tak_nie=(
            'Wiercić <code>H1 = 80–90 mm</code> i wkręcać wyłącznie wkręty z pełnym gwintem <code>Domax CPW 6,0 × 100 TX30</code> (<code>5.2a</code>) + <code>M6 DIN 9021</code> (<code>5.2b</code>); zostawić <code>~1</code> obrót luzu do regulacji z <code>SO</code>.',
            'NIE używać wkrętów z frezem na trzpieniu ani zbyt krótkich <code>6 × 70</code>; NIE dociągać na sztywno przed spięciem z <code>SO</code> i kontrolą dystansu <code>≥ 2378,5 mm</code>.'
        ),
    ),
    dict(
        num='04',
        title='Złożenie szafki okapowej SO (na podłodze)',
        subtitle='Widoczny bok SOB-1 na mimośrodach Minifix B24 + kołkach Ø8×30, SOB-2 na konfirmatach',
        parts=['SOB-1', 'SOB-2', 'SOT', 'SOW'],
        hardware=['4× puszka Minifix 15/18 (1D.3)', '4× trzpień B24 (1D.2)', '4× kołek Ø8×30 (1D.8)', '9× konfirmat 7×50 (1D.4)', 'klej Wikol'],
        tools=['wkretarka', 'hex', 'sciski', 'mlotek', 'chemia'],
        bullets=[
            'W widoczny bok <code>SOB-1</code> wkręć <code>4×</code> krótkie trzpienie <code>Minifix B24</code> (<code>1D.2</code>) i wklej na <code>Wikol</code> <code>4×</code> kołki bukowe <code>Ø8 × 30 mm</code> (<code>1D.8</code>): <code>3</code> mimośrody + <code>2</code> kołki do <code>SOT</code>, <code>1</code> mimośród + <code>2</code> kołki do <code>SOW</code>.',
            'Włóż <code>4×</code> puszki <code>Minifix 15/18</code> (<code>1D.3</code>) w <code>SOT</code> i <code>SOW</code>, złóż z <code>SOB-1</code> i zaciągnij mimośrody.',
            'Przykręć prawy bok <code>SOB-2</code> (z gotowym otworem <code>Ø160</code>!) do <code>SOT</code> i <code>SOW</code> oraz <code>SOT</code> do <code>SOW</code> <code>9×</code> konfirmatami <code>7 × 50 mm</code> (<code>1D.4</code>) — łby od zewnątrz wpuszczone <code>~0,5 mm</code>. Półki <code>SOD</code>, <code>SOP</code> i front <code>F1</code> odłóż na później.',
        ],
        tak_nie=(
            'Wkręcać WYŁĄCZNIE krótkie trzpienie <strong><code>Minifix B24</code> (<code>1D.2</code>, <code>DrewmaxPulawy</code>)</strong> oraz kołki <strong><code>Ø8 × 30 mm</code> (<code>1D.8</code>)</strong>.',
            'BEZWZGLĘDNIE ODRZUCIĆ długie trzpienie <strong><code>B34</code></strong> z woreczka <code>eMFAH</code> (<code>1D.3</code>) oraz kołki <strong><code>Ø8 × 40</code> (<code>1D.16</code>)</strong> i <strong><code>Ø8 × 35</code> (<code>1D.7</code>)</strong> — przebiją widoczny bok <code>SOB-1</code>!'
        ),
    ),
    dict(
        num='05',
        title='Powieszenie SO, spięcie z WS i kontrola dystansu pod P1 + P3',
        subtitle='Przewód okapu przez Ø25 PRZED dosunięciem (KU9-06) + kontrola ≥ 2378,5 mm',
        parts=['SO (szkielet)', 'WS (już na ścianie)'],
        hardware=['4× konfirmat 7×50 (1D.4)', '4× DuoPower 8×65 (5.1)', '4× Domax CPW 6,0×100 (5.2a)', '4× M6 DIN 9021 (5.2b)', 'przelotka Ø25 3D'],
        tools=['poziomica', 'miarka', 'udar', 'wkretarka', 'hex'],
        bullets=[
            '<strong><code>KU9-06</code> (PRZED dosunięciem!):</strong> przełóż przewód zasilający okap wraz z przelotką 3D przez otwór <code>Ø25</code> w plecach <code>SOT</code> zanim dosuniesz korpus <code>SO</code> do ściany głównej!',
            'Dosuń <code>SO</code> do <code>WS</code> na tymczasowej podporze (<code>Y = 1511 mm</code>) i zepnij oba korpusy <code>4×</code> konfirmatami <code>7 × 50 mm</code> (<code>1D.4</code>) wkręcanymi od środka <code>SO</code> (<code>SOB-2 → WSD</code> i <code>SOB-2 → WSS</code>, łby wpuszczone <code>0,5 mm</code>).',
            '<strong>KONTROLA KRYTYCZNA:</strong> zmierz odległość od lewej ściany wnęki (<code>X = 0</code>) do zewnętrznego lica <code>SOB-1</code> — musi wynosić <strong><code>≥ 2378,5 mm</code></strong> (lub przyłóż na sucho półki <code>P1 + P3</code> na krawędzi płytek)!',
            'Zaznacz i wywierć <code>4×</code> kotwy przez <code>SOT</code> (<code>2</code> ok. <code>40 mm</code> pod wieńcem <code>SOW</code>, <code>2</code> nisko nad <code>SOD</code> ok. <code>Y = 1830</code> — <strong>omijając pion rury <code>X = 2571–2741</code> i linię przewodu <code>X = 2850</code>!</strong>), osadź <code>4× DuoPower 8 × 65</code> (<code>5.1</code>) i przykręć <code>4× Domax CPW 6,0 × 100</code> (<code>5.2a</code>) + <code>M6 DIN 9021</code> (<code>5.2b</code>).',
            'Dociągnij ostatecznie <code>4</code> kotwy w <code>WST</code> i załóż z powrotem ramkę kratki wentylacyjnej <code>KR</code> (zostaje <code>6 mm</code> luzu).',
        ],
        tak_nie=(
            'Przełożyć przewód z przelotką przez <code>Ø25</code> w <code>SOT</code> PRZED dosunięciem <code>SO</code>; zmierzyć <strong><code>≥ 2378,5 mm</code></strong> do <code>SOB-1</code> przed ostatecznym dokręceniem kotew.',
            'NIE dosuwać <code>SO</code> bez przełożenia przewodu zasilającego (<code>KU9-06</code>); NIE wiercić kotew <code>SOT</code> na linii przewodu <code>X = 2850</code> ani za pionem rury <code>X = 2571–2741</code>!'
        ),
    ),
    dict(
        num='06',
        title='Kanał okapu spiro Ø150 + redukcja 150/125 (PRZED okapem!)',
        subtitle='KU9-01: składanie od prawej do lewej + tłumienie Alubutyl 2 mm + taśma FIXO TMP',
        parts=['Redukcja 3D 150/125', 'Rura spiro Ø150', 'Kolano 90°', '2× Kolano 15° + mufa'],
        hardware=['Alubutyl 2 mm (3.1)', 'Pianka K6s 6 mm (3.2)', 'EPDM 4×30 (3.3)', 'spiro 4.1–4.4', 'FIXO TMP (4.7)', 'FIXO alu (4.8)', 'Ø4,0×16 podkł. (5.7b)', 'IPA (6.16)'],
        tools=['nozyce', 'chemia', 'wkretarka', 'druk3d'],
        bullets=[
            '<strong>Przygotowanie tłumienia:</strong> odtłuść wszystkie rury i kształtki <code>IPA 99,9%</code> (<code>6.16</code>) i oklej matą <code>Alubutyl 2 mm</code> (<code>3.1</code>, docisnąć wałkiem). Korpus wydrukowanej redukcji 3D <code>druk3d/redukcja_150_125.stl</code> owiń z zewnątrz <code>Alubutylem 2 mm</code> — pamiętaj: <strong>płaska strona (<code>-Y</code>) do ściany głównej <code>WST</code></strong>!',
            '<strong>Montaż od prawej do lewej (<code>KU9-01</code>):</strong> <strong>(1)</strong> Wsuń redukcję <code>150/125</code> wąskim końcem <code>Ø125</code> w rurę ze ścianki (<code>+X</code>, uszczelnij taśmą <code>FIXO</code> <code>4.8</code> / opcjonalnie <code>1</code> zwój <code>Scapa 2501</code> <code>6.15</code>). <strong>(2)</strong> Przełóż poziomy odcinek <code>spiro Ø150</code> (<code>4.3</code>) przez otwór <code>Ø160</code> w <code>SOB-2</code> na szeroki króciec redukcji (w samym otworze przerwij izolację i wklej płaski pasek <code>EPDM</code> <code>3.3</code>).',
            '<strong>(3)</strong> Wsuń kolano tłoczone <code>90° Ø150</code> (<code>4.4</code>) w lewy koniec odcinka poziomego. <strong>(4)</strong> Złóż pion z parą kolan <code>15°</code> (<code>4.1</code>) na mufie <code>Ø150</code> (<code>4.2</code>, para obrócona w poziomie o <code>~20–30°</code>) i krótkim odcinkiem pod króciec okapu; docięty pion wsuń od dołu (<code>+Y</code>) na kolano <code>90°</code>.',
            '<strong>Podwieszenie pionu (<code>KU9-04</code>):</strong> złap pion luźno stalową taśmą perforowaną <code>FIXO TMP</code> (<code>4.7</code>) wyłożoną paskiem <code>EPDM</code> (<code>3.3</code>), przykręconą do <code>SOT</code> wkrętami podkładkowymi <code>Ø4,0 × 16</code> (<code>5.7b</code>) — w strefie <code>16,5 mm</code> za rurą nie klej pianki <code>6 mm</code>.',
        ],
        tak_nie=(
            'Składać cały kanał <strong>PRZED</strong> okapem od prawej do lewej (<code>1→2→3→4</code>); na górnym łuku poziomej rury <code>Ø150</code> pod wieńcem <code>SOW</code> dać <strong>SAM <code>Alubutyl 2 mm</code></strong> (luz tylko <code>8 mm</code>!); w skrzynce <code>WS</code> i strefie <code>SOD</code> bez pianki <code>6 mm</code>.',
            'NIE montować okapu przed kanałem (zabraknie <code>~50 mm</code> skoku na nyplach — <code>KU9-01</code>!); NIE kleić pianki <code>K6s 6 mm</code> (<code>3.2</code>) na górę rury pod <code>SOW</code> ani za pionem w strefie <code>16,5 mm</code>.'
        ),
    ),
    dict(
        num='07',
        title='Okap Ciarko DUO 55 od dołu (KU9-01, KU9-05)',
        subtitle='Wibroizolacja z litej gumy EPDM 3 mm + nasunięcie króćca Ø148,5 w wiszący kanał',
        parts=['Okap Ciarko DUO 55'],
        hardware=['Alubutyl 2 mm (3.1)', 'Lita guma EPDM 3,0 mm 65 ShA (3.4)', '4× Ø4,0×20 podkładkowy (5.7a)', 'Scapa 2501 (6.15)', 'FIXO alu (4.8)', '3× Wago 221'],
        tools=['wkretarka', 'chemia', 'nozyce'],
        bullets=[
            'Odtłuść obudowę okapu <code>IPA</code> (<code>6.16</code>) i naklej pasy <code>Alubutylu 2 mm</code> (<code>3.1</code>) na płaskie ścianki korpusu — z dala od otworów wentylacyjnych silnika/elektroniki, tabliczki znamionowej i otworów montażowych.',
            '<strong><code>KU9-05</code>:</strong> wytnij z arkusza litej gumy <code>EPDM 3,0 mm 65 ShA</code> (<code>3.4</code>) <code>4</code> sfazowane dystanse boczne (maks. <code>3–3,5 mm</code>, aby okap wszedł w <code>516 mm</code> światła <code>SO</code>) oraz <code>4</code> małe podkładki pod łby wkrętów; przyklej dystanse do boków okapu.',
            'Wsuń okap od dołu (<code>+Y</code>) między <code>SOB-1</code> i <code>SOB-2</code>, trafiając króćcem <code>Ø148,5</code> w wiszący odcinek rury <code>Ø150</code>. Przykręć <code>4×</code> wkrętem podkładkowym <code>Ø4,0 × 20</code> (<code>5.7a</code>) z podkładkami <code>EPDM 3 mm</code> pod łbami w pilotach CNC <code>Ø3 × 5</code>.',
            'Dociągnij taśmę perforowaną <code>FIXO TMP</code> na pionie. Uszczelnij styk króćca okapu z rurą <code>Ø150</code> taśmą samowulkanizującą <strong><code>Scapa 2501</code> (<code>6.15</code>) + zbrojoną taśmą alu <code>FIXO</code> (<code>4.8</code>)</strong>. Podłącz zasilanie w puszce nad <code>SOP</code> na złączki <code>Wago</code> (<code>L, N, PE</code>).',
        ],
        tak_nie=(
            'Użyć litej gumy <strong><code>EPDM 3,0 mm</code> (<code>3.4</code>)</strong> na dystanse i podkładki pod <code>4× Ø4,0 × 20</code> (<code>5.7a</code>); króciec uszczelnić <strong><code>Scapa 2501</code> (<code>6.15</code>) + <code>FIXO</code> (<code>4.8</code>)</strong>.',
            'NIE dawać dystansów <code>> 3,5 mm</code> (zablokują wsuwanie okapu w <code>516 mm</code>!); <strong>BEZ stalowej opaski <code>FIXO</code> (<code>4.9</code>)</strong> (zamek koliduje z <code>SOD</code>!) i <strong>BEZ blachowkrętów</strong> w króćcu!'
        ),
    ),
    dict(
        num='08',
        title='Półki na podpórkach (SOD, SOP, WSP-1, WSP-2)',
        subtitle='Rozróżnienie 4× prostych kołków 1D.10 (SOD) od 12× łopatkowych 1D.11 (SOP, WSP)',
        parts=['SOD', 'SOP', 'WSP-1', 'WSP-2'],
        hardware=['4× proste kołki Ø5 (1D.10)', '12× podpórki łopatkowe z otworem (1D.11)', '12× wkręt Ø3,0×12 (5.11)'],
        tools=['wkretarka', 'mlotek'],
        bullets=[
            '<strong>Wyjmowana półka <code>SOD</code> tuż nad okapem:</strong> włóż <code>4×</code> <strong>proste kołki metalowe <code>Ø5</code> (<code>1D.10</code>, bez łopatki i bez wkrętów)</strong> w otwory w <code>SOB-1</code> i <code>SOB-2</code> (zostaje <code>7,5 mm</code> bezpiecznego luzu nad <code>Alubutylem</code> okapu).',
            '<strong><code>KU9-02</code>:</strong> wsuń <code>SOD</code> od przodu (<code>-Z</code>) na proste kołki — wycięcie <code>U</code> (<code>170 / R85</code>) otwarte <strong>OD TYŁU</strong> obejmie rurę <code>Ø150</code> bez kolizji, a oklejona krawędź zostanie z przodu. Nie przykręcaj <code>SOD</code> (serwisowa).',
            '<strong>Półki <code>SOP</code>, <code>WSP-1</code> i <code>WSP-2</code>:</strong> włóż <code>12×</code> <strong>podpórek łopatkowych <code>Ø5</code> z otworem (<code>1D.11</code>)</strong>, ułóż półki (w <code>SOP</code> sprawdź luz wokół obróconego pionu — w razie potrzeby poszerz wycięcie <code>U</code> o <code>15–20 mm</code> w prawo!) i przykręć od spodu wkrętami <code>Ø3,0 × 12</code> (<code>5.11</code>).',
        ],
        tak_nie=(
            'Pod <code>SOD</code>: WYŁĄCZNIE <strong><code>4×</code> proste kołki <code>1D.10</code> (BEZ wkrętów)</strong>; pod <code>SOP</code>, <code>WSP-1</code>, <code>WSP-2</code>: <strong><code>12×</code> podpórek łopatkowych <code>1D.11</code> + <code>Ø3,0 × 12</code> (<code>5.11</code>)</strong>.',
            'NIE wkładać łopatkowych <code>1D.11</code> pod <code>SOD</code> (dolne ramię zabiera luz nad okapem!); NIE przykręcać <code>SOD</code> na stałe.'
        ),
    ),
    dict(
        num='09',
        title='Zaślepka skrzynki WSZ',
        subtitle='Przymiarka zatrzasków nad rurą + listwa 10×10 PET-G + linka zabezpieczająca nad płytą',
        parts=['WSZ', 'Listwa oporowa 10×10×254 PET-G'],
        hardware=['2× zatrzask ATM PG-040-T1 (1D.14)', '1× linka 20 cm (1D.15)', 'wkręty Ø3,5×15 (5.5b)', 'klej Mamut'],
        tools=['wkretarka', 'chemia', 'miarka', 'druk3d'],
        bullets=[
            '<strong>Przymiarka na sucho:</strong> sprawdź ułożenie <code>2×</code> krótkich zatrzasków push-to-open <code>ATM PG-040-T1</code> (<code>1D.14</code>, korpus <code>49 mm</code>) pod wieńcem <code>WSW</code> nad łukiem rury <code>Ø150</code> (prześwit <code>~51,5 mm</code> — przymiarka przed klejeniem wg <code>KU6-08</code>).',
            'Przyklej listwę oporową <code>10 × 10 × 254 mm</code> <code>PET-G</code> na dnie skrzynki <code>WSS</code> klejem <code>Mamut</code> (cofnięcie dobrane na przymiarce pod skok zatrzasku).',
            'Przykręć oba zatrzaski wkrętami <code>Ø3,5 × 15</code> (<code>5.5b</code>) oraz zamocuj <strong>linkę zabezpieczającą <code>20 cm</code> (<code>1D.15</code>)</strong> między spodem <code>WSW</code> a tyłem <code>WSZ</code> (chroni płytę indukcyjną przed upadkiem zaślepki!). Osadź <code>WSZ</code>.',
        ],
        tak_nie=None,
    ),
    dict(
        num='10',
        title='Front F1 (push-to-open)',
        subtitle='Prowadniki mimośrodowe 173H7100 + zawiasy 70T3550.TL bez sprężyny + TIP-ON',
        parts=['F1 (1151 × 549)'],
        hardware=['3× zawias Blum 70T3550.TL (1A.2)', '3× prowadnik 173H7100 (1B.5)', '1× TIP-ON 956.1004 + 956.1201 (1E.2)', '6× Ø4,0×16 (5.4)', '8× Ø3,5×15 (5.5b)'],
        tools=['wkretarka', 'miarka'],
        bullets=[
            'W prawym boku <code>SOB-2</code> (piloty CNC <code>Ø3 × 12 mm</code> na wysokościach <code>Y = 1850, 2210, 2563,5</code>) przykręć <code>3×</code> prowadniki <strong>mimośrodowe <code>Blum 173H7100</code> (<code>1B.5</code>)</strong> wkrętami <code>Ø4,0 × 16 mm</code> (<code>5.4</code>).',
            'W puszki frontu <code>F1</code> przykręć <code>3×</code> zawiasy bez sprężyny <code>Blum 70T3550.TL</code> (<code>1A.2</code>) wyłącznie krótkimi wkrętami <strong><code>Ø3,5 × 15 mm</code> (<code>5.5b</code>)</strong>.',
            'Na wewnętrznym licu <code>SOB-1</code> na wysokości ok. <code>Y = 1850 mm</code> przykręć adapter <code>956.1201</code> wkrętami <code>Ø3,5 × 15</code> (<code>5.5b</code>) i wepnij krótki <code>TIP-ON 956.1004</code> (<code>1E.2</code>); płytkę magnetyczną na froncie <code>F1</code>.',
            'Zepnij <code>F1</code> na prowadniki i wyreguluj szczelinę front–korpus na <strong><code>2,0–2,5 mm</code></strong> (do <code>2,5–3 mm</code> dla pewnego odbicia przy lekkim nacisku).',
        ],
        tak_nie=(
            'W <code>SOB-2</code> montować wyłącznie prowadniki <strong>mimośrodowe <code>173H7100</code> (<code>1B.5</code>)</strong> wkrętami <code>Ø4,0 × 16</code> (<code>5.4</code>), a we front <code>F1</code> krótkie <strong><code>Ø3,5 × 15</code> (<code>5.5b</code>)</strong>.',
            'ODRZUCIĆ prowadniki fasolkowe <strong><code>173L6100</code></strong> z pudełek zawiasów pralni (<code>1C.1</code>)! NIE wkręcać we front <code>F1</code> wkrętów <code>≥ 16 mm</code> (ryzyko wybrzuszenia/przebicia lica!).'
        ),
    ),
    dict(
        num='11',
        title='Pręty M8 pod półkę LED (P1, P3)',
        subtitle='Kotwa chemiczna 300 ml + stalowy wyciskacz Yato YT-6753 + półki jako szablon',
        parts=['P1 (szablon)', 'P3 (szablon)'],
        hardware=['8× pręt M8×160 kl. 8.8 (z 2×1 m, 5.3)', 'kotwa chemiczna 300 ml', 'wyciskacz Yato YT-6753 (6.12)'],
        tools=['udar', 'poziomica', 'wyciskacz', 'miarka'],
        bullets=[
            'Dotnij szlifierką <code>8×</code> odcinków po <code>160 mm</code> wyłącznie z prętów gwintowanych <strong><code>M8 kl. 8.8</code> (<code>5.3</code>, <code>StaloweABC</code>)</strong> i lekko sfazuj końce.',
            'Wywierć laserem w jednej linii <code>8×</code> otworów <code>Ø10 × 80 mm</code>: <code>3</code> w ścianie lewej (<code>Z = 150, 400, 650</code>) oraz <code>5</code> w ścianie głównej (<code>X = 550, 970, 1390, 1810, 2230</code> — skrajny prawy <strong><code>148 mm</code> na lewo od <code>SOB-1</code></strong>). Ponieważ otwory są <code>4 mm</code> nad płytkami, <strong>zaczynaj bez udaru i osłoń krawędź płytek!</strong>',
            'Ogrzej kartusz kotwy chemicznej <code>300 ml</code> do <strong><code>20–25°C</code></strong> i wyciskaj stalowym wyciskaczem <strong><code>Yato YT-6753</code> (<code>6.12</code>)</strong>. Dokładnie wydmuchaj i wyszczotkuj pył z otworów przed podaniem żywicy.',
            'Owiń końce prętów od strony półek taśmą malarską (łatwiejsze zdjęcie!), włóż pręty w <code>P1</code> i <code>P3</code> i wsuń półki jako szablony w żywicę. <strong>Wyrównaj górne lica <code>P1</code> i <code>P3</code> przed związaniem żywicy!</strong> Po związaniu ostrożnie zdejmij półki.',
        ],
        tak_nie=(
            'Użyć wyłącznie prętów <strong><code>M8 kl. 8.8</code> (<code>5.3</code>)</strong>, ogrzać kotwę do <code>20–25°C</code> i używać stalowego <code>Yato YT-6753</code> (<code>6.12</code>); startować <code>Ø10</code> bez udaru.',
            'NIE używać miękkich prętów <code>kl. 4.8</code> ani plastikowego wyciskacza; NIE zostawiać nierównego uskoku między <code>P1</code> i <code>P3</code> do zastygnięcia żywicy.'
        ),
    ),
    dict(
        num='12',
        title='Półki P1 i P3 + profile MasterLED (KU9-03)',
        subtitle='Najpierw montaż półek i łączników, DOPIERO POTEM wciskanie profili LED od spodu!',
        parts=['P1 (804 × 400)', 'P3 (1978 × 200)'],
        hardware=['3× Ø4,0×40 (5.10)', '2× łącznik płaski 120×20 (5.13d)', '8× Ø3,5×12 (5.8)', '6× profil MasterLED 1 m (2.1)', 'taśma PAUTIX COB CCT 24V', 'silikon'],
        tools=['wkretarka', 'pila', 'lutownica', 'druk3d', 'chemia'],
        bullets=[
            '<strong><code>KU9-03</code> (KRYTYCZNE):</strong> <strong>NIE wciskaj profili <code>MasterLED</code> przed nasunięciem półek!</strong> Profil z <code>P3</code> wchodzi <code>48 mm</code> pod <code>P1</code> i zablokowałby ruch nasuwania.',
            'Ułóż kabel <code>24V</code> w rowku <code>P1</code> przy ścianie lewej, nasuń <code>P1</code> (<code>-X</code>) na <code>3</code> pręty <code>M8</code> i przykręć koniec przy słupku od wnętrza słupka z piekarnikiem <code>3×</code> wkrętem <code>Ø4,0 × 40</code> (<code>5.10</code>) — <strong>WYŁĄCZNIE w strefie <code>X ≤ 335 mm</code> od lewej ściany (poza rowkiem <code>MasterLED</code> <code>X = 352,3–369,5 mm</code>!)</strong>.',
            'Nasuń <code>P3</code> (<code>-Z</code>) na <code>5</code> prętów <code>M8</code>, zepnij styk <code>P1 / P3</code> od spodu <code>2×</code> łącznikiem płaskim <code>120 × 20</code> (<code>5.13d</code> + <code>Ø3,5 × 12</code> <code>5.8</code>, w strefach <code>Z ≈ 50</code> i <code>110 mm</code> poza rowkiem LED) i zasilikonuj styk <code>P3 / SOB-1</code>.',
            '<strong>DOPIERO TERAZ od spodu:</strong> dotnij profile <code>MasterLED</code> (<code>2.1</code>) pod <code>45°</code> w skrzynce uciosowej 3D piłą kabłąkową, wklej taśmę <code>PAUTIX COB CCT 24V</code>, zlutuj narożniki <code>90°</code> cienkim przewodem <code>3-żyłowym</code> (pasek izolacji pod lutem!), wciśnij profile od spodu w rowki i zatrzaśnij mleczny klosz.',
        ],
        tak_nie=(
            'Nasunąć najpierw <code>P1</code> (wkręty <code>5.10</code> tylko dla <strong><code>X ≤ 335 mm</code></strong>) i <code>P3</code>, spiąć <code>2× 120×20</code> (<code>5.13d</code>), a profile <code>MasterLED</code> wcisnąć od spodu <strong>NA KOŃCU</strong> (<code>KU9-03</code>).',
            'NIE wciskać profili przed montażem półek; NIE wkręcać <code>Ø4,0 × 40</code> w pobliżu rowka LED <code>X = 352,3–369,5 mm</code>; NIE stosować klikanych złączek <code>COB</code> (nie mieszczą się pod kloszem!).'
        ),
        extra_html='''
        <div class="note-card">
          <div class="note-title">PO MONTAŻU MEBLI: 6 FRONTÓW SZUFLAD IKEA METOD (USŁOJENIE 21a–21c / 22a–22c) + GAŁKI</div>
          <p>Płyty <code>21928081</code> zawierają również <code>6</code> frontów <code>IKEA METOD</code> (<code>597 mm</code> szer., ciągłość usłojenia pionowego: kolumna 1 = <code>usłojenie 21a</code> <code>142</code> / <code>21b</code> <code>397</code> / <code>21c</code> <code>397</code>; kolumna 2 = <code>usłojenie 22a</code> <code>197</code> / <code>22b</code> <code>197</code> / <code>22c</code> <code>397</code>) z gotowymi nawiertami CNC <code>Ø5 × 12</code> pod zaczepy <code>MAXIMERA</code>. Przed wyjazdem do <code>IKEA Katowice</code> po <code>6×</code> gałki (<code>S.2</code>, śruba <code>M4</code> pod <code>18 mm</code>) sprawdź w pudełkach <code>MAXIMERA</code> obecność <code>12</code> zaczepów frontów; wierć otwory pod gałki przez szablon narożny 3D.</p>
        </div>
        ''',
    ),
]


# ---------- Paczki OKUCIA-01 dla Kuchni ----------
OKUCIA_ROWS = [
    ('1A.2', 'Blum 70T3550.TL (zawias 110° bez sprężyny, F1)', '3 szt.', 'Krok 10', 'We front F1 wyłącznie krótkie Ø3,5×15 (5.5b)'),
    ('1B.5', 'Blum 173H7100 (prowadnik 0 mm mimośród, F1)', '3 szt.', 'Krok 10', 'TAK ✓ — ODRZUCIĆ fasolkowe 173L6100 z 1C.1!'),
    ('1D.2', 'Trzpień Häfele Minifix B24 (Ø5×11 mm)', '4 szt.', 'Krok 04', 'TAK ✓ — użyć zamiast długich B34 z 1D.3!'),
    ('1D.3', 'Puszka Häfele Minifix 15/18 (eMFAH)', '4 szt.', 'Krok 04', 'UWAGA PUŁAPKA: dołączone B34 ODRZUCIĆ!'),
    ('1D.4', 'Konfirmat Häfele 7,0 × 50 mm', '28 szt.', 'Krok 02, 04, 05', 'Łby w WSB-2 i SOB-2 wpuścić 0,5 mm (6.5b)'),
    ('1D.8', 'Kołek bukowy Ø8 × 30 mm (Global-service)', '4 szt.', 'Krok 04', 'TAK ✓ — ODRZUCIĆ 8×40 (1D.16) i 8×35 (1D.7)!'),
    ('1D.10', 'Podpórka kołkowa metalowa Ø5 mm (prosta)', '4 szt.', 'Krok 01, 08', 'Wyłącznie pod wyjmowaną SOD (BEZ wkrętów) + 1× cyrkiel'),
    ('1D.11', 'Podpórka łopatkowa Ø5 mm z otworem', '12 szt.', 'Krok 08', 'Wyłącznie pod SOP, WSP-1, WSP-2 (+ Ø3,0×12 z 5.11)'),
    ('1D.14', 'Odbojnik krótki ATM PG-040-T1 (49 mm)', '2 szt.', 'Krok 09', 'Pod WSW za WSZ (przymiarka na sucho nad rurą!)'),
    ('1D.15', 'Linka zabezpieczająca 20 cm (WSZ)', '1 szt. (+1)', 'Krok 09', 'Łączy WSZ ze spodem WSW (nad płytą indukcyjną)'),
    ('1E.2', 'Blum TIP-ON krótki 956.1004 + 956.1201', '1 kpl.', 'Krok 10', 'Na SOB-1 ok. Y=1850 (Ø3,5×15 z 5.5b)'),
    ('2.1', 'Profil MasterLED wpuszczany czarny 1 m 12 mm', '6 szt.', 'Krok 12', 'Wciskać od spodu PO nasunięciu P1 i P3 (KU9-03!)'),
    ('3.1–3.3', 'Alubutyl AB-2 2 mm + K6s 6 mm + EPDM 4×30', '5+2+1', 'Krok 06, 07', 'Pod SOW i w WS bez pianki K6s — sam Alubutyl!'),
    ('3.4', 'Płyta gumowa LITA EPDM 3,0 mm 65 ShA', '2 ark.', 'Krok 07', 'Dystanse boczne okapu (≤3–3,5 mm) + 4 podkładki'),
    ('4.1–4.4', 'Spiro Ø150 WALTER (2×15°, 2× mufa, 1,5 m, 90°)', '1 kpl.', 'Krok 06', 'Składać od prawej do lewej PRZED okapem (KU9-01)'),
    ('4.6 (3D)', 'Redukcja asymetryczna 150/125 PET-G (druk 3D)', '1 szt.', 'Krok 06', 'druk3d/redukcja_150_125.stl — płaska strona -Y do WST'),
    ('4.7–4.8', 'Taśma FIXO TMP 0,6×17 + alu zbrojona FIXO', '1 + 1', 'Krok 06, 07', 'BEZ opaski 4.9 na króćcu okapu!'),
    ('5.1–5.2b', 'DuoPower 8×65 + Domax CPW 6×100 + M6 DIN 9021', '8 kpl.', 'Krok 03, 05', '4× WST + 4× SOT (pełny gwint bez frezu, H1=80–90)'),
    ('5.3', 'Pręt gwintowany M8×1000 kl. 8.8 (StaloweABC)', '2 szt.', 'Krok 11', '8 odcinków po 160 mm (NIE miękka kl. 4.8!)'),
    ('5.4 / 5.5b', 'Wkręty Ø4,0×16 (prowadniki) + Ø3,5×15 (F1/WSZ)', 'pula', 'Krok 09, 10', 'Ø4×16 w piloty Ø3×12; Ø3,5×15 we front F1'),
    ('5.7a / 5.7b', 'Wkręty podkładkowe Ø4,0×20 (okap) + Ø4,0×16 (TMP)', 'pula', 'Krok 06, 07', '4× 5.7a w boki okapu z EPDM; 5.7b taśma FIXO TMP'),
    ('5.8 / 5.10 / 5.11', 'Ø3,5×12 (120×20) + Ø4,0×40 (P1) + Ø3,0×12 (1D.11)', 'pula', 'Krok 08, 12', '5.10 w P1 wyłącznie dla X ≤ 335 mm!'),
    ('5.13d', 'Wąski łącznik płaski 120×20 LR5', '2 szt. (+2)', 'Krok 12', 'Spina styk P1/P3 od spodu (Z≈50 i 110)'),
    ('6.2 / 6.3 / 6.5', 'Drel Ø8×250 + CYL-9 Ø8×250 + Maro 7×50 + 10,4', '1 kpl.', 'Krok 01, 03, 05', 'CYL-9 kafelki BEZ UDARU; Drel z prowadnicą 3D'),
    ('6.7 / 6.12 / 6.15 / 6.16', 'SKF 608-2Z + YT-6753 + Scapa 2501 + IPA 99,9%', '1 kpl.', 'Krok 01, 06, 07, 11', 'YT-6753 pod ogrzaną kotwę 300 ml; Scapa na króciec'),
]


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


INV_PIECE_LABELS = {
    'SOB': ['SOB-1', 'SOB-2'],
    'WSP': ['WSP-1', 'WSP-2'],
}

METOD_ROWS = [
    ('FM1', 'usłojenie 21a (kolumna 1, góra)', '597', '142', '1', 'ABS dookoła', '4 otw. Ø5×12 (Tył)'),
    ('FM2', 'usłojenie 21b (kolumna 1, środek)', '597', '397', '1', 'ABS dookoła', '12 otw. Ø5×12 (Tył)'),
    ('FM3', 'usłojenie 21c (kolumna 1, dół)', '597', '397', '1', 'ABS dookoła', '12 otw. Ø5×12 (Tył)'),
    ('FM4', 'usłojenie 22a (kolumna 2, góra)', '597', '197', '1', 'ABS dookoła', '8 otw. Ø5×12 (Tył)'),
    ('FM5', 'usłojenie 22b (kolumna 2, środek)', '597', '197', '1', 'ABS dookoła', '8 otw. Ø5×12 (Tył)'),
    ('FM6', 'usłojenie 22c (kolumna 2, dół)', '597', '397', '1', 'ABS dookoła', '12 otw. Ø5×12 (Tył)'),
]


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


def build_inventory_html(formatki, otwory, podsum):
    hmap = count_holes_by_prefix(otwory)
    f_rows = []
    for r in formatki:
        kod = r['KOD']
        szt = r['SZT']
        qty = int(szt)
        dl = r['DL']
        sz = r['SZ']
        okl = r['OKLEINA'] or '—'
        h_cnt = hmap.get(kod, 0)
        if kod == 'F1':
            h_txt = '3 puszki Ø35'
        else:
            h_txt = '%d otw.' % h_cnt if h_cnt else 'brak CNC'
        cb_td = _inv_checkboxes_cell('b18', kod, qty)
        f_rows.append(
            '<tr data-inv-row="b18:%s">%s<td><strong>%s</strong></td><td>%s</td><td><code>%s × %s</code></td>'
            '<td class="num">%s</td><td>%s</td><td>%s</td></tr>'
            % (esc(kod), cb_td, esc(kod), esc(r['NAZWA']), esc(dl), esc(sz), esc(szt), esc(okl), esc(h_txt))
        )

    m_rows = []
    for kod, nazwa, dl, sz, szt, okl, h_txt in METOD_ROWS:
        cb_td = _inv_checkboxes_cell('bmetod', kod, int(szt))
        m_rows.append(
            '<tr data-inv-row="bmetod:%s">%s<td><strong>%s</strong></td><td>%s</td><td><code>%s × %s</code></td>'
            '<td class="num">%s</td><td>%s</td><td>%s</td></tr>'
            % (esc(kod), cb_td, esc(kod), esc(nazwa), esc(dl), esc(sz), esc(szt), esc(okl), esc(h_txt))
        )

    o_rows = []
    for kod, nazwa, ilosc, gdzie, uwaga in OKUCIA_ROWS:
        is_warn = any(w in uwaga for w in ('ODRZUCIĆ', 'PUŁAPKA', 'BEZ ', 'NIE ', 'KU9-'))
        cls = ' class="row-warn"' if is_warn else ''
        cb_td = _inv_checkboxes_cell('hw', kod, 1)
        o_rows.append(
            '<tr data-inv-row="hw:%s"%s>%s<td><code>%s</code></td><td>%s</td><td class="num">%s</td><td>%s</td><td>%s</td></tr>'
            % (esc(kod), cls, cb_td, esc(kod), esc(nazwa), esc(ilosc), esc(gdzie), esc(uwaga))
        )

    tot_b18 = podsum['formatki']['sztuki']
    tot_m = len(METOD_ROWS)
    tot_hw = len(OKUCIA_ROWS)

    return '''
    <section id="inwentarz" class="inv-section">
      <div class="section-head">
        <h2>Inwentarz przed startem — Kuchnia (Egger H3710 Orzech Carini 18 mm)</h2>
        <div class="inv-meta">
          <span><strong>%d</strong> formatek korpus/front (<code>%.2f m²</code>) + <code>%d</code> frontów METOD</span>
          <span><strong>%d</strong> konfirmatów <code>7×50</code></span>
          <span><strong>%d</strong> Minifix <code>B24</code> + <strong>%d</strong> kołków <code>Ø8×30</code></span>
          <span><strong>%d</strong> otworów CNC (<code>%d</code> kolizji)</span>
        </div>
        <div class="inv-toolbar">
          <div class="inv-toolbar-stats">
            <span id="inv-prog-boards" class="inv-prog-pill">Przyniesiono płyt: 0 / %d szt. (+ METOD: 0/%d)</span>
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
          <summary>1. Formatki z <code>wyniki/formatki.csv</code> (%d pozycji / %d szt.) <span class="inv-sum-badge" id="inv-sum-b18">0 / %d szt.</span></summary>
          <div class="tbl-wrap">
            <table>
              <thead><tr><th>PRZYNIESIONE</th><th>KOD</th><th>ELEMENT</th><th>DL × SZ (MM)</th><th>SZT</th><th>OKLEINA</th><th>OTWORY CNC</th></tr></thead>
              <tbody>%s</tbody>
            </table>
          </div>
        </details>
        <details open>
          <summary>1b. Fronty szuflad IKEA METOD z dostawy <code>21928081</code> (%d szt. — usłojenie przechodzące) <span class="inv-sum-badge" id="inv-sum-bmetod">0 / %d szt.</span></summary>
          <div class="tbl-wrap">
            <table>
              <thead><tr><th>PRZYNIESIONE</th><th>KOD</th><th>ELEMENT</th><th>DL × SZ (MM)</th><th>SZT</th><th>OKLEINA</th><th>OTWORY CNC</th></tr></thead>
              <tbody>%s</tbody>
            </table>
          </div>
        </details>
        <details open>
          <summary>2. Paczki okuć i materiałów <code>OKUCIA-01</code> (z zaznaczeniem pułapek!) <span class="inv-sum-badge" id="inv-sum-hw">0 / %d</span></summary>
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
        tot_b18,
        podsum['formatki']['m2'],
        tot_m,
        podsum['laczniki']['konfirmaty'],
        4,
        podsum['laczniki']['kolki'],
        podsum['otwory_lacznie'],
        podsum['kolizje_otworow'],
        tot_b18,
        tot_m,
        tot_hw,
        podsum['formatki']['pozycje'],
        tot_b18,
        tot_b18,
        '\n'.join(f_rows),
        tot_m,
        tot_m,
        '\n'.join(m_rows),
        tot_hw,
        '\n'.join(o_rows),
    )


def render_step_card(model, idx, step, extra_override=None):
    iso_svg = build_kuchnia_iso(model, idx)
    lupka_html = kuchnia_lupka(idx)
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
.hm-strip-svg,.hm-p-svg{display:block;width:100%;height:auto}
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
.hm-dot-ctr{background:#e0f2fe;border:2px solid #0369a1;color:#0369a1;font-size:10px;font-weight:900;line-height:9px;text-align:center}
.hm-dot-pilot{background:#e5e7eb;border:1.5px solid #475569;width:9px;height:9px}
.hm-dot-dowel{background:#ede9fe;border:2px solid #6d28d9}
.hm-dot-deep{background:#fee2e2;border:2px solid #b91c1c;border-radius:2px;width:14px;height:8px}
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
.hm-pill-blue{background:#e0f2fe;color:#075985;border:1px solid #0284c7}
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
  .hm-strip-svg,.hm-p-svg{min-width:0 !important;width:100% !important}
  .step-card{page-break-after:auto}
}
'''

JS = r'''
(function(){
  var KEY='hf_kuchnia_ikea_v2026_12_29';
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
  var INV_KEY='hf_kuchnia_inv_v1';
  var invDone={};
  try{invDone=JSON.parse(localStorage.getItem(INV_KEY)||'{}')||{};}catch(e){invDone={};}
  var invChecks=document.querySelectorAll('.inv-check');
  var invRows=document.querySelectorAll('#inwentarz tr[data-inv-row]');
  var invProgBoards=document.getElementById('inv-prog-boards');
  var invProgHw=document.getElementById('inv-prog-hw');
  var invSumB18=document.getElementById('inv-sum-b18');
  var invSumMetod=document.getElementById('inv-sum-bmetod');
  var invSumHw=document.getElementById('inv-sum-hw');
  var tocInv=document.getElementById('toc-inv');
  function syncInv(){
    var c={b18:0,bmetod:0,hw:0}, t={b18:0,bmetod:0,hw:0};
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
    if(invProgBoards){
      invProgBoards.textContent='Przyniesiono płyt: '+c.b18+' / '+t.b18+' szt. (+ METOD: '+c.bmetod+'/'+t.bmetod+')';
      invProgBoards.classList.toggle('is-done',t.b18>0 && c.b18===t.b18 && c.bmetod===t.bmetod);
    }
    if(invProgHw){
      invProgHw.textContent='Okucia: '+c.hw+' / '+t.hw;
      invProgHw.classList.toggle('is-done',t.hw>0 && c.hw===t.hw);
    }
    if(invSumB18){
      invSumB18.textContent=c.b18+' / '+t.b18+' szt.';
      invSumB18.classList.toggle('is-done',t.b18>0 && c.b18===t.b18);
    }
    if(invSumMetod){
      invSumMetod.textContent=c.bmetod+' / '+t.bmetod+' szt.';
      invSumMetod.classList.toggle('is-done',t.bmetod>0 && c.bmetod===t.bmetod);
    }
    if(invSumHw){
      invSumHw.textContent=c.hw+' / '+t.hw;
      invSumHw.classList.toggle('is-done',t.hw>0 && c.hw===t.hw);
    }
    if(tocInv)tocInv.classList.toggle('is-done',t.b18>0 && c.b18===t.b18);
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
                    # Otwór przelotowy konfirmatu musi trafiać w grubość krawędzi partnera (w płaszczyźnie płyty)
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


def _get_model_boards(model):
    """Zwraca mapę kodów formatek -> wpis z model.js (np. sloje) oraz listy profili LED."""
    boards = {}
    leds = []
    for it in model['items']:
        n = it.get('n', '')
        if ':' in n:
            code = n.split(':', 1)[0].strip()
            boards[code] = it
        if n.startswith('Profil LED wpuszczany'):
            leds.append(it)
    return boards, leds


def _get_formatki_map(formatki):
    return {r['KOD']: r for r in formatki}


def _ku_band_edges(code, formatki_map):
    """Zwraca słownik oklejonych krawędzi ABS wg formatki.csv: klucz osi -> 'lo' lub 'hi'."""
    base = code.split('-', 1)[0]
    row = formatki_map.get(code) or formatki_map.get(base)
    okl = (row['OKLEINA'] if row else '').strip()
    if not okl:
        return {}
    if code == 'P1':
        return {'x': 'hi'}
    if code in ('SOB-1', 'SOB-2', 'WSB-2', 'SOW', 'SOD', 'SOP', 'WSD', 'WSW', 'WSS', 'WSP-1', 'WSP-2', 'P3'):
        return {'z': 'hi'}
    return {}


def _ku_pilot_world(p, substr):
    for h in p['holes']:
        if h['kind'] == 'FACE' and h['d'] == 5 and h.get('pilot') and substr in h.get('partner', ''):
            return _hole_world(p, h)
    return None


def _decollide_labels(items, min_gap=12.5, lo_bound=0.0, hi_bound=9999.0):
    """Łączy wartości różniące się o < 2 mm i rozsuwa etykiety bliższe niż min_gap px.
    items: lista (mm_val, px_coord). Zwraca listę (label_txt, orig_px, placed_px)."""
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
    # Sortuj po docelowym położeniu px (obsługuje też flip_w / odwróconą oś y)
    out.sort(key=lambda t: t[1])
    # Przejście wprzód
    for i in range(1, len(out)):
        if out[i][2] - out[i - 1][2] < min_gap:
            out[i][2] = out[i - 1][2] + min_gap
    # Jeśli ostatnia wystaje poza hi_bound, dociśnij w tył
    if out[-1][2] > hi_bound:
        out[-1][2] = hi_bound
        for i in range(len(out) - 2, -1, -1):
            if out[i + 1][2] - out[i][2] < min_gap:
                out[i][2] = out[i + 1][2] - min_gap
    # Jeśli pierwsza wystaje poza lo_bound, wypchnij w przód
    if out[0][2] < lo_bound:
        out[0][2] = lo_bound
        for i in range(1, len(out)):
            if out[i][2] - out[i - 1][2] < min_gap:
                out[i][2] = out[i - 1][2] + min_gap
    return out


def _draw_wood_grain(ox, oy, bw, bh, vertical=True, show_badge=True):
    """Subtelne linie kierunku słojów H3710 Orzech Carini."""
    parts = ['<g opacity="0.26" stroke="#855828" stroke-width="0.85" fill="none">']
    if vertical:
        step = max(8.0, bw / 5.0)
        x = ox + step * 0.5
        while x < ox + bw - 3.0:
            parts.append('<path d="M%.1f %.1f C%.1f %.1f %.1f %.1f %.1f %.1f"/>' % (
                x, oy + 2, x + 2.2, oy + bh * 0.33, x - 2.2, oy + bh * 0.66, x, oy + bh - 2
            ))
            x += step
    else:
        step = max(8.0, bh / 4.0)
        y = oy + step * 0.5
        while y < oy + bh - 3.0:
            parts.append('<path d="M%.1f %.1f C%.1f %.1f %.1f %.1f %.1f %.1f"/>' % (
                ox + 2, y, ox + bw * 0.33, y + 2.0, ox + bw * 0.66, y - 2.0, ox + bw - 2, y
            ))
            y += step
    parts.append('</g>')
    if show_badge and bw >= 42 and bh >= 34:
        g_txt = 'SŁOJE ↕' if vertical else 'SŁOJE ↔'
        parts.append(
            '<text x="%.1f" y="%.1f" text-anchor="middle" font-size="6.4" font-weight="800" fill="#7c5326" opacity="0.85">%s</text>'
            % (ox + bw / 2.0, oy + bh - 6.0 if vertical else oy + bh - 4.5, g_txt)
        )
    return '\n'.join(parts)


def _draw_dim_line_h(x1, x2, y, label, color='#334155', tick_y=None):
    xm = (x1 + x2) / 2.0
    parts = [
        '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="0.9"/>' % (x1, y, x2, y, color),
        '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="0.9"/>' % (x1, y - 3.2, x1, y + 3.2, color),
        '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="0.9"/>' % (x2, y - 3.2, x2, y + 3.2, color),
    ]
    if tick_y is not None:
        parts.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#94a3b8" stroke-width="0.6" stroke-dasharray="2,2"/>' % (x1, tick_y, x1, y))
        parts.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#94a3b8" stroke-width="0.6" stroke-dasharray="2,2"/>' % (x2, tick_y, x2, y))
    parts.append(
        '<text x="%.1f" y="%.1f" text-anchor="middle" font-size="7.6" font-weight="800" fill="%s" stroke="#fcfbf8" stroke-width="3" paint-order="stroke">%s</text>'
        % (xm, y - 4.0, color, esc(label))
    )
    return '\n'.join(parts)


def _draw_dim_line_v(y1, y2, x, label, color='#334155', tick_x=None, side='left'):
    ym = (y1 + y2) / 2.0
    parts = [
        '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="0.9"/>' % (x, y1, x, y2, color),
        '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="0.9"/>' % (x - 3.2, y1, x + 3.2, y1, color),
        '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="0.9"/>' % (x - 3.2, y2, x + 3.2, y2, color),
    ]
    if tick_x is not None:
        parts.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#94a3b8" stroke-width="0.6" stroke-dasharray="2,2"/>' % (tick_x, y1, x, y1))
        parts.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#94a3b8" stroke-width="0.6" stroke-dasharray="2,2"/>' % (tick_x, y2, x, y2))
    tx_off = -4.2 if side == 'left' else 4.2
    rot = -90 if side == 'left' else 90
    parts.append(
        '<text x="%.1f" y="%.1f" text-anchor="middle" font-size="7.6" font-weight="800" fill="%s" stroke="#fcfbf8" stroke-width="3" paint-order="stroke" transform="rotate(%d %.1f %.1f)">%s</text>'
        % (x + tx_off, ym, color, rot, x + tx_off, ym, esc(label))
    )
    return '\n'.join(parts)


def _draw_abs_band_edges(p, w_ax, h_ax, band_map, ox, oy, bw, bh, flip_w=False, flip_h=False):
    """Rysuje grubą pomarańczową linię (#ea580c) na krawędziach z okleiną ABS."""
    segs = []
    if w_ax in band_map:
        at_hi = band_map[w_ax] == 'hi'
        is_right = (at_hi and not flip_w) or ((not at_hi) and flip_w)
        x = ox + bw if is_right else ox
        segs.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#ea580c" stroke-width="4.5" stroke-linecap="butt"/>' % (x, oy, x, oy + bh))
    if h_ax in band_map:
        at_hi = band_map[h_ax] == 'hi'
        is_bot = (at_hi and flip_h) or ((not at_hi) and (not flip_h))
        y = oy + bh if is_bot else oy
        segs.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#ea580c" stroke-width="4.5" stroke-linecap="butt"/>' % (ox, y, ox + bw, y))
    return '\n'.join(segs)


def _render_ku_mini_loc(codes):
    """Mini-lokalizator 64×54 px 'Gdzie w meblu' dla kuchni (P1 + P3 + SO + WS)."""
    active = set(codes if isinstance(codes, (list, tuple, set)) else [codes])

    def st(names, base='#e5e0d5', stroke='#57534e', sw=0.8):
        hit = any(n in active for n in names)
        if hit:
            return 'fill="#f97316" stroke="#9a3412" stroke-width="1.6"'
        return 'fill="%s" stroke="%s" stroke-width="%.1f"' % (base, stroke, sw)

    return (
        '<svg viewBox="0 0 64 54" width="64" height="54" class="hm-loc-svg" aria-label="Położenie w kuchni">'
        '<rect x="1" y="1" width="62" height="52" rx="4" fill="#faf7f0" stroke="#d4cfc4" stroke-width="1"/>'
        # Ściana lewa / słupek podpowiedź
        '<rect x="3" y="8" width="2" height="40" fill="#cbd5e1"/>'
        # P1 (perspektywiczny pasek z lewej)
        '<polygon points="5,38 12,38 10,43 5,43" %s/>'
        # P3 (półka długa pod ścianą)
        '<rect x="12" y="38" width="28" height="3.2" %s/>'
        # SO: plecy SOT
        '<rect x="41.5" y="10" width="10" height="29" %s/>'
        # SO: boki SOB-1, SOB-2
        '<rect x="40" y="10" width="2.2" height="29" %s/>'
        '<rect x="51" y="10" width="2.2" height="29" %s/>'
        # SO: SOW, SOP, SOD
        '<rect x="40" y="10" width="13.2" height="2" %s/>'
        '<rect x="42.2" y="22" width="8.8" height="1.6" %s/>'
        '<rect x="42.2" y="30" width="8.8" height="1.6" %s/>'
        # WS: plecy WST, bok WSB-2, WSW/WSS/WSD
        '<rect x="53.2" y="10" width="6.5" height="29" %s/>'
        '<rect x="59.4" y="10" width="2.2" height="29" %s/>'
        '<rect x="53.2" y="10" width="8.4" height="1.8" %s/>'
        '<rect x="53.2" y="15.5" width="8.4" height="1.6" %s/>'
        '<rect x="53.2" y="37.2" width="8.4" height="1.8" %s/>'
        '<text x="20" y="34" text-anchor="middle" font-size="5.6" font-weight="800" fill="#57534e">P1+P3</text>'
        '<text x="46.5" y="8" text-anchor="middle" font-size="5.6" font-weight="800" fill="#57534e">SO</text>'
        '<text x="57" y="8" text-anchor="middle" font-size="5.6" font-weight="800" fill="#57534e">WS</text>'
        '</svg>'
    ) % (
        st(['P1']), st(['P3']),
        st(['SOT'], base='#efeae0'),
        st(['SOB-1']), st(['SOB-2']),
        st(['SOW']), st(['SOP']), st(['SOD']),
        st(['WST'], base='#efeae0'), st(['WSB-2']),
        st(['WSW']), st(['WSS']), st(['WSD']),
    )


def _ku_howto_box(title, body_html):
    return '<div class="hm-howto"><strong>%s:</strong> %s</div>' % (esc(title), body_html)


def _render_ku_compare_strip(otwory, formatki, model):
    """01B-0: Sylwetki wszystkich formatek kuchni objętych obróbką w JEDNEJ globalnej skali 1:1."""
    by_code = {p['code']: p for p in otwory}
    fmap = _get_formatki_map(formatki)
    boards_m, _ = _get_model_boards(model)
    s = 0.24  # globalna skala px/mm dla całego paska porównawczego
    W, H = 1060, 565
    x_grid0 = 34.0

    out = [
        '<div class="hm-card hm-card-wide hm-ruler-card">',
        '<div class="hm-title"><span>01B-0. Sylwetki wszystkich płyt kuchni w JEDNEJ wspólnej skali 1:1</span><span class="hm-pill hm-pill-scale">1:1 • %.2f px/mm</span></div>' % s,
        '<div class="hm-sub">Szybkie rozróżnienie rozmiarów i „bliźniaków” (np. <code>SOB-2</code> 304 mm vs <code>SOB-1</code> 304 mm vs <code>WSB-2</code> 300 mm vs <code>WST</code> 256 mm oraz półek <code>P3</code> 1978 mm vs <code>P1</code> 804 mm). Pomarańczowa krawędź = okleina ABS.</div>',
        '<div class="scroll-hint">← Przewiń w bok, aby zobaczyć wszystkie płyty →</div>',
        '<div class="svg-scroll">',
        '<svg viewBox="0 0 %d %d" class="hm-strip-svg" style="min-width:740px">' % (W, H),
    ]
    # Lekka siatka pomocnicza co 250 mm
    for mm in range(0, 4501, 250):
        gx = x_grid0 + mm * s
        if gx > W - 12:
            break
        col = '#cbd5e1' if mm % 500 == 0 else '#e5e7eb'
        out.append('<line x1="%.1f" y1="36" x2="%.1f" y2="%d" stroke="%s" stroke-width="%.1f"/>' % (gx, gx, H - 14, col, 1.0 if mm % 500 == 0 else 0.6))

    # Podziałka milimetrowa 0 — 500 — 1000 — 1500 — 2000 mm
    out.append('<line x1="%.1f" y1="28" x2="%.1f" y2="28" stroke="#141413" stroke-width="1.4"/>' % (x_grid0, x_grid0 + 2000 * s))
    for mm in (0, 500, 1000, 1500, 2000):
        tx_p = x_grid0 + mm * s
        out.append('<line x1="%.1f" y1="21" x2="%.1f" y2="34" stroke="#141413" stroke-width="1.3"/>' % (tx_p, tx_p))
        lbl = '%d mm' % mm if mm == 2000 else '%d' % mm
        out.append('<text x="%.1f" y="17" text-anchor="middle" font-size="9.0" font-weight="800" fill="#141413">%s</text>' % (tx_p, lbl))
    out.append('<text x="%.1f" y="17" text-anchor="end" font-size="8.6" font-weight="800" fill="#475569">WSPÓLNA SKALA 1:1 (osie X i Y identyczne)</text>' % (W - 18))

    # Helper do rysowania pojedynczej sylwetki
    def draw_sil(code, w_mm, h_mm, x_left, y_bot, fill, stroke, dash, abs_edges, lbl_line1, lbl_line2, inner_svg='', qty_txt='×1'):
        bw, bh = w_mm * s, h_mm * s
        y_top = y_bot - bh
        da = ' stroke-dasharray="%s"' % dash if dash else ''
        out.append(
            '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" data-board="%s" data-mm-w="%g" data-mm-h="%g" fill="%s" stroke="%s" stroke-width="1.9"%s/>'
            % (x_left, y_top, bw, bh, esc(code), w_mm, h_mm, fill, stroke, da)
        )
        # Słój z model.js (jeśli dostępny)
        mit = boards_m.get(code)
        if mit and mit.get('sloje'):
            is_vert = (code in ('SOB-1', 'SOB-2', 'WSB-2', 'SOT', 'WST'))
            out.append(_draw_wood_grain(x_left, y_top, bw, bh, vertical=is_vert, show_badge=False))
        # Okleina ABS
        for edge in abs_edges:
            if edge == 'bottom':
                out.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#ea580c" stroke-width="4.2"/>' % (x_left, y_bot, x_left + bw, y_bot))
            elif edge == 'top':
                out.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#ea580c" stroke-width="4.2"/>' % (x_left, y_top, x_left + bw, y_top))
            elif edge == 'left':
                out.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#ea580c" stroke-width="4.2"/>' % (x_left, y_top, x_left, y_bot))
            elif edge == 'right':
                out.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#ea580c" stroke-width="4.2"/>' % (x_left + bw, y_top, x_left + bw, y_bot))
        if inner_svg:
            out.append(inner_svg(x_left, y_top, bw, bh))
        cx = x_left + bw / 2.0
        out.append('<text x="%.1f" y="%.1f" text-anchor="middle" font-size="9.5" font-weight="900" fill="#141413">%s <tspan fill="#475569" font-size="8.2">%s</tspan></text>' % (cx, y_bot + 14, esc(code), esc(qty_txt)))
        out.append('<text x="%.1f" y="%.1f" text-anchor="middle" font-size="8.1" font-weight="700" fill="#334155">%s</text>' % (cx, y_bot + 26, esc(lbl_line1)))
        out.append('<text x="%.1f" y="%.1f" text-anchor="middle" font-size="7.8" font-weight="800" fill="%s">%s</text>' % (cx, y_bot + 37, stroke, esc(lbl_line2)))

    # Rząd 1: półki poziome (P3, P1, SOP, SOD) — wyrównane do y_bot=152
    out.append('<text x="34" y="52" font-size="8.8" font-weight="900" fill="#475569">PÓŁKI I WYCIĘCIA POZIOME (1:1)</text>')
    y1 = 152.0
    x_cur = 34.0
    # P3 (1978×200)
    def in_p3(xl, yt, bw, bh):
        # rowek LED i 5× Ø8×85
        gy = yt + 152.3 * s
        parts = ['<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="none" stroke="#0284c7" stroke-width="0.9" stroke-dasharray="3,2"/>' % (xl, gy, 1958 * s, 17.2 * s)]
        for hx in (150, 570, 990, 1410, 1830):
            px = xl + hx * s
            parts.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#141413" stroke-width="2.0"/>' % (px, yt, px, yt + 35 * s))
            parts.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#d97706" stroke-width="2.0"/>' % (px, yt + 35 * s, px, yt + 85 * s))
        return ''.join(parts)
    draw_sil('P3', 1978, 200, x_cur, y1, '#e0f2fe', '#0369a1', '', ['bottom'], '1978 × 200 mm', '5× Ø8×35→85 + LED', in_p3)
    x_cur += 1978 * s + 26.0

    # P1 (804×400)
    def in_p1(xl, yt, bw, bh):
        parts = [
            '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="none" stroke="#0284c7" stroke-width="0.9" stroke-dasharray="3,2"/>' % (xl + 152.3 * s, yt + 352.3 * s, 621.2 * s, 17.2 * s),
            '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="none" stroke="#0284c7" stroke-width="0.9" stroke-dasharray="3,2"/>' % (xl + 756.3 * s, yt + 13 * s, 17.2 * s, 356.5 * s),
        ]
        for hz in (150, 400, 650):
            px = xl + hz * s
            parts.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#141413" stroke-width="2.0"/>' % (px, yt, px, yt + 35 * s))
            parts.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#d97706" stroke-width="2.0"/>' % (px, yt + 35 * s, px, yt + 85 * s))
        return ''.join(parts)
    draw_sil('P1', 804, 400, x_cur, y1, '#e0f2fe', '#0369a1', '', ['bottom'], '804 × 400 mm', '3× Ø8×35→85 + LED', in_p1)
    x_cur += 804 * s + 26.0

    # SOP (514×284)
    def in_sop(xl, yt, bw, bh):
        r = 85 * s
        cx = xl + 257 * s
        cy = yt + 91.5 * s
        return (
            '<path d="M%.1f %.1f V%.1f A%.2f %.2f 0 0 0 %.1f %.1f V%.1f Z" fill="#fef2f2" stroke="#b91c1c" stroke-width="1.0" stroke-dasharray="3,2"/>'
            '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="#fef2f2" stroke="#b91c1c" stroke-width="0.9"/>'
        ) % (cx - r, yt, cy, r, r, cx + r, cy, yt, xl + 489 * s, yt, 25 * s, 25 * s)
    draw_sil('SOP', 514, 284, x_cur, y1, '#f8fafc', '#0369a1', '', ['bottom'], '514 × 284 mm', '0× Ø7 • U 170 (tył)', in_sop)
    x_cur += 514 * s + 26.0

    # SOD (514×284)
    def in_sod(xl, yt, bw, bh):
        r = 85 * s
        cx = xl + 257 * s
        cy = yt + 120 * s
        return (
            '<path d="M%.1f %.1f V%.1f A%.2f %.2f 0 0 0 %.1f %.1f V%.1f Z" fill="#fef2f2" stroke="#b91c1c" stroke-width="1.0" stroke-dasharray="3,2"/>'
            '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="#fef2f2" stroke="#b91c1c" stroke-width="0.9"/>'
        ) % (cx - r, yt, cy, r, r, cx + r, cy, yt, xl + 489 * s, yt, 25 * s, 25 * s)
    draw_sil('SOD', 514, 284, x_cur, y1, '#fff7ed', '#0369a1', '', ['bottom'], '514 × 284 mm', '0× Ø7 • U 170 (KU9-02)', in_sod)

    # Rząd 2: płyty pionowe 1154 mm — wyrównane do y_bot=506
    out.append('<text x="34" y="218" font-size="8.8" font-weight="900" fill="#475569">PŁYTY PIONOWE 1154 MM (1:1 — porównaj szerokości: 516 vs 304 vs 300 vs 256 mm!)</text>')
    y2 = 506.0
    xs2 = [55.0, 265.0, 440.0, 615.0, 795.0]
    def in_sot(xl, yt, bw, bh):
        # Ø25 w x=2850 -> na B (flip_w) 62 mm od lewej; y=2180 -> 485 mm od góry
        cx = xl + 62 * s
        cy = yt + 485 * s
        return '<circle cx="%.1f" cy="%.1f" r="%.2f" data-mm-r="12.5" fill="#fef2f2" stroke="#0369a1" stroke-width="1.2"/>' % (cx, cy, 12.5 * s)
    draw_sil('SOT', 516, 1154, xs2[0], y2, '#dcfce7', '#166534', '', [], '516 × 1154 mm', '3× Ø7 + Ø25 (bez okl.)', in_sot)

    def in_sob2(xl, yt, bw, bh):
        # Ø160 w y=2564 (101 od góry), z=109,5 -> od frontu (left) 194,5 mm
        cx = xl + (304 - 109.5) * s
        cy = yt + (2665 - 2564) * s
        return '<circle cx="%.1f" cy="%.1f" r="%.2f" data-mm-r="80" fill="#e0f2fe" fill-opacity="0.82" stroke="#0369a1" stroke-width="1.4" stroke-dasharray="3,2"/>' % (cx, cy, 80 * s)
    draw_sil('SOB-2', 304, 1154, xs2[1], y2, '#dcfce7', '#166534', '', ['left'], '304 × 1154 mm', '10× Ø7 + Ø160', in_sob2)

    draw_sil('SOB-1', 304, 1154, xs2[2], y2, '#fef2f2', '#b91c1c', '5,3', ['left'], '304 × 1154 mm', 'STOP: 0× Ø7!', None)

    def in_wsb2(xl, yt, bw, bh):
        # U 140 / R70 od tyłu (right) y=2564 (101 od góry), z=97
        cy = yt + (2665 - 2564) * s
        xr = xl + bw
        xm = xl + (300 - 97) * s
        r = 70 * s
        return '<path d="M%.1f %.1f H%.1f A%.2f %.2f 0 0 0 %.1f %.1f H%.1f Z" fill="#fef2f2" stroke="#b91c1c" stroke-width="1.2" stroke-dasharray="3,2"/>' % (xr, cy - r, xm, r, r, xm, cy + r, xr)
    draw_sil('WSB-2', 300, 1154, xs2[3], y2, '#dcfce7', '#166534', '', ['left'], '300 × 1154 mm', '9× Ø7 + U 140', in_wsb2)

    def in_wst(xl, yt, bw, bh):
        # 100×140 w górnym lewym rogu (strona WSB-2 na widoku -Z), pasek 31 mm od góry
        return '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="#fef2f2" stroke="#b91c1c" stroke-width="1.2" stroke-dasharray="3,2"/>' % (xl, yt + 31 * s, 100 * s, 140 * s)
    draw_sil('WST', 256, 1154, xs2[4], y2, '#dcfce7', '#166534', '', [], '256 × 1154 mm', '6× Ø7 + 100×140', in_wst)

    # Mini-legenda kolorów w wolnym prawym dolnym rogu
    lx, ly = 900.0, 290.0
    out.append('<rect x="%.1f" y="%.1f" width="144" height="120" rx="6" fill="#ffffff" stroke="#d4cfc4" stroke-width="1"/>' % (lx, ly))
    out.append('<text x="%.1f" y="%.1f" font-size="8.0" font-weight="900" fill="#141413">LEGENDA SYLWETEK</text>' % (lx + 10, ly + 18))
    leg_items = [
        ('#dcfce7', '#166534', '', 'Ø5 → Ø7 (+ fazownik)'),
        ('#e0f2fe', '#0369a1', '', 'Ø8×35→85 / Ø160 / Ø25'),
        ('#fef2f2', '#b91c1c', '4,2', 'STOP: 0× Ø7'),
        ('#ffedd5', '#ea580c', '', 'Krawędź z okleiną ABS'),
    ]
    for i, (fl, sk, da, txt) in enumerate(leg_items):
        yy = ly + 32 + i * 21
        if i == 3:
            out.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#ea580c" stroke-width="4.2"/>' % (lx + 10, yy + 5, lx + 26, yy + 5))
        else:
            dstr = ' stroke-dasharray="%s"' % da if da else ''
            out.append('<rect x="%.1f" y="%.1f" width="16" height="10" fill="%s" stroke="%s" stroke-width="1.6"%s/>' % (lx + 10, yy, fl, sk, dstr))
        out.append('<text x="%.1f" y="%.1f" font-size="7.6" font-weight="700" fill="#1f2937">%s</text>' % (lx + 32, yy + 8.5, esc(txt)))

    # Niezaznaczone info o innych formatkach
    out.append('<text x="%.1f" y="%.1f" text-anchor="middle" font-size="7.5" font-weight="800" fill="#1f2937">Bez obróbki Ø5/Ø8:</text>' % (lx + 72, ly + 111))
    out.append('<text x="%.1f" y="%.1f" text-anchor="middle" font-size="7.2" font-weight="700" fill="#334155">SOW, WSD, WSW, WSS, WSP, WSZ, F1</text>' % (lx + 72, ly + 122))

    out.append('</svg></div></div>')
    return '\n'.join(out)


def _render_kuchnia_face_svg(
    p,
    side_filter,
    w_ax,
    h_ax,
    labels,
    scale,
    formatki_map,
    model_boards,
    flip_w=False,
    flip_h=False,
    cutout_fn=None,
    opp_markers=None,
    width=300,
    height=395,
    extra_note='',
):
    """Rysuje jeden widok lica formatki kuchni w ŚCISŁEJ skali izotropowej 1:1 (sx == sy == scale)."""
    x0, x1 = p['lo'][w_ax], p['hi'][w_ax]
    y0, y1 = p['lo'][h_ax], p['hi'][h_ax]
    dw = x1 - x0
    dh = y1 - y0
    s = float(scale)
    bw = dw * s
    bh = dh * s
    ml, mr, mt, mb = 64.0, 64.0, 42.0, 56.0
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

    band_map = _ku_band_edges(p['code'], formatki_map)
    mit = model_boards.get(p['code'])
    sloje_ax = mit.get('sloje') if mit else None

    out = [
        '<svg viewBox="0 0 %d %d" class="hm-svg" data-scale="%.4f">' % (width, height, s),
        '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" data-board="%s" data-mm-w="%g" data-mm-h="%g" fill="#f3ebd8" stroke="#141413" stroke-width="1.6"/>'
        % (ox, oy, bw, bh, esc(p['code']), dw, dh),
    ]
    if sloje_ax:
        out.append(_draw_wood_grain(ox, oy, bw, bh, vertical=(sloje_ax == h_ax), show_badge=True))
    if cutout_fn:
        out.append(cutout_fn(tx, ty, ox, oy, bw, bh, s))

    # Gruba pomarańczowa krawędź ABS
    if band_map:
        out.append(_draw_abs_band_edges(p, w_ax, h_ax, band_map, ox, oy, bw, bh, flip_w=flip_w, flip_h=flip_h))
    else:
        out.append(
            '<text x="%.1f" y="%.1f" text-anchor="middle" font-size="6.8" font-weight="900" fill="#64748b">BEZ OKLEINY — 4 KRAWĘDZIE SUROWE</text>'
            % (ox + bw / 2.0, oy - 24.0)
        )

    # Opisy 4 krawędzi
    lbl_l, lbl_r, lbl_t, lbl_b = labels
    out.append('<text x="%.1f" y="%.1f" text-anchor="middle" font-size="7.6" font-weight="800" fill="#374151">%s</text>' % (ox + bw / 2.0, oy - 14.0, esc(lbl_t)))
    out.append('<text x="%.1f" y="%.1f" text-anchor="middle" font-size="7.6" font-weight="800" fill="#374151">%s</text>' % (ox + bw / 2.0, oy + bh + 22.0, esc(lbl_b)))
    out.append('<text x="%.1f" y="%.1f" text-anchor="middle" font-size="7.2" font-weight="700" fill="#4b5563" transform="rotate(-90 %.1f %.1f)">%s</text>' % (ox - 47.0, oy + bh / 2.0, ox - 47.0, oy + bh / 2.0, esc(lbl_l)))
    out.append('<text x="%.1f" y="%.1f" text-anchor="middle" font-size="7.2" font-weight="700" fill="#4b5563" transform="rotate(90 %.1f %.1f)">%s</text>' % (ox + bw + 47.0, oy + bh / 2.0, ox + bw + 47.0, oy + bh / 2.0, esc(lbl_r)))

    # Linie wymiarowe gabarytu (DL i SZ)
    out.append(_draw_dim_line_h(ox, ox + bw, oy + bh + 11.5, '%s mm' % _fmt_mm(dw)))
    out.append(_draw_dim_line_v(oy, oy + bh, ox + bw + 34.0, '%s mm' % _fmt_mm(dh), side='right'))

    # Otwory krawędziowe (EDGE) z pełnym uwzględnieniem rh == False
    edge_holes = [h for h in p['holes'] if h['kind'] == 'EDGE']
    for h in edge_holes:
        pos, n_ax, n_sign = _edge_hole_world(p, h)
        if n_ax not in (w_ax, h_ax):
            continue
        px1, py1 = tx(pos[w_ax]), ty(pos[h_ax])
        pos2 = dict(pos)
        pos2[n_ax] += n_sign * min(h['depth'], 45.0)
        px2, py2 = tx(pos2[w_ax]), ty(pos2[h_ax])
        col = '#0f766e' if h['d'] >= 8 else '#15803d'
        sw = 2.6 if h['d'] >= 8 else 1.5
        out.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%.1f"/>' % (px1, py1, px2, py2, col, sw))

    # Otwory orientacyjne z odwrotnego lica (przerywane, np. 3× Ø15×14 w SOT)
    if opp_markers:
        for h in p['holes']:
            if h['kind'] == 'FACE' and h['side'] != side_filter and opp_markers(h):
                pos = _hole_world(p, h)
                cx, cy = tx(pos[w_ax]), ty(pos[h_ax])
                r_px = max(3.2, (h['d'] / 2.0) * s)
                out.append('<circle cx="%.1f" cy="%.1f" r="%.2f" fill="#f1f5f9" fill-opacity="0.7" stroke="#64748b" stroke-width="1.2" stroke-dasharray="2.5,1.8"/>' % (cx, cy, r_px))
                if h['d'] >= 15:
                    out.append('<text x="%.1f" y="%.1f" text-anchor="end" font-size="5.9" font-weight="800" fill="#475569" stroke="#f3ebd8" stroke-width="2.2" paint-order="stroke">Ø15</text>' % (cx - 4.0, cy + 2.0))

    # Otwory na rysowanym licu
    face_holes = [h for h in p['holes'] if h['kind'] == 'FACE' and h['side'] == side_filter]
    pilots_3 = [h for h in face_holes if h['d'] == 3]
    dowels_8 = [h for h in face_holes if h['d'] == 8]
    centers_5 = [h for h in face_holes if h['d'] == 5 and h.get('pilot')]
    no_holes = [h for h in face_holes if h['d'] == 5 and h.get('pin')]
    ok_holes = [h for h in face_holes if h['d'] == 5 and not h.get('pin') and not h.get('pilot')]

    for h in pilots_3:
        pos = _hole_world(p, h)
        cx, cy = tx(pos[w_ax]), ty(pos[h_ax])
        out.append('<circle cx="%.1f" cy="%.1f" r="2.1" fill="#e5e7eb" stroke="#475569" stroke-width="0.9"/>' % (cx, cy))

    for h in dowels_8:
        pos = _hole_world(p, h)
        cx, cy = tx(pos[w_ax]), ty(pos[h_ax])
        out.append('<circle cx="%.1f" cy="%.1f" r="3.9" fill="#ede9fe" stroke="#6d28d9" stroke-width="1.3"/>' % (cx, cy))
        if pos[h_ax] - y0 >= dh - 20.0:
            v_mm = pos[w_ax] - x0
            out.append('<text x="%.1f" y="%.1f" text-anchor="middle" font-size="6.0" font-weight="800" fill="#5b21b6" stroke="#f3ebd8" stroke-width="2.0" paint-order="stroke">%s</text>' % (cx, cy + 10.5, _fmt_mm(v_mm)))

    for h in no_holes:
        pos = _hole_world(p, h)
        cx, cy = tx(pos[w_ax]), ty(pos[h_ax])
        out.append('<circle cx="%.1f" cy="%.1f" r="3.7" fill="#fee2e2" stroke="#b91c1c" stroke-width="1.2"/>' % (cx, cy))
        out.append('<path d="M%.1f %.1f L%.1f %.1f M%.1f %.1f L%.1f %.1f" stroke="#b91c1c" stroke-width="1.05"/>' % (cx - 1.9, cy - 1.9, cx + 1.9, cy + 1.9, cx + 1.9, cy - 1.9, cx - 1.9, cy + 1.9))

    for h in centers_5:
        pos = _hole_world(p, h)
        cx, cy = tx(pos[w_ax]), ty(pos[h_ax])
        # Wyraźny symbol ⊕ dla środka cyrkla Ø160 / Ø25
        out.append('<circle cx="%.1f" cy="%.1f" r="4.6" fill="#e0f2fe" stroke="#0369a1" stroke-width="1.4"/>' % (cx, cy))
        out.append('<path d="M%.1f %.1f H%.1f M%.1f %.1f V%.1f" stroke="#0369a1" stroke-width="1.3"/>' % (cx - 6.2, cy, cx + 6.2, cx, cy - 6.2, cy + 6.2))

    for h in ok_holes:
        pos = _hole_world(p, h)
        cx, cy = tx(pos[w_ax]), ty(pos[h_ax])
        out.append('<circle cx="%.1f" cy="%.1f" r="4.2" fill="#16a34a" stroke="#14532d" stroke-width="1.3"/>' % (cx, cy))
        out.append('<circle cx="%.1f" cy="%.1f" r="1.5" fill="#dcfce7"/>' % (cx, cy))

    # Znaczniki współrzędnych mm na marginesach dla otworów do poszerzenia (lub ślepych jeśli 0 ok)
    coord_src = ok_holes if ok_holes else (no_holes + centers_5)
    if coord_src:
        y_items = []
        x_items = []
        for h in coord_src:
            pos = _hole_world(p, h)
            y_mm = pos[h_ax] - y0
            y_items.append((y_mm, ty(pos[h_ax])))
            x_mm = pos[w_ax] - x0
            x_items.append((x_mm, tx(pos[w_ax])))
        # Pionowe współrzędne po lewej krawędzi (od dołu płyty w mm)
        y_dec = _decollide_labels(y_items, min_gap=13.0, lo_bound=oy + 4.0, hi_bound=oy + bh - 2.0)
        for lbl_t, orig_y, plac_y in y_dec:
            out.append('<path d="M%.1f %.1f L%.1f %.1f L%.1f %.1f" fill="none" stroke="#94a3b8" stroke-width="0.7"/>' % (ox - 2.0, orig_y, ox - 8.0, orig_y, ox - 13.0, plac_y))
            out.append('<text x="%.1f" y="%.1f" text-anchor="end" font-size="6.8" font-weight="800" fill="#1e293b">%s</text>' % (ox - 15.0, plac_y + 2.3, esc(lbl_t)))
        # Poziome współrzędne u góry (jeśli ≤ 6 unikalnych wartości)
        x_dec = _decollide_labels(x_items, min_gap=20.0, lo_bound=ox - 22.0, hi_bound=ox + bw + 22.0)
        if len(x_dec) <= 5:
            for lbl_t, orig_x, plac_x in x_dec:
                out.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#94a3b8" stroke-width="0.7"/>' % (orig_x, oy - 1.5, plac_x, oy - 5.5))
                out.append('<text x="%.1f" y="%.1f" text-anchor="middle" font-size="6.5" font-weight="800" fill="#1e293b">%s</text>' % (plac_x, oy - 6.8, esc(lbl_t)))

    # Podsumowanie pod wykresem
    summary_parts = []
    if ok_holes:
        summary_parts.append('TAK Ø5→Ø7: %d×' % len(ok_holes))
    if no_holes:
        summary_parts.append('NIE ślepe Ø5: %d×' % len(no_holes))
    if centers_5:
        summary_parts.append('⊕ środek: %d×' % len(centers_5))
    if dowels_8:
        summary_parts.append('Ø8×10: %d×' % len(dowels_8))
    if pilots_3:
        summary_parts.append('Ø3: %d×' % len(pilots_3))
    if not summary_parts:
        summary_parts.append('Gładkie lico — 0 otworów')
    out.append('<text x="%.1f" y="%d" text-anchor="middle" font-size="7.4" font-weight="800" fill="#1f2937">%s</text>' % (width / 2.0, height - 15, esc(' • '.join(summary_parts))))
    if extra_note:
        out.append('<text x="%.1f" y="%d" text-anchor="middle" font-size="6.8" font-weight="700" fill="#b91c1c">%s</text>' % (width / 2.0, height - 4, esc(extra_note)))
    out.append('</svg>')
    return '\n'.join(out)


def _render_ku_p1_p3_card(otwory, formatki, model):
    """Szeroka karta 1:1 dla półek P3 (1978×200) i P1 (804×400) — pogłębianie Ø8×35→85 + rowki MasterLED."""
    by_code = {p['code']: p for p in otwory}
    boards_m, leds = _get_model_boards(model)
    p3 = by_code['P3']
    p1 = by_code['P1']

    s = 0.31  # wspólna ścisła skala 1:1 dla P3 i P1 (P3 ≈ 613×62 px, P1 ≈ 249×124 px)
    W, H = 760, 416

    # --- P3 (1978 × 200) ---
    p3_x, p3_y = 68.0, 58.0
    p3_w, p3_h = p3['DL'] * s, p3['SZ'] * s
    p3_edge_x = []
    for h in p3['holes']:
        if h['kind'] == 'EDGE':
            pos, n_ax, n_sign = _edge_hole_world(p3, h)
            assert n_ax == 'z' and n_sign == 1, h
            p3_edge_x.append(pos['x'] - p3['lo']['x'])
    p3_edge_x.sort()
    assert p3_edge_x == [150, 570, 990, 1410, 1830], p3_edge_x

    # --- P1 (804 × 400) ---
    p1_x, p1_y = 68.0, 214.0
    p1_w, p1_h = p1['DL'] * s, p1['SZ'] * s
    p1_edge_z = []
    for h in p1['holes']:
        if h['kind'] == 'EDGE':
            pos, n_ax, n_sign = _edge_hole_world(p1, h)
            assert n_ax == 'x' and n_sign == 1, h
            p1_edge_z.append(pos['z'] - p1['lo']['z'])
    p1_edge_z.sort()
    assert p1_edge_z == [150, 400, 650], p1_edge_z

    out = [
        '<div class="hm-card hm-card-wide">',
        '<div class="hm-head-row">',
        _render_ku_mini_loc(['P1', 'P3']),
        '<div style="flex:1;min-width:0">',
        '<div class="hm-title"><span><code>P3</code> (1978 × 200) i <code>P1</code> (804 × 400) — pogłębianie czoła <code>Ø8 × 35 → 85 mm</code> + rowki <code>MasterLED</code></span><span class="hm-pill hm-pill-blue">8× Ø8×35→85 • SKALA 1:1 (%.2f px/mm)</span></div>' % s,
        '<div class="hm-sub">Obie półki narysowane w <strong>jednej wspólnej ścisłej skali 1:1</strong>. UWAGA na różnicę <code>2 mm</code> na skrajnych końcach: <code>P3</code> ma ostatni otwór <strong><code>148 mm</code></strong> od prawego końca (przy <code>SOB-1</code>), a <code>P1</code> ma ostatni otwór <strong><code>154 mm</code></strong> od końca przy słupku!</div>',
        '</div></div>',
        _ku_howto_box(
            'Jak rozpoznać i jak położyć na stole',
            '<code>P3</code> = długa i wąska (<code>1978×200</code>, <code>5× Ø8×35</code> co <code>420 mm</code>); <code>P1</code> = krótka i szeroka (<code>804×400</code>, <code>3× Ø8×35</code>). Pomarańczową krawędź z okleiną ABS połóż <strong>DO SIEBIE (przód)</strong> — wiercisz i pogłębiasz wyłącznie w surowej tylnej krawędzi! Zaciśnij prowadnicę 3D z <code>2× 608-2Z</code>, flaga taśmy na <code>Drel Ø8×250</code> = <strong><code>140,0 mm</code></strong>.'
        ),
        '<div class="scroll-hint">← Przewiń w bok, aby zobaczyć całe półki P3 / P1 →</div>',
        '<div class="svg-scroll">',
        '<svg viewBox="0 0 %d %d" class="hm-p-svg" style="min-width:600px" data-scale="%.4f">' % (W, H, s),
        '<text x="%.1f" y="18" font-size="9.5" font-weight="900" fill="#141413">P3 — 1978 × 200 MM (PRZÓD NA DOLE, OTWORY W TYLNEJ KRAWĘDZI Z=0 • ROZSTAW CO 420 MM)</text>' % p3_x,
        '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" data-board="P3" data-mm-w="%g" data-mm-h="%g" fill="#f3ebd8" stroke="#141413" stroke-width="1.6"/>' % (p3_x, p3_y, p3_w, p3_h, p3['DL'], p3['SZ']),
        _draw_wood_grain(p3_x, p3_y, p3_w, p3_h, vertical=False, show_badge=False),
        '<text x="%.1f" y="%.1f" text-anchor="middle" font-size="6.8" font-weight="800" fill="#7c5326" opacity="0.88">SŁOJE ↔</text>' % (p3_x + 1200 * s, p3_y + 92 * s),
        '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#ea580c" stroke-width="4.5"/>' % (p3_x, p3_y + p3_h, p3_x + p3_w, p3_y + p3_h),
        '<text x="%.1f" y="%.1f" text-anchor="middle" font-size="7.2" font-weight="800" fill="#9a3412">PRZÓD Z OKLEINĄ ABS (Z=200)</text>' % (p3_x + p3_w / 2.0, p3_y + p3_h + 12.0),
        '<text x="%.1f" y="%.1f" text-anchor="middle" font-size="6.8" font-weight="700" fill="#475569" transform="rotate(-90 %.1f %.1f)">PRZY P1</text>' % (p3_x - 12, p3_y + p3_h / 2.0, p3_x - 12, p3_y + p3_h / 2.0),
        '<text x="%.1f" y="%.1f" text-anchor="middle" font-size="6.8" font-weight="700" fill="#475569" transform="rotate(90 %.1f %.1f)">SOB-1</text>' % (p3_x + p3_w + 12, p3_y + p3_h / 2.0, p3_x + p3_w + 12, p3_y + p3_h / 2.0),
    ]
    # Rowek LED pod P3 z model.js (z=152.3..169.5, x=400..2358)
    for led in leds:
        if 'pod P3' in led['n']:
            lx0 = max(p3['lo']['x'], led['x'])
            lx1 = min(p3['hi']['x'], led['x'] + led['w'])
            lz0 = max(p3['lo']['z'], led['z'])
            lz1 = min(p3['hi']['z'], led['z'] + led['d'])
            out.append(
                '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="#e0f2fe" fill-opacity="0.55" stroke="#0284c7" stroke-width="1.2" stroke-dasharray="4,2"/>'
                % (p3_x + (lx0 - p3['lo']['x']) * s, p3_y + (lz0 - p3['lo']['z']) * s, (lx1 - lx0) * s, (lz1 - lz0) * s)
            )
            out.append(
                '<text x="%.1f" y="%.1f" text-anchor="middle" font-size="6.6" font-weight="800" fill="#0369a1">ROWEK MASTERLED 17,2×6 (30,5..47,7 mm od przodu, oś 39,1 • stop 20 mm przed SOB-1)</text>'
                % (p3_x + p3_w / 2.0, p3_y + (lz0 - p3['lo']['z']) * s - 2.5)
            )

    # Dwustopniowe otwory w P3 (0..35 CNC ciągły, 35..85 do pogłębienia bursztynowy/czerwony)
    for i, x_mm in enumerate(p3_edge_x):
        hx = p3_x + x_mm * s
        out.append('<rect x="%.2f" y="%.2f" width="%.2f" height="%.2f" fill="#1e293b"/>' % (hx - 4 * s, p3_y, 8 * s, 35 * s))
        out.append('<rect x="%.2f" y="%.2f" width="%.2f" height="%.2f" fill="#dc2626" fill-opacity="0.88" stroke="#991b1b" stroke-width="0.6"/>' % (hx - 4 * s, p3_y + 35 * s, 8 * s, 50 * s))
        out.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#94a3b8" stroke-width="0.6" stroke-dasharray="2,2"/>' % (hx, p3_y - 16, hx, p3_y))
        out.append('<text x="%.1f" y="%.1f" text-anchor="middle" font-size="7.2" font-weight="800" fill="#141413">%d</text>' % (hx, p3_y - 18, x_mm))
        if i < len(p3_edge_x) - 1:
            hx_n = p3_x + p3_edge_x[i + 1] * s
            out.append(_draw_dim_line_h(hx, hx_n, p3_y - 5.0, '420', '#0369a1'))
    # Skrajne wymiary P3: 150 od lewego i 148 od prawego!
    out.append(_draw_dim_line_h(p3_x, p3_x + 150 * s, p3_y - 5.0, '150', '#166534'))
    out.append(_draw_dim_line_h(p3_x + 1830 * s, p3_x + p3_w, p3_y - 5.0, '148!', '#b91c1c'))
    out.append(_draw_dim_line_h(p3_x, p3_x + p3_w, p3_y + p3_h + 31.0, '1978 mm (X=400..2378)'))
    out.append(_draw_dim_line_v(p3_y, p3_y + p3_h, p3_x + p3_w + 32.0, '200 mm', side='right'))
    out.append(_draw_dim_line_v(p3_y, p3_y + 85 * s, p3_x - 32.0, '85', '#b91c1c', side='left'))

    # --- P1 (804 × 400) ---
    out.append('<text x="%.1f" y="182" font-size="9.5" font-weight="900" fill="#141413">P1 — 804 × 400 MM (PRZÓD NA DOLE, OTWORY W TYLNEJ KRAWĘDZI X=0)</text>' % p1_x)
    out.append('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" data-board="P1" data-mm-w="%g" data-mm-h="%g" fill="#f3ebd8" stroke="#141413" stroke-width="1.6"/>' % (p1_x, p1_y, p1_w, p1_h, p1['DL'], p1['SZ']))
    out.append(_draw_wood_grain(p1_x, p1_y, p1_w, p1_h, vertical=False, show_badge=False))
    out.append('<text x="%.1f" y="%.1f" text-anchor="middle" font-size="6.8" font-weight="800" fill="#7c5326" opacity="0.88">SŁOJE ↔</text>' % (p1_x + p1_w * 0.44, p1_y + p1_h * 0.50))
    # Strefa bezpieczna wkrętów przy słupku: X <= 335 mm
    out.append('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="#bbf7d0" fill-opacity="0.34" stroke="#166534" stroke-width="0.9" stroke-dasharray="3,2"/>' % (p1_x + p1_w - 22, p1_y, 22, 335 * s))
    out.append('<text x="%.1f" y="%.1f" text-anchor="end" font-size="6.4" font-weight="800" fill="#166534">3× Ø4×40: X ≤ 335</text>' % (p1_x + p1_w - 25, p1_y + 320 * s))
    out.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#ea580c" stroke-width="4.5"/>' % (p1_x, p1_y + p1_h, p1_x + p1_w, p1_y + p1_h))
    out.append('<text x="%.1f" y="%.1f" text-anchor="middle" font-size="7.2" font-weight="800" fill="#9a3412">PRZÓD Z OKLEINĄ ABS (X=400)</text>' % (p1_x + p1_w / 2.0, p1_y + p1_h + 12.0))
    out.append('<text x="%.1f" y="%.1f" text-anchor="middle" font-size="6.8" font-weight="700" fill="#475569" transform="rotate(-90 %.1f %.1f)">Z=0 (P3)</text>' % (p1_x - 12, p1_y + p1_h / 2.0, p1_x - 12, p1_y + p1_h / 2.0))
    out.append('<text x="%.1f" y="%.1f" text-anchor="middle" font-size="6.8" font-weight="700" fill="#475569" transform="rotate(90 %.1f %.1f)">SŁUPEK</text>' % (p1_x + p1_w + 12, p1_y + p1_h / 2.0, p1_x + p1_w + 12, p1_y + p1_h / 2.0))

    # Rowki LED pod P1 z model.js (wzdłuż przodu i przy słupku)
    for led in leds:
        if 'pod P1' in led['n']:
            lz0 = max(p1['lo']['z'], led['z'])
            lz1 = min(p1['hi']['z'], led['z'] + led['d'])
            lx0 = max(p1['lo']['x'], led['x'])
            lx1 = min(p1['hi']['x'], led['x'] + led['w'])
            out.append(
                '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="#e0f2fe" fill-opacity="0.6" stroke="#0284c7" stroke-width="1.2" stroke-dasharray="4,2"/>'
                % (p1_x + (lz0 - p1['lo']['z']) * s, p1_y + (lx0 - p1['lo']['x']) * s, (lz1 - lz0) * s, (lx1 - lx0) * s)
            )
    out.append('<text x="%.1f" y="%.1f" text-anchor="middle" font-size="6.3" font-weight="800" fill="#0369a1">LED 17,2×6 (oś 39,1 od przodu i słupka)</text>' % (p1_x + 420 * s, p1_y + 340 * s))

    # Dwustopniowe otwory w P1 (0..35 CNC, 35..85 do pogłębienia)
    for i, z_mm in enumerate(p1_edge_z):
        hx = p1_x + z_mm * s
        out.append('<rect x="%.2f" y="%.2f" width="%.2f" height="%.2f" fill="#1e293b"/>' % (hx - 4 * s, p1_y, 8 * s, 35 * s))
        out.append('<rect x="%.2f" y="%.2f" width="%.2f" height="%.2f" fill="#dc2626" fill-opacity="0.88" stroke="#991b1b" stroke-width="0.6"/>' % (hx - 4 * s, p1_y + 35 * s, 8 * s, 50 * s))
        out.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#94a3b8" stroke-width="0.6" stroke-dasharray="2,2"/>' % (hx, p1_y - 16, hx, p1_y))
        out.append('<text x="%.1f" y="%.1f" text-anchor="middle" font-size="7.2" font-weight="800" fill="#141413">%d</text>' % (hx, p1_y - 18, z_mm))
        if i < len(p1_edge_z) - 1:
            hx_n = p1_x + p1_edge_z[i + 1] * s
            out.append(_draw_dim_line_h(hx, hx_n, p1_y - 5.0, '250', '#0369a1'))
    out.append(_draw_dim_line_h(p1_x, p1_x + 150 * s, p1_y - 5.0, '150', '#166534'))
    out.append(_draw_dim_line_h(p1_x + 650 * s, p1_x + p1_w, p1_y - 5.0, '154!', '#b91c1c'))
    out.append(_draw_dim_line_h(p1_x, p1_x + p1_w, p1_y + p1_h + 28.0, '804 mm (Z=0..804)'))
    out.append(_draw_dim_line_v(p1_y, p1_y + p1_h, p1_x + p1_w + 32.0, '400 mm', side='right'))
    out.append(_draw_dim_line_v(p1_y, p1_y + 85 * s, p1_x - 32.0, '85', '#b91c1c', side='left'))

    # Prawa strona obok P1: powiększony schemat dwustopniowego otworu (NIE w skali 1:1 — bez data-board)
    zx, zy = 408.0, 200.0
    out.extend([
        '<rect x="%.1f" y="%.1f" width="320" height="162" rx="8" fill="#fffdf7" stroke="#d4cfc4" stroke-width="1.3"/>' % (zx, zy),
        '<text x="%.1f" y="%.1f" font-size="8.6" font-weight="900" fill="#141413">SCHEMAT OTWORU W CZOLE Ø8 (POWIĘKSZENIE — NIE 1:1)</text>' % (zx + 14, zy + 18),
        # Płyta 18 mm bokiem (pion 45 px = 18 mm -> 2.5 px/mm)
        '<rect x="%.1f" y="%.1f" width="240" height="45" fill="#f3ebd8" stroke="#141413" stroke-width="1.5"/>' % (zx + 22, zy + 46),
        # Odcinek CNC 0..35 mm
        '<rect x="%.1f" y="%.1f" width="80" height="20" fill="#1e293b"/>' % (zx + 22, zy + 58.5),
        '<text x="%.1f" y="%.1f" text-anchor="middle" font-size="7.4" font-weight="800" fill="#ffffff">CNC 0..35</text>' % (zx + 62, zy + 71),
        # Odcinek do pogłębienia 35..85 mm
        '<rect x="%.1f" y="%.1f" width="114" height="20" fill="#dc2626" fill-opacity="0.88" stroke="#991b1b" stroke-width="1"/>' % (zx + 102, zy + 58.5),
        '<text x="%.1f" y="%.1f" text-anchor="middle" font-size="7.4" font-weight="800" fill="#ffffff">POGŁĘBIĆ 35..85</text>' % (zx + 159, zy + 71),
        # Wymiar 5 mm ścianki z góry i dołu
        '<text x="%.1f" y="%.1f" font-size="7.0" font-weight="800" fill="#b91c1c">5 mm</text>' % (zx + 268, zy + 56),
        '<text x="%.1f" y="%.1f" font-size="7.0" font-weight="800" fill="#b91c1c">5 mm</text>' % (zx + 268, zy + 86),
        '<text x="%.1f" y="%.1f" font-size="7.2" font-weight="700" fill="#475569">Płyta 18 mm</text>' % (zx + 268, zy + 71),
        # Legenda kolorów w karcie
        '<rect x="%.1f" y="%.1f" width="16" height="8" fill="#1e293b"/>' % (zx + 22, zy + 106),
        '<text x="%.1f" y="%.1f" font-size="7.6" font-weight="700" fill="#141413">Istniejący otwór CNC: Ø8 × 35 mm</text>' % (zx + 44, zy + 113),
        '<rect x="%.1f" y="%.1f" width="16" height="8" fill="#dc2626" stroke="#991b1b" stroke-width="0.6"/>' % (zx + 22, zy + 122),
        '<text x="%.1f" y="%.1f" font-size="7.6" font-weight="700" fill="#b91c1c">Odcinek do pogłębienia: +50 mm (do 85 mm)</text>' % (zx + 44, zy + 129),
        '<rect x="%.1f" y="%.1f" width="16" height="8" fill="#e0f2fe" stroke="#0284c7" stroke-width="1" stroke-dasharray="3,1.5"/>' % (zx + 22, zy + 138),
        '<text x="%.1f" y="%.1f" font-size="7.6" font-weight="700" fill="#0369a1">Rowek MasterLED pod spodem (17,2 × 6 mm, oś 39,1)</text>' % (zx + 44, zy + 145),
        '<text x="%.1f" y="%.1f" font-size="7.4" font-weight="800" fill="#166534">Drel Ø8×250 (6.2) + prowadnica 3D • FLAGA TAŚMY: 140,0 mm!</text>' % (zx + 22, zy + 157),
    ])

    out.append('</svg></div></div>')
    return '\n'.join(out)


def build_cutout_sheet_kuchnia(otwory, formatki, model):
    """Rysunki wycięć ręcznych kuchni (Krok 01) generowane programowo w ŚCISŁEJ skali 1:1."""
    by_code = {p['code']: p for p in otwory}
    fmap = _get_formatki_map(formatki)
    boards_m, _ = _get_model_boards(model)

    s_full = 0.21  # wspólna pełna skala dla 4 płyt 1154 mm (242.3 px wys.)
    s_zoom = 0.45  # wspólna skala powiększenia strefy cięcia (516 mm → 232.2 px szer.)
    s_shlf = 0.50  # wspólna skala dla półek SOP i SOD (257 × 142 px)

    def _side_full_and_zoom(code, title, note, zoom_y_lo, zoom_y_hi, cut_draw, band_left=True, face_lbl='WIDOK OD +X', foot_txt=''):
        p = by_code[code]
        w_ax, h_ax = 'z', 'y'
        if code in ('WST', 'SOT'):
            w_ax, h_ax = 'x', 'y'
        x0, x1 = p['lo'][w_ax], p['hi'][w_ax]
        y0, y1 = p['lo'][h_ax], p['hi'][h_ax]
        dw, dh = x1 - x0, y1 - y0
        # flip_w=True dla +X (SOB-2, WSB-2) oraz dla -Z (WST, SOT)
        flip_w = True
        band_map = _ku_band_edges(code, fmap)

        W, H = 430, 310
        # Lewa część: pełna sylwetka 1:1
        fw, fh = dw * s_full, dh * s_full
        fx, fy = 22.0 + (116.0 - fw) / 2.0, 28.0 + (248.0 - fh) / 2.0

        def ftx(wx):
            frac = (wx - x0) / dw
            return fx + ((1.0 - frac) if flip_w else frac) * fw

        def fty(wy):
            return fy + (1.0 - (wy - y0) / dh) * fh

        # Prawa część: powiększony wycinek strefy cięcia również w 1:1
        z_dh = zoom_y_hi - zoom_y_lo
        zw, zh = dw * s_zoom, z_dh * s_zoom
        zx = 166.0 + (248.0 - zw) / 2.0
        zy = 38.0 + (205.0 - zh) / 2.0
        clip_id = 'clip-ku-%s' % code.lower().replace('-', '')

        def ztx(wx):
            frac = (wx - x0) / dw
            return zx + ((1.0 - frac) if flip_w else frac) * zw

        def zty(wy):
            return zy + (1.0 - (wy - zoom_y_lo) / z_dh) * zh

        parts = [
            '<div class="ortho-card">',
            '<div class="ortho-title">%s</div>' % title,
            '<svg viewBox="0 0 %d %d" class="ortho-svg">' % (W, H),
            '<defs><clipPath id="%s"><rect x="%.1f" y="%.1f" width="%.1f" height="%.1f"/></clipPath></defs>' % (clip_id, zx - 4, zy - 4, zw + 8, zh + 8),
            '<text x="%.1f" y="16" text-anchor="middle" font-size="7.6" font-weight="800" fill="#475569">CAŁA PŁYTA 1:1 (%.2f px/mm)</text>' % (fx + fw / 2.0, s_full),
            '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" data-board="%s" data-mm-w="%g" data-mm-h="%g" fill="#f3ebd8" stroke="#141413" stroke-width="1.5"/>' % (fx, fy, fw, fh, esc(code), dw, dh),
        ]
        if boards_m.get(code, {}).get('sloje'):
            parts.append(_draw_wood_grain(fx, fy, fw, fh, vertical=True, show_badge=False))
        f_shape, _ = cut_draw(ftx, fty, s_full, False)
        parts.append(f_shape)
        if band_map:
            parts.append(_draw_abs_band_edges(p, w_ax, h_ax, band_map, fx, fy, fw, fh, flip_w=flip_w))
        # Ramka pokazująca strefę zoomu na pełnej sylwetce
        parts.append('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="none" stroke="#0369a1" stroke-width="1.1" stroke-dasharray="3,2"/>' % (fx - 2, fty(zoom_y_hi), fw + 4, (zoom_y_hi - zoom_y_lo) * s_full))
        parts.append(_draw_dim_line_h(fx, fx + fw, fy + fh + 11.5, '%g' % dw))
        parts.append(_draw_dim_line_v(fy, fy + fh, fx - 12.0, '%g' % dh, side='left'))

        # Zoom 1:1 (wycinek strefy cięcia — zachowuje ścisłe sx == sy == s_zoom)
        parts.append('<text x="%.1f" y="16" text-anchor="middle" font-size="7.6" font-weight="800" fill="#0369a1">STREFA CIĘCIA 1:1 (%.2f px/mm • %s)</text>' % (zx + zw / 2.0, s_zoom, esc(face_lbl)))
        parts.append('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" data-board="%s-ZOOM" data-mm-w="%g" data-mm-h="%g" fill="#f3ebd8" stroke="#141413" stroke-width="1.6"/>' % (zx, zy, zw, zh, esc(code), dw, z_dh))
        z_shape, z_over = cut_draw(ztx, zty, s_zoom, True)
        parts.append('<g clip-path="url(#%s)">' % clip_id)
        if boards_m.get(code, {}).get('sloje'):
            parts.append(_draw_wood_grain(zx, zy, zw, zh, vertical=True, show_badge=False))
        parts.append(z_shape)
        parts.append('</g>')
        if band_map:
            parts.append(_draw_abs_band_edges(p, w_ax, h_ax, band_map, zx, zy, zw, zh, flip_w=flip_w))
        else:
            parts.append('<text x="%.1f" y="%.1f" text-anchor="middle" font-size="6.8" font-weight="800" fill="#64748b">BEZ OKLEINY</text>' % (zx + zw / 2.0, zy + zh + 22.0))
        if z_over:
            parts.append(z_over)
        parts.append(_draw_dim_line_h(zx, zx + zw, zy + zh + 11.5, '%g mm' % dw))
        parts.append(_draw_dim_line_v(zy, zy + zh, zx - 10.0, 'wycinek %g mm' % z_dh, '#0369a1', side='left'))
        parts.append('<text x="215" y="%d" text-anchor="middle" font-size="8.0" font-weight="800" fill="#1e293b">%s</text>' % (H - 18, esc(note)))
        parts.append('<text x="215" y="%d" text-anchor="middle" font-size="7.4" font-weight="700" fill="#b91c1c">%s</text>' % (H - 6, esc(foot_txt)))
        parts.append('</svg></div>')
        return '\n'.join(parts)

    # 1. SOB-2 Ø160
    sob2_pil = _ku_pilot_world(by_code['SOB-2'], 'Ø160')
    def draw_sob2_cut(tx, ty, s, is_zoom):
        cx, cy = tx(sob2_pil['z']), ty(sob2_pil['y'])
        r = 80.0 * s
        shape = (
            '<circle cx="%.1f" cy="%.1f" r="%.2f" data-mm-r="80" fill="#fee2e2" fill-opacity="0.82" stroke="#b91c1c" stroke-width="1.6" stroke-dasharray="4,2"/>'
            '<circle cx="%.1f" cy="%.1f" r="%.1f" fill="#0369a1"/>'
        ) % (cx, cy, r, cx, cy, 2.8 if is_zoom else 1.8)
        if not is_zoom:
            return shape, ''
        over = ''.join([
            '<text x="%.1f" y="%.1f" text-anchor="middle" font-size="9.6" font-weight="900" fill="#991b1b" stroke="#fee2e2" stroke-width="2.5" paint-order="stroke">Ø160</text>' % (cx, cy - 8.5),
            '<text x="%.1f" y="%.1f" text-anchor="middle" font-size="7.1" font-weight="800" fill="#0369a1" stroke="#fee2e2" stroke-width="2.2" paint-order="stroke">⊕ 1053; 109,5</text>' % (cx, cy + 12.0),
            _draw_dim_line_h(cx, tx(0), ty(2665) - 10.0, '109,5', '#b91c1c'),
            _draw_dim_line_v(ty(2665), cy, tx(0) + 12.0, '101', '#b91c1c', side='right'),
            '<text x="%.1f" y="%.1f" text-anchor="middle" font-size="6.5" font-weight="800" fill="#166534" stroke="#fcfbf8" stroke-width="2.4" paint-order="stroke">góra 21 mm pod wierzchem</text>' % (tx(152), ty(2665) - 23.0),
        ])
        return shape, over

    # 2. WSB-2 U 140 / R70
    wsb2_pil = _ku_pilot_world(by_code['WSB-2'], 'Ø140')
    def draw_wsb2_cut(tx, ty, s, is_zoom):
        cy = ty(wsb2_pil['y'])
        xb = tx(0)
        xm = tx(wsb2_pil['z'])
        r = 70.0 * s
        shape = (
            '<path d="M%.1f %.1f H%.1f A%.2f %.2f 0 0 0 %.1f %.1f H%.1f Z" fill="#fee2e2" fill-opacity="0.86" stroke="#b91c1c" stroke-width="1.6" stroke-dasharray="4,2"/>'
            '<circle cx="%.1f" cy="%.1f" r="%.1f" fill="#b91c1c"/>'
        ) % (xb, cy - r, xm, r, r, xm, cy + r, xb, xm, cy, 2.5 if is_zoom else 1.5)
        if not is_zoom:
            return shape, ''
        ux = xb - (97.0 + 70.0) * s * 0.48
        over = ''.join([
            '<text x="%.1f" y="%.1f" text-anchor="middle" font-size="7.8" font-weight="900" fill="#991b1b" stroke="#fee2e2" stroke-width="2.2" paint-order="stroke">U 140 / R70</text>' % (ux, cy - 8.0),
            '<text x="%.1f" y="%.1f" text-anchor="middle" font-size="6.4" font-weight="800" fill="#475569" stroke="#fee2e2" stroke-width="2.0" paint-order="stroke">Z=97, Y=2564</text>' % (ux, cy + 12.0),
            _draw_dim_line_h(xm, xb, ty(2665) - 10.0, '97', '#b91c1c'),
            _draw_dim_line_h(xm - r, xb, cy + r + 14.0, 'gł. 167 mm', '#b91c1c'),
        ])
        return shape, over

    # 3. WST 100×140 (pasek 31 mm od góry, widok -Z => strona WSB-2 PO LEWEJ)
    def draw_wst_cut(tx, ty, s, is_zoom):
        xl, xr = min(tx(3186), tx(3086)), max(tx(3186), tx(3086))
        yt, yb = min(ty(2634), ty(2494)), max(ty(2634), ty(2494))
        shape = '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="#fee2e2" fill-opacity="0.86" stroke="#b91c1c" stroke-width="1.6" stroke-dasharray="4,2"/>' % (xl, yt, xr - xl, yb - yt)
        if not is_zoom:
            return shape, ''
        over = ''.join([
            '<text x="%.1f" y="%.1f" text-anchor="middle" font-size="7.2" font-weight="900" fill="#991b1b" stroke="#fee2e2" stroke-width="2.0" paint-order="stroke">100×140</text>' % ((xl + xr) / 2.0, (yt + yb) / 2.0 + 2.5),
            '<text x="%.1f" y="%.1f" text-anchor="middle" font-size="6.6" font-weight="800" fill="#141413" stroke="#fcfbf8" stroke-width="2.2" paint-order="stroke">PASEK 31 MM</text>' % ((xl + xr) / 2.0, ty(2665) - 5.0),
            _draw_dim_line_h(xl, xr, yb + 12.0, '100', '#b91c1c'),
            _draw_dim_line_v(yt, yb, xr + 10.0, '140', '#b91c1c', side='right'),
            '<text x="%.1f" y="%.1f" text-anchor="middle" font-size="6.4" font-weight="700" fill="#166534">kotwy</text>' % (xr + 42.0, (yt + yb) / 2.0 - 3.0),
            '<text x="%.1f" y="%.1f" text-anchor="middle" font-size="6.4" font-weight="700" fill="#166534">na prawo</text>' % (xr + 42.0, (yt + yb) / 2.0 + 6.0),
        ])
        return shape, over

    # 4. SOT Ø25 (x=2850, y=2180; widok -Z => x=2850 PO LEWEJ)
    sot_pil = _ku_pilot_world(by_code['SOT'], 'Ø25')
    def draw_sot_cut(tx, ty, s, is_zoom):
        cx, cy = tx(sot_pil['x']), ty(sot_pil['y'])
        r = 12.5 * s
        shape = '<circle cx="%.1f" cy="%.1f" r="%.2f" data-mm-r="12.5" fill="#fee2e2" fill-opacity="0.9" stroke="#b91c1c" stroke-width="1.5"/>' % (cx, cy, r)
        if not is_zoom:
            return shape, ''
        cxm, cym = tx(2420), ty(2040)
        over = ''.join([
            '<text x="%.1f" y="%.1f" text-anchor="start" font-size="8.0" font-weight="900" fill="#991b1b" stroke="#f3ebd8" stroke-width="2.4" paint-order="stroke">Ø25 (X=2850, Y=2180)</text>' % (cx - 2.0, cy - r - 8.0),
            _draw_dim_line_h(tx(2912), cx, cy + r + 14.0, ''),
            '<text x="%.1f" y="%.1f" text-anchor="start" font-size="7.2" font-weight="800" fill="#b91c1c" stroke="#f3ebd8" stroke-width="2.4" paint-order="stroke">62 mm od SOB-2</text>' % (tx(2912) + 4.0, cy + r + 26.0),
            '<text x="%.1f" y="%.1f" text-anchor="middle" font-size="7.0" font-weight="700" fill="#475569">485 mm od góry (669 mm od dołu)</text>' % (tx(2654), cy + 54.0),
            '<circle cx="%.1f" cy="%.1f" r="%.2f" fill="#f1f5f9" stroke="#64748b" stroke-width="1.1" stroke-dasharray="2,2"/>' % (cxm, cym, 7.5 * s),
            '<text x="%.1f" y="%.1f" text-anchor="end" font-size="6.1" font-weight="700" fill="#475569">Ø15 (od spodu)</text>' % (cxm - 6.0, cym + 2.0),
        ])
        return shape, over

    # 5 & 6. SOP i SOD (514 × 284 mm, wspólna ścisła skala s_shlf = 0.50)
    sop_pil = _ku_pilot_world(by_code['SOP'], 'Ø170')
    def _shelf_card(code, title, center_from_rear, note, foot_txt, extra_right=False, highlight_bg='#f3ebd8'):
        p = by_code[code]
        dw, dh = p['DL'], p['SZ']  # 514, 284
        bw, bh = dw * s_shlf, dh * s_shlf
        W, H = 430, 260
        ox = (W - bw) / 2.0
        oy = 44.0

        def tx(wx):
            return ox + (wx - p['lo']['x']) * s_shlf

        def ty(wz):
            return oy + (wz - p['lo']['z']) * s_shlf

        cx = tx(2654.0)
        cy = ty(p['lo']['z'] + center_from_rear)
        r = 85.0 * s_shlf
        # Notch 25×25 w tylnym prawym narożniku: x=2886..2911, z=18..43
        nx, ny = tx(2886.0), ty(18.0)
        nw, nh = 25.0 * s_shlf, 25.0 * s_shlf

        parts = [
            '<div class="ortho-card">',
            '<div class="ortho-title">%s</div>' % title,
            '<svg viewBox="0 0 %d %d" class="ortho-svg">' % (W, H),
            '<text x="215" y="15" text-anchor="middle" font-size="7.6" font-weight="800" fill="#475569">SKALA 1:1 (%.2f px/mm) • WIDOK Z GÓRY (+Y), TYŁ U GÓRY (Z=18)</text>' % s_shlf,
            '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" data-board="%s" data-mm-w="%g" data-mm-h="%g" fill="%s" stroke="#141413" stroke-width="1.6"/>' % (ox, oy, bw, bh, esc(code), dw, dh, highlight_bg),
            _draw_wood_grain(ox, oy, bw, bh, vertical=False, show_badge=False),
            # U 170 / R85 otwarte OD TYŁU (z=18), ścisłe rx == ry == 85 * s_shlf
            '<path d="M%.1f %.1f V%.1f A%.2f %.2f 0 0 0 %.1f %.1f V%.1f Z" fill="#fee2e2" fill-opacity="0.86" stroke="#b91c1c" stroke-width="1.6" stroke-dasharray="4,2"/>' % (cx - r, oy, cy, r, r, cx + r, cy, oy),
            '<circle cx="%.1f" cy="%.1f" r="2.8" fill="#b91c1c"/>' % (cx, cy),
        ]
        if extra_right:
            # Sugerowane poszerzenie +15–20 mm w prawo po przymiarce kolan
            parts.append('<path d="M%.1f %.1f V%.1f A%.2f %.2f 0 0 1 %.1f %.1f" fill="none" stroke="#b45309" stroke-width="1.4" stroke-dasharray="3,2"/>' % (cx + r + 18 * s_shlf, oy, cy, r, r, cx + 18 * s_shlf, cy + r))
            parts.append('<text x="%.1f" y="%.1f" text-anchor="start" font-size="6.8" font-weight="800" fill="#b45309">+15–20 mm</text>' % (cx + r + 4, oy + 46))
        parts.extend([
            # Podcięcie 25×25
            '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="#fee2e2" stroke="#b91c1c" stroke-width="1.3" stroke-dasharray="2.5,1.5"/>' % (nx, ny, nw, nh),
            '<text x="%.1f" y="%.1f" text-anchor="start" font-size="7.0" font-weight="800" fill="#b91c1c">25×25</text>' % (ox + bw + 4.5, ny + 9.0),
            # Gruba pomarańczowa okleina na przedniej krawędzi (Z=302)
            '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#ea580c" stroke-width="4.5"/>' % (ox, oy + bh, ox + bw, oy + bh),
            '<text x="%.1f" y="%.1f" text-anchor="middle" font-size="7.4" font-weight="900" fill="#9a3412">PRZÓD Z OKLEINĄ ABS (CAŁY — Z=302)</text>' % (ox + bw / 2.0, oy + bh + 12.5),
            '<text x="%.1f" y="%.1f" text-anchor="middle" font-size="9.0" font-weight="900" fill="#991b1b">U 170 / R85</text>' % (cx, cy - 8),
            '<text x="%.1f" y="%.1f" text-anchor="middle" font-size="7.2" font-weight="800" fill="#b91c1c">śr. %s od tyłu</text>' % (cx, cy + 12, _fmt_mm(center_from_rear)),
            _draw_dim_line_h(cx - r, cx + r, oy - 7.0, '170 mm', '#b91c1c'),
            _draw_dim_line_v(oy, cy, ox - 12.0, '%s' % _fmt_mm(center_from_rear), '#b91c1c', side='left'),
            _draw_dim_line_v(oy, oy + bh, ox + bw + 14.0, '284 mm', side='right'),
            _draw_dim_line_h(ox, ox + bw, oy + bh + 28.0, '514 mm (X=2397..2911)'),
            '<text x="215" y="%d" text-anchor="middle" font-size="8.0" font-weight="800" fill="#1e293b">%s</text>' % (H - 18, esc(note)),
            '<text x="215" y="%d" text-anchor="middle" font-size="7.5" font-weight="800" fill="#166534">%s</text>' % (H - 6, esc(foot_txt)),
            '</svg></div>',
        ])
        return '\n'.join(parts)

    return '\n'.join([
        '<div class="ortho-grid">',
        _side_full_and_zoom(
            'SOB-2',
            'SOB-2 (1154 × 304) — DO WYKONANIA Ø160 (CYRKIEL 3D)',
            'Wokół pilota ⊕ 1053; 109,5 (przewiercić Ø5, frezować z obu stron po ~3 mm!)',
            2425, 2665, draw_sob2_cut, face_lbl='OD WS +X', foot_txt='WYJĄĆ TULEJKĘ CENTRUJĄCĄ PRZED WŁĄCZENIEM FREZARKI!'
        ),
        _side_full_and_zoom(
            'WSB-2',
            'WSB-2 (1154 × 300) — KONTROLA U 140 / R70',
            'Otwarte od tyłu Z=0 • środek Z=97, Y=2564 (1053 od dołu)',
            2425, 2665, draw_wsb2_cut, face_lbl='OD ŚCIANKI +X', foot_txt='Sprawdź luz wokół rury RU Ø130 (wystaje 115 mm)'
        ),
        _side_full_and_zoom(
            'WST',
            'WST (1154 × 256) — KONTROLA 100 × 140 (PASEK 31 MM)',
            'Od strony WSB-2 (na widoku -Z po lewej) • X=3086..3186, Y=2494..2634',
            2425, 2665, draw_wst_cut, face_lbl='OD ŚCIANY -Z', foot_txt='BEZ OKLEINY — górne kotwy na lewo od wycięcia (patrząc od kuchni)'
        ),
        _side_full_and_zoom(
            'SOT',
            'SOT (1154 × 516) — KONTROLA Ø25 (PRZEWÓD OKAPU)',
            'Środek X=2850, Y=2180 (62 mm od SOB-2, 485 mm od góry)',
            2000, 2280, draw_sot_cut, face_lbl='OD ŚCIANY -Z', foot_txt='BEZ OKLEINY — KU9-06: przewód z przelotką PRZED dosunięciem SO!'
        ),
        _shelf_card(
            'SOP',
            'SOP (514 × 284) — U 170 / R85 + 25×25',
            sop_pil['z'] - by_code['SOP']['lo']['z'],
            'Pion Ø150: po przymiarce kolan 15° poszerzyć U o 15–20 mm w prawo!',
            'Otwarte od tyłu Z=18 — przód z okleiną cały (zabezpieczyć silikonem)',
            extra_right=True
        ),
        _shelf_card(
            'SOD',
            'SOD (514 × 284) — KU9-02: U 170 / R85 OTWARTE OD TYŁU!',
            120.0,
            'Środek 120 mm od tylnej krawędzi (Z=138, zostaje 79 mm przodu)',
            'PRZÓD CAŁY Z OKLEINĄ — WSUWANA NA 4× 1D.10 BEZ KOLIZJI!',
            extra_right=False,
            highlight_bg='#fff4d6'
        ),
        '</div>',
    ])


def build_widening_map_html(otwory, formatki, model):
    _verify_all_holes(otwory)
    by_code = {p['code']: p for p in otwory}
    fmap = _get_formatki_map(formatki)
    boards_m, _ = _get_model_boards(model)

    s_vert = 0.25  # wspólna ścisła skala 1:1 dla wszystkich 5 płyt pionowych 1154 mm (wys. = 288.5 px)
    vw, vh = 300, 395

    sob2_pil = _ku_pilot_world(by_code['SOB-2'], 'Ø160')
    def cut_sob2(tx, ty, ox, oy, bw, bh, s):
        cx, cy = tx(sob2_pil['z']), ty(sob2_pil['y'])
        r = 80.0 * s
        return (
            '<circle cx="%.1f" cy="%.1f" r="%.2f" data-mm-r="80" fill="#e0f2fe" fill-opacity="0.72" stroke="#0369a1" stroke-width="1.3" stroke-dasharray="3,2"/>'
            '<text x="%.1f" y="%.1f" text-anchor="middle" font-size="6.4" font-weight="800" fill="#0369a1" stroke="#e0f2fe" stroke-width="2.0" paint-order="stroke">Ø160</text>'
        ) % (cx, cy, r, cx, cy - r + 9.0)

    wsb2_pil = _ku_pilot_world(by_code['WSB-2'], 'Ø140')
    def cut_wsb2(tx, ty, ox, oy, bw, bh, s):
        cy = ty(wsb2_pil['y'])
        x_back = tx(0)
        x_mid = tx(wsb2_pil['z'])
        r = 70.0 * s
        sweep = 0 if x_mid < x_back else 1
        return (
            '<path d="M%.1f %.1f H%.1f A%.2f %.2f 0 0 %d %.1f %.1f H%.1f Z" fill="#fee2e2" fill-opacity="0.68" stroke="#b91c1c" stroke-width="1.2" stroke-dasharray="3,2"/>'
            '<text x="%.1f" y="%.1f" text-anchor="middle" font-size="6.4" font-weight="800" fill="#991b1b">U 140</text>'
        ) % (x_back, cy - r, x_mid, r, r, sweep, x_mid, cy + r, x_back, ox + bw / 2.0, cy + r + 8.5)

    sot_pil = _ku_pilot_world(by_code['SOT'], 'Ø25')
    def cut_sot(tx, ty, ox, oy, bw, bh, s):
        cx, cy = tx(sot_pil['x']), ty(sot_pil['y'])
        r = 12.5 * s
        return (
            '<circle cx="%.1f" cy="%.1f" r="%.2f" data-mm-r="12.5" fill="#fee2e2" fill-opacity="0.78" stroke="#b91c1c" stroke-width="1.2" stroke-dasharray="2.5,1.5"/>'
            '<text x="%.1f" y="%.1f" text-anchor="middle" font-size="6.4" font-weight="800" fill="#991b1b">Ø25</text>'
        ) % (cx, cy, r, cx, cy - r - 3.5)

    def cut_wst(tx, ty, ox, oy, bw, bh, s):
        xl, xr = min(tx(3086), tx(3186)), max(tx(3086), tx(3186))
        yt, yb = min(ty(2634), ty(2494)), max(ty(2634), ty(2494))
        return (
            '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="#fee2e2" fill-opacity="0.74" stroke="#b91c1c" stroke-width="1.2" stroke-dasharray="3,2"/>'
            '<text x="%.1f" y="%.1f" text-anchor="start" font-size="6.0" font-weight="800" fill="#991b1b" stroke="#f3ebd8" stroke-width="2.0" paint-order="stroke">100×140</text>'
        ) % (xl, yt, xr - xl, yb - yt, xr + 3.5, (yt + yb) / 2.0 + 2.0)

    sob2 = by_code['SOB-2']
    wsb2 = by_code['WSB-2']
    sot = by_code['SOT']
    wst = by_code['WST']
    sob1 = by_code['SOB-1']

    # Weryfikacja sum z otwory.json
    total_ok = 0
    for code in ('SOB-2', 'SOT', 'WSB-2', 'WST'):
        total_ok += sum(1 for h in by_code[code]['holes'] if h['kind'] == 'FACE' and h['d'] == 5 and not h.get('pin') and not h.get('pilot'))
    assert total_ok == 28, 'Oczekiwano 28 otworów Ø5→Ø7 w kuchni, wyszło %d' % total_ok
    total_blind_5 = sum(
        1 for p in otwory for h in p['holes']
        if h['kind'] == 'FACE' and h['d'] == 5 and (h.get('pin') or h.get('pilot'))
    )
    assert total_blind_5 == 24, 'Oczekiwano 24 ślepych Ø5 w kuchni, wyszło %d' % total_blind_5

    return '''
    <section id="otwory-powiekszenie" class="inv-section">
      <div class="inv-head">
        <h2>01B. Mapa otworów do powiększenia (Ø5 → Ø7 + fazownik) i lista „NIE RUSZAĆ”</h2>
        <span class="badge">28× Ø5→Ø7 • 24× ślepe Ø5 (w tym ⊕ Ø160) • 8× Ø8×35→85</span>
      </div>
      <div class="taknie-grid" style="margin-top:8px">
        <div class="tak-box">
          <div class="tn-badge tak-badge">TAK &#10003; — POWIĘKSZYĆ (28 OTWORÓW)</div>
          <p><strong>Przelotowe Ø5 (widać światło przez całą płytę 18 mm):</strong> przewierć na wylot wiertłem <code>Maro 7 × 50</code> (<code>6.5a</code>) i sfazuj ok. <strong><code>0,5 mm</code></strong> fazownikiem <code>10,4 mm</code> (<code>6.5b</code>) <strong>PO TEJ STRONIE, NA KTÓREJ SĄ ZIELONE KÓŁKA</strong> (tam schowa się łeb konfirmatu <code>7×50</code>).</p>
        </div>
        <div class="nie-box">
          <div class="tn-badge nie-badge">NIE &#10007; — ZOSTAWIĆ W SPOKOJU!</div>
          <p><strong>Ślepe Ø5 (dno na 5 / 10 / 11 mm):</strong> <code>24×</code> otworów w <code>otwory.json</code> — pod podpórki półek, trzpienie <code>Minifix B24</code> i środki otwornic (w tym <strong><code>⊕</code> środek cyrkla <code>Ø160</code> w <code>SOB-2</code></strong> oraz <code>1× SOP Ø5×5</code>) — <strong>nie wiercić Ø7!</strong> Nie ruszać też małych pilotów <strong><code>Ø3</code></strong> ani otworów <strong><code>Ø4</code> w krawędziach</strong> (tam wkręca się gwint konfirmatu!).</p>
        </div>
      </div>
      <div class="hm-legend">
        <span class="hm-lg-item"><span class="hm-dot hm-dot-ok"></span><strong>POSZERZYĆ Ø5 → Ø7 na wylot + fazownik na TYM licu</strong></span>
        <span class="hm-lg-item"><span class="hm-dot hm-dot-no">&#10005;</span><strong>NIE RUSZAĆ (ślepe Ø5: podpórki / B24)</strong></span>
        <span class="hm-lg-item"><span class="hm-dot hm-dot-ctr">&#8853;</span><strong>ŚRODEK CYRKLA / OTWORNICY (Ø5×5 — NIE Ø7!)</strong></span>
        <span class="hm-lg-item"><span class="hm-dot hm-dot-pilot"></span>NIE RUSZAĆ (piloty Ø3: okap / prowadniki F1)</span>
        <span class="hm-lg-item"><span class="hm-dot hm-dot-dowel"></span>Ø8×10 kołki (SOB-1)</span>
        <span class="hm-lg-item"><span class="hm-dot hm-dot-deep"></span>Czoła P1/P3: Ø8×35 → <strong>pogłębić do 85</strong></span>
        <span class="hm-lg-item"><span class="hm-bar-abs"></span>Okleina ABS</span>
      </div>
      %s
      <div class="scroll-hint">← Przewiń tabelę w bok, aby zobaczyć wszystkie kolumny →</div>
      <div class="table-wrap">
        <table class="inv-table">
          <thead>
            <tr><th>FORMATKA (MM)</th><th>DO POSZERZENIA Ø5 → Ø7</th><th>PO KTÓREJ STRONIE FAZOWNIK 10,4 MM</th><th>CZEGO NIE RUSZAĆ NA TEJ FORMATCE</th></tr>
          </thead>
          <tbody>
            <tr><td><strong><code>SOB-2</code></strong> (1154×304)</td><td><strong>10×</strong> (6× od WS + 4× od SO)</td><td><strong>Od WS (+X):</strong> 4× tył (<code>SOT</code>, 9 mm od tyłu) + 2× góra (<code>SOW</code>, 9 mm od góry, 215/265 mm od tyłu).<br><strong>Od SO (-X):</strong> 2× dół (<code>WSD</code>, 9 mm od dołu) + 2× pod skrzynką (<code>WSS</code>, 959 mm od dołu).</td><td><strong>8× ślepe Ø5×10</strong> (<code>4×</code> podpórki <code>WSP</code> od WS, <code>4×</code> podpórki <code>SOD/SOP</code> od SO) + <strong><code>1× ⊕ Ø5×5</code> środek cyrkla <code>Ø160</code></strong> (przewiercić Ø5 pod kołek cyrkla, NIE Ø7!) + <strong>8× piloty Ø3</strong>.</td></tr>
            <tr><td><strong><code>SOT</code></strong> (1154×516)</td><td><strong>3×</strong></td><td><strong>Od zewnątrz / ściany głównej (-Z):</strong> 3× przy samej górnej krawędzi (<code>SOW</code>, 9 mm od góry, 50 / 258 / 466 mm od lewej).</td><td><strong>1× ⊕ Ø5×5</strong> (środek <code>Ø25</code> pod przewód okapu) + <strong>3× Ø15×14 Minifix</strong> od środka (nie ruszać!).</td></tr>
            <tr><td><strong><code>WSB-2</code></strong> (1154×300)</td><td><strong>9×</strong></td><td><strong>Wszystkie 9× od zewnątrz / ścianki (+X):</strong> 3× tył (<code>WST</code>, 9 mm od tyłu) + 2× dół (<code>WSD</code>) + 2× skrzynka (<code>WSS</code>, 959 mm od dołu) + 2× góra (<code>WSW</code>, 215/265 mm od tyłu).</td><td><strong>4× ślepe Ø5×10</strong> (podpórki <code>WSP-1/2</code> od wnętrza WS) + <strong>1× ⊕ Ø5×5</strong> (środek wycięcia <code>U 140</code>).</td></tr>
            <tr><td><strong><code>WST</code></strong> (1154×256)</td><td><strong>6×</strong></td><td><strong>Wszystkie 6× od zewnątrz / ściany głównej (-Z):</strong> 2× góra (<code>WSW</code>, 9 mm od góry), 2× skrzynka (<code>WSS</code>, 195 mm od góry), 2× dół (<code>WSD</code>, 9 mm od dołu) — po 50 mm od boków.</td><td>Wycięcie <code>100×140</code> (już wykonane) + <strong>BEZ okleiny</strong>.</td></tr>
            <tr><td><strong><code>SOB-1</code></strong> (1154×304)</td><td><strong>0× (NIC!)</strong></td><td>— (widoczny bok na <code>Minifix B24</code> i kołki!)</td><td><strong>8× ślepe Ø5</strong> (<code>4× Ø5×10</code> <code>SOD/SOP</code> + <code>4× Ø5×11</code> <code>Minifix B24</code>) + <strong><code>4× Ø8×10</code></strong> + <code>2× Ø3×5</code> okap.</td></tr>
            <tr><td><strong><code>P1</code> / <code>P3</code></strong> (804×400 / 1978×200)</td><td><strong>0× Ø5</strong></td><td>— (średnica <code>Ø8</code> BEZ zmian!)</td><td><strong>8× otwory w czole Ø8×35:</strong> <strong>pogłębić do 85 mm</strong> wiertłem <code>Drel Ø8×250</code> w prowadnicy 3D (<code>P1</code>: 3×, <code>P3</code>: 5×).</td></tr>
            <tr><td><strong><code>SOP</code>, <code>SOD</code>, <code>SOW</code>, <code>WSD</code>, <code>WSS</code>, <code>WSW</code>, <code>WSZ</code>, <code>WSP-1/2</code>, <code>F1</code></strong></td><td><strong>0×</strong></td><td>—</td><td><code>SOP</code>: <code>1× Ø5×5</code> środek <code>U 170</code>; pozostałe: wszystkie <strong><code>Ø4</code> w krawędziach</strong> i puszki <code>Ø35</code> w <code>F1</code> zostawić bez zmian!</td></tr>
          </tbody>
        </table>
      </div>
      <div class="hm-grid">
        %s
        <div class="hm-card hm-card-wide">
          <div class="hm-head-row">
            %s
            <div style="flex:1;min-width:0">
              <div class="hm-title"><span><code>SOB-2</code> (1154 × 304 mm) — OBIE STRONY! (skala 1:1 = %.2f px/mm)</span><span class="hm-pill hm-pill-ok">10× Ø5→Ø7 • 8× ślepe + 1× ⊕ Ø160</span></div>
              <div class="hm-sub">Najbardziej podchwytliwa płyta w kuchni: <strong>10×</strong> przelotowe do poszerzenia, <strong>8×</strong> ślepe <code>Ø5×10</code> (NIE ruszać!), <strong><code>1× ⊕ Ø5×5</code></strong> (środek cyrkla <code>Ø160</code> — przewiercić <code>Ø5</code> pod kołek, <strong>NIE <code>Ø7</code>!</strong>) oraz <strong>8× piloty <code>Ø3</code></strong>.</div>
            </div>
          </div>
          %s
          <div class="hm-subgrid">
            <div><div class="hm-face-lbl">Strona od WS (+X) — 1) Wiertło Ø7 na wylot + 2) Fazownik 10,4 mm NA TYM LICU (6×)</div>%s</div>
            <div><div class="hm-face-lbl">Strona od SO (-X) — 1) Wiertło Ø7 na wylot + 2) Fazownik 10,4 mm NA TYM LICU (4×)</div>%s</div>
          </div>
        </div>
        <div class="hm-card hm-card-wide">
          <div class="hm-head-row">
            %s
            <div style="flex:1;min-width:0">
              <div class="hm-title"><span><code>WSB-2</code> (1154 × 300 mm) — OBIE STRONY (skala 1:1 = %.2f px/mm)</span><span class="hm-pill hm-pill-ok">9× Ø5→Ø7 • 4× ślepe + 1× ⊕ U 140</span></div>
              <div class="hm-sub">Wszystkie 9 fazowników robisz <strong>od zewnątrz (od ścianki +X)</strong> — wpuścić łby <strong>~0,5 mm poniżej lica</strong> (zostaje tylko 2 mm luzu do ścianki!). Na wewnętrznym licu od <code>WS</code> są wyłącznie ślepe otwory pod podpórki.</div>
            </div>
          </div>
          %s
          <div class="hm-subgrid">
            <div><div class="hm-face-lbl">Strona od ścianki (+X) — 1) Wiertło Ø7 na wylot + 2) Fazownik 10,4 mm NA TYM LICU (9×)</div>%s</div>
            <div><div class="hm-face-lbl">Strona od wnętrza WS (-X) — Tylko ślepe / orientacyjne — NIE wiercić Ø7!</div>%s</div>
          </div>
        </div>
        <div class="hm-card">
          <div class="hm-head-row">
            %s
            <div style="flex:1;min-width:0">
              <div class="hm-title"><span><code>SOT</code> (1154 × 516 mm)</span><span class="hm-pill hm-pill-ok">3× Ø5→Ø7 • 1× ⊕ Ø25</span></div>
              <div class="hm-sub">Skala 1:1 (%.2f px/mm). Otworu <code>Ø5×5</code> (<code>Ø25</code>) nie poszerzać na <code>Ø7</code>! Przerywane <code>Ø15</code> to gniazda Minifix od spodu.</div>
            </div>
          </div>
          %s
          <div class="hm-face-lbl">Strona od ściany (-Z) — 1) Wiertło Ø7 na wylot + 2) Fazownik 10,4 mm NA TYM LICU (3×)</div>
          %s
        </div>
        <div class="hm-card">
          <div class="hm-head-row">
            %s
            <div style="flex:1;min-width:0">
              <div class="hm-title"><span><code>WST</code> (1154 × 256 mm)</span><span class="hm-pill hm-pill-ok">6× Ø5→Ø7</span></div>
              <div class="hm-sub">Skala 1:1 (%.2f px/mm). 2× góra (<code>WSW</code>), 2× pod skrzynką (<code>WSS</code>, 195 mm od góry) i 2× dół (<code>WSD</code>).</div>
            </div>
          </div>
          %s
          <div class="hm-face-lbl">Strona od ściany (-Z) — 1) Wiertło Ø7 na wylot + 2) Fazownik 10,4 mm NA TYM LICU (6×)</div>
          %s
        </div>
        <div class="hm-card hm-card-wide hm-card-stop">
          <div class="hm-head-row">
            %s
            <div style="flex:1;min-width:0">
              <div class="hm-title"><span><code>SOB-1</code> (1154 × 304 mm) — WIDOCZNY BOK (skala 1:1 = %.2f px/mm)</span><span class="hm-pill hm-pill-no">0× Ø7 — NIC NIE POSZERZAĆ!</span></div>
              <div class="hm-sub">Wszystkie 8 otworów <code>Ø5</code> od wnętrza <code>SO</code> są <strong>ślepe</strong> (<code>4× Ø5×10</code> podpórki <code>SOD/SOP</code> + <code>4× Ø5×11</code> krótkie trzpienie <code>Minifix B24</code>), plus <strong><code>4×</code> grube <code>Ø8×10</code></strong> pod kołki i <code>2× Ø3×5</code> okap. Zewnętrzne lico jest gładkie!</div>
            </div>
          </div>
          %s
          <div class="hm-subgrid">
            <div><div class="hm-face-lbl">Strona od wnętrza SO (+X) — Tylko ślepe / orientacyjne — NIE wiercić Ø7!</div>%s</div>
            <div><div class="hm-face-lbl">Strona zewnętrzna (-X) — Gładkie lico — 0 otworów, NIE wiercić!</div>%s</div>
          </div>
        </div>
      </div>
    </section>
    ''' % (
        _render_ku_compare_strip(otwory, formatki, model),
        _render_ku_p1_p3_card(otwory, formatki, model),
        _render_ku_mini_loc('SOB-2'), s_vert,
        _ku_howto_box('Jak rozpoznać i jak położyć na stole', '<code>SOB-2</code> (<strong>304 mm</strong>) ma <strong>10×</strong> przelotowe + <strong><code>⊕</code> środek <code>Ø160</code></strong> + <strong><code>8× Ø3</code></strong> (bez wycięcia <code>U</code>!). Na start połóż stroną z <strong><code>6× Ø3</code></strong> (prowadniki <code>F1</code>) <strong>do stołu</strong> i okleiną po lewej → fazujesz 6× zielone (<code>+X</code>); potem odwróć i sfazuj 4× zielone (<code>-X</code>).'),
        _render_kuchnia_face_svg(sob2, 'A', 'z', 'y', ('PRZÓD (OKLEINA)', 'TYŁ', 'GÓRA (SOW)', 'DÓŁ'), s_vert, fmap, boards_m, flip_w=True, cutout_fn=cut_sob2, width=vw, height=vh, extra_note='⊕ (1053; 109,5) = środek cyrkla Ø160 — NIE Ø7!'),
        _render_kuchnia_face_svg(sob2, 'B', 'z', 'y', ('TYŁ', 'PRZÓD (OKLEINA)', 'GÓRA (SOW)', 'DÓŁ'), s_vert, fmap, boards_m, flip_w=False, cutout_fn=cut_sob2, width=vw, height=vh),
        _render_ku_mini_loc('WSB-2'), s_vert,
        _ku_howto_box('Jak rozpoznać i jak położyć na stole', '<code>WSB-2</code> (<strong>300 mm</strong> — o 4 mm węższa od <code>SOB-1/2</code>!) ma wycięcie <strong><code>U 140 / R70</code></strong> od tyłu + <strong>9×</strong> przelotowe + <strong><code>0× Ø3</code></strong>. Połóż stroną z <code>4×</code> ślepymi <code>Ø5×10</code> (<code>WSP</code>) <strong>do stołu</strong> i okleiną po lewej — łby wpuścić <code>-0,5 mm</code>!'),
        _render_kuchnia_face_svg(wsb2, 'A', 'z', 'y', ('PRZÓD (OKLEINA)', 'TYŁ', 'GÓRA (WSW)', 'DÓŁ'), s_vert, fmap, boards_m, flip_w=True, cutout_fn=cut_wsb2, width=vw, height=vh, extra_note='Łby konfirmatów wpuścić -0,5 mm!'),
        _render_kuchnia_face_svg(wsb2, 'B', 'z', 'y', ('TYŁ', 'PRZÓD (OKLEINA)', 'GÓRA (WSW)', 'DÓŁ'), s_vert, fmap, boards_m, flip_w=False, cutout_fn=cut_wsb2, width=vw, height=vh),
        _render_ku_mini_loc('SOT'), s_vert,
        _ku_howto_box('Jak rozpoznać i jak położyć na stole', '<code>SOT</code> (<code>1154×516</code>, <strong>BEZ okleiny</strong>): od środka ma <strong><code>3×</code> duże gniazda <code>Ø15×14</code> Minifix</strong> → połóż dużymi gniazdami <strong><code>Ø15</code> DO STOŁU</strong>! Wtedy u góry masz dokładnie <code>3× Ø5→Ø7</code> przy górnej krawędzi (<code>SOW</code>).'),
        _render_kuchnia_face_svg(sot, 'B', 'x', 'y', ('PRAWA (SOB-2)', 'LEWA (SOB-1)', 'GÓRA (SOW)', 'DÓŁ'), s_vert, fmap, boards_m, flip_w=True, cutout_fn=cut_sot, opp_markers=lambda h: h['d'] == 15, width=vw, height=vh, extra_note='3× Ø15×14 OD SPODU (DO STOŁU!)'),
        _render_ku_mini_loc('WST'), s_vert,
        _ku_howto_box('Jak rozpoznać i jak położyć na stole', '<code>WST</code> (<code>1154×256</code>, <strong>BEZ okleiny</strong>, najwęższa z płyt <code>1154 mm</code>) ma wycięcie <strong><code>100×140</code></strong>. Połóż tak, aby wycięcie <code>100×140</code> było po <strong>LEWEJ u góry</strong> (strona <code>WSB-2</code>, widok <code>-Z</code> od ściany głównej) → u góry masz wszystkie <code>6× Ø5→Ø7</code>.'),
        _render_kuchnia_face_svg(wst, 'B', 'x', 'y', ('PRAWA (WSB-2)', 'LEWA (SOB-2)', 'GÓRA (WSW)', 'DÓŁ'), s_vert, fmap, boards_m, flip_w=True, cutout_fn=cut_wst, width=vw, height=vh),
        _render_ku_mini_loc('SOB-1'), s_vert,
        _ku_howto_box('Jak rozpoznać i jak położyć na stole', '<code>SOB-1</code> (<strong>304 mm</strong>) = <strong><code>0×</code> przelotowych</strong>, <strong>gładkie zewnętrzne lico</strong>, od środka <strong><code>4×</code> grube <code>Ø8×10</code></strong> pod kołki (<code>u=1145: 60 i 260 mm</code> od tyłu; <code>u=319, 839: 9 mm</code>) + <code>4× Ø5×11</code> (<code>B24</code>) + <code>4× Ø5×10</code> (<code>SOD/SOP</code>) + <code>2× Ø3×5</code> (okap). Odłóż na bok — NIE wiercić <code>Ø7</code>!'),
        _render_kuchnia_face_svg(sob1, 'A', 'z', 'y', ('PRZÓD (OKLEINA)', 'TYŁ', 'GÓRA (SOW)', 'DÓŁ'), s_vert, fmap, boards_m, flip_w=True, cutout_fn=None, width=vw, height=vh, extra_note='Kołki Ø8×10 (u=1145): 60 i 260 mm od tyłu — NIE Ø7!'),
        _render_kuchnia_face_svg(sob1, 'B', 'z', 'y', ('TYŁ', 'PRZÓD (OKLEINA)', 'GÓRA (SOW)', 'DÓŁ'), s_vert, fmap, boards_m, flip_w=False, cutout_fn=None, width=vw, height=vh),
    )


def main():
    model = load_model()
    otwory = load_otwory()
    formatki = load_formatki()
    podsum = load_podsumowanie()
    stan = git_stamp()

    toc_chips = ['<a id="toc-inv" class="toc-chip" href="#inwentarz"><span class="tn">00</span> Inwentarz</a>']
    cards_html = []
    widening_html = build_widening_map_html(otwory, formatki, model)
    cutout_html = build_cutout_sheet_kuchnia(otwory, formatki, model)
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
<title>Kuchnia — Instrukcja montażu krok po kroku (styl IKEA)</title>
<style>%s</style>
</head>
<body>
<main class="page">
  <section class="cover">
    <div class="cover-top">
      <div>
        <div class="brand-row">
          <span class="ikea-badge">KUCHNIA • WARIANT A</span>
          <span class="ikea-badge" style="background:#ffe299;color:#141413">12 KROKÓW • OFFLINE</span>
        </div>
        <h1>Instrukcja montażu kuchni — książeczka 2D</h1>
        <p class="cover-sub">Szafka otwarta <code>WS</code>, szafka okapowa <code>SO</code> z okapem <code>Ciarko DUO 55</code> i frontem <code>F1</code>, półka LED <code>P1 + P3</code> na prętach <code>M8</code>. Płyta <code>Egger H3710 ST12 Orzech Carini 18 mm</code>.</p>
      </div>
      <div class="cover-actions">
        <a class="btn" href="montaz_3d.html">Otwórz podgląd 3D</a>
        <button id="btn-warn" class="btn" type="button">Tylko kroki z ostrzeżeniami TAK/NIE</button>
        <button id="btn-print" class="btn btn-primary" type="button">Drukuj / Zapisz PDF</button>
      </div>
    </div>
    <div class="order-ribbon">
      Zatwierdzona kolejność montażu (2026-12-29, poprawki audytu v9: KU9-01, KU9-02, KU9-03, KU9-06):
      WS → SO → Kanał spiro Ø150 → Okap DUO 55 → Półki / WSZ / F1 → Pręty M8 → Półka LED P1 + P3.
    </div>
  </section>

  <nav id="spis" class="toc-bar" aria-label="Spis treści kroków">
    <div class="toc-head">
      <span>SPIS TREŚCI (KLIKNIJ KROK, ABY PRZEJŚĆ)</span>
      <span id="prog-txt">0 / 12 ukończono</span>
    </div>
    <div class="toc-chips">%s</div>
  </nav>

  %s

  %s

  <footer class="footer">
    Wygenerowano z <code>kuchnia/model.js</code>, <code>wyniki/formatki.csv</code>, <code>wyniki/otwory.json</code> i <code>OKUCIA-01</code> (stan modelu: %s). Zero zewnętrznych CDN — działa w pełni offline.
  </footer>
</main>
<a class="back-top" href="#spis">&#8593; Spis</a>
<script>%s</script>
</body>
</html>
''' % (
        CSS,
        '\n'.join(toc_chips),
        build_inventory_html(formatki, otwory, podsum),
        '\n'.join(cards_html),
        esc(stan),
        JS,
    )

    with open(WYJ, 'w', encoding='utf-8') as f:
        f.write(doc)
    print('zapisano', WYJ, len(STEPS), 'kroków,', len(doc), 'bajtów')


if __name__ == '__main__':
    main()
