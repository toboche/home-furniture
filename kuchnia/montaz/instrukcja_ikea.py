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


def build_cutout_sheet_kuchnia():
    """Rysunki ortograficzne 2D wycięć ręcznych kuchni (do sprawdzenia w Kroku 01)."""
    return '''
    <div class="ortho-grid">
      <div class="ortho-card">
        <div class="ortho-title">WSB-2 (1154 × 300) — WYCIĘCIE U NA RURĘ RU</div>
        <svg viewBox="0 0 260 155" class="ortho-svg">
          <path d="M24 20 H236 V132 H24 V88 H74 A22 22 0 0 0 74 44 H24 Z" fill="#f3efe6" stroke="#141413" stroke-width="1.8"/>
          <path d="M24 44 H74 A22 22 0 0 1 74 88 H24" fill="#fee2e2" stroke="#b91c1c" stroke-width="1.8" stroke-dasharray="4,2"/>
          <circle cx="74" cy="66" r="2.8" fill="#b91c1c"/>
          <text x="104" y="69" font-size="9.5" font-weight="800" fill="#b91c1c">R70 (140)</text>
          <text x="150" y="39" text-anchor="middle" font-size="9" font-weight="700">ŚRODEK: Z=97, Y=2564</text>
          <text x="150" y="114" text-anchor="middle" font-size="9" fill="#166534" font-weight="700">OTWARTE OD TYŁU (Z=0)</text>
          <text x="130" y="146" text-anchor="middle" font-size="8.6" fill="#4b5563">Już wycięte — sprawdź luz wokół rury Ø130</text>
        </svg>
      </div>
      <div class="ortho-card">
        <div class="ortho-title">WST (1154 × 256) — WYCIĘCIE 100 × 140</div>
        <svg viewBox="0 0 260 155" class="ortho-svg">
          <path d="M28 18 H232 V38 H160 V98 H232 V134 H28 Z" fill="#f3efe6" stroke="#141413" stroke-width="1.8"/>
          <rect x="160" y="38" width="72" height="60" fill="#fee2e2" stroke="#b91c1c" stroke-width="1.8" stroke-dasharray="4,2"/>
          <text x="196" y="71" text-anchor="middle" font-size="9.5" font-weight="800" fill="#b91c1c">100 × 140</text>
          <text x="196" y="31" text-anchor="middle" font-size="8.0" font-weight="800" fill="#141413">PASEK 31 MM</text>
          <circle cx="76" cy="52" r="4" fill="#166534"/><circle cx="122" cy="52" r="4" fill="#166534"/>
          <text x="96" y="72" text-anchor="middle" font-size="8.4" font-weight="700" fill="#166534">KOTWY NA LEWO</text>
          <text x="130" y="146" text-anchor="middle" font-size="8.6" fill="#4b5563">Od prawej krawędzi (strona WSB-2)</text>
        </svg>
      </div>
      <div class="ortho-card">
        <div class="ortho-title">SOP (514 × 284) — WYCIĘCIE U + PODCIĘCIE 25×25</div>
        <svg viewBox="0 0 260 155" class="ortho-svg">
          <path d="M24 22 H92 V64 A38 26 0 0 0 168 64 V22 H214 V40 H236 V130 H24 Z" fill="#f3efe6" stroke="#141413" stroke-width="1.8"/>
          <path d="M92 22 V64 A38 26 0 0 0 168 64 V22 Z" fill="#fee2e2" stroke="#b91c1c" stroke-width="1.6" stroke-dasharray="4,2"/>
          <rect x="214" y="22" width="22" height="18" fill="#fee2e2" stroke="#b91c1c" stroke-width="1.5" stroke-dasharray="3,2"/>
          <text x="130" y="54" text-anchor="middle" font-size="9" font-weight="800" fill="#b91c1c">U 170 (+15–20 W PRAWO)</text>
          <text x="218" y="52" text-anchor="middle" font-size="8.2" font-weight="700" fill="#b91c1c">25×25</text>
          <line x1="24" y1="130" x2="236" y2="130" stroke="#166534" stroke-width="3"/>
          <text x="130" y="146" text-anchor="middle" font-size="8.6" fill="#4b5563">Otwarte od tyłu (Z=18); przód cały z okleiną</text>
        </svg>
      </div>
      <div class="ortho-card">
        <div class="ortho-title">SOD (514 × 284) — KU9-02: U OTWARTE OD TYŁU!</div>
        <svg viewBox="0 0 260 155" class="ortho-svg">
          <path d="M24 22 H84 V74 A46 28 0 0 0 176 74 V22 H214 V40 H236 V130 H24 Z" fill="#ffe39a" stroke="#141413" stroke-width="1.8"/>
          <path d="M84 22 V74 A46 28 0 0 0 176 74 V22 Z" fill="#fee2e2" stroke="#b91c1c" stroke-width="1.8" stroke-dasharray="4,2"/>
          <rect x="214" y="22" width="22" height="18" fill="#fee2e2" stroke="#b91c1c" stroke-width="1.5" stroke-dasharray="3,2"/>
          <text x="130" y="56" text-anchor="middle" font-size="9.2" font-weight="800" fill="#b91c1c">U 170 / R85</text>
          <text x="130" y="71" text-anchor="middle" font-size="7.8" font-weight="700" fill="#b91c1c">ŚR. 120 OD TYŁU</text>
          <text x="218" y="52" text-anchor="middle" font-size="8.2" font-weight="700" fill="#b91c1c">25×25</text>
          <line x1="24" y1="130" x2="236" y2="130" stroke="#166534" stroke-width="3"/>
          <text x="130" y="146" text-anchor="middle" font-size="8.6" font-weight="700" fill="#166534">PRZÓD CAŁY — WSUWANA BEZ KOLIZJI!</text>
        </svg>
      </div>
    </div>
    '''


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
            '<strong>Wycięcia już wykonane przez użytkownika (kontrola przed montażem):</strong> sprawdź wymiary wycięć ręcznych w <code>WSB-2</code> (<code>U 140 / R70</code> od tyłu), <code>WST</code> (<code>100 × 140</code> od prawej, pasek <code>31 mm</code> od góry), <code>SOP</code> (<code>U 170</code> od tyłu + podcięcie <code>25 × 25</code>), <code>SOT</code> (<code>Ø25</code> w <code>X=2850, Y=2180</code>) oraz <strong><code>SOD</code>: wycięcie <code>U</code> otwarte OD TYŁU (<code>170 / R85</code>, środek <code>120 mm</code> od tylnej krawędzi — <code>KU9-02</code>!) + podcięcie <code>25 × 25</code></strong>.',
            '<strong>Otwór <code>Ø160 mm</code> w <code>SOB-2</code> (do wykonania):</strong> przewierć środek CNC <code>Ø5</code> na wylot; wyosiuj płytkę cyrkla 3D <code>druk3d/cyrkiel_frezarka_fi160.stl</code> na frezie <code>Ø10 mm</code> tulejką <code>tulejka_centrujaca_frez10.stl</code>, przykręć do stopy frezarki, <strong>WYJMIJ tulejkę przed włączeniem!</strong> Włóż kołek <code>Ø5</code> z <code>1D.10</code> w gniazdo <code>R=75 mm</code> i wyfrezuj <code>Ø160</code> z obu stron (płyta podparta!), schodząc po <code>~3 mm</code> na przejście.',
            '<strong>Poszerzenie i pogłębienie konfirmatów (28 otworów):</strong> przelotowe <code>Ø5 → Ø7</code> poszerz wiertłem stopniowym <code>Maro 7 × 50</code> (<code>6.5a</code>) i pogłęb łby fazownikiem <code>10,4 mm</code> (<code>6.5b</code>) o <code>~0,5 mm</code> w <strong>4 formatkach</strong>: <code>SOB-2</code> (<code>10×</code>), <code>SOT</code> (<code>3×</code>), <code>WSB-2</code> (<code>9×</code>) i <code>WST</code> (<code>6×</code>) — dokładne pozycje i lista otworów, których <strong>NIE wolno ruszać</strong> (<code>24×</code> ślepe <code>Ø5</code> + <code>Ø3</code> + krawędzie <code>Ø4</code>), znajdują się na mapie poniżej: <a href="#otwory-powiekszenie"><strong>01B Mapa otworów Ø5 → Ø7</strong></a>.',
            '<strong>Pogłębienie <code>Ø8 × 35 → 85 mm</code> w <code>P1</code> i <code>P3</code>:</strong> złóż prowadnicę 3D <code>prowadnica_wiertla_8mm.stl</code> z <code>2× SKF 608-2Z</code> (<code>6.7</code>) + tuleją <code>34,1 mm</code>; naklej flagę z taśmy na wiertle <code>Drel Ø8 × 250</code> (<code>6.2</code>) dokładnie na <strong><code>140,0 mm</code></strong>; wsuń wiertło w otwór CNC do wycentrowania, zaciśnij ściskiem i pogłębiaj partiami.',
            '<strong>Rowki LED i impregnacja:</strong> wyfrezuj rowki <code>17,2 × 6 mm</code> (oś <code>39,1 mm</code> od krawędzi) w spodzie <code>P1</code> i <code>P3</code> (w tym przejście narożne <code>48,2 mm</code> w <code>P1</code>). Krawędzie wycięć przy okapie (<code>SOD</code>, <code>SOP</code>) i rowki zabezpiecz silikonem bezbarwnym lub lakierem.',
        ],
        tak_nie=(
            'WYJĄĆ <code>tulejka_centrujaca_frez10.stl</code> przed włączeniem frezarki; frezować <code>Ø160</code> z obu stron po <code>~3 mm</code>; sprawdzić, czy wycięcie <code>U</code> w <code>SOD</code> jest otwarte <strong>OD TYŁU</strong> (<code>KU9-02</code>).',
            'NIE włączać frezarki z założoną tulejką centrującą; NIE pogłębiać otworów w <code>P1</code>/<code>P3</code> z ręki bez prowadnicy 3D (zostaje tylko <code>5 mm</code> ścianki z każdej strony!).'
        ),
        extra_html=build_cutout_sheet_kuchnia(),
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


def build_inventory_html(formatki, otwory, podsum):
    hmap = count_holes_by_prefix(otwory)
    f_rows = []
    for r in formatki:
        kod = r['KOD']
        szt = r['SZT']
        dl = r['DL']
        sz = r['SZ']
        okl = r['OKLEINA'] or '—'
        h_cnt = hmap.get(kod, 0)
        if kod == 'F1':
            h_txt = '3 puszki Ø35'
        else:
            h_txt = '%d otw.' % h_cnt if h_cnt else 'brak CNC'
        f_rows.append(
            '<tr><td><strong>%s</strong></td><td>%s</td><td><code>%s × %s</code></td>'
            '<td class="num">%s</td><td>%s</td><td>%s</td></tr>'
            % (esc(kod), esc(r['NAZWA']), esc(dl), esc(sz), esc(szt), esc(okl), esc(h_txt))
        )

    o_rows = []
    for kod, nazwa, ilosc, gdzie, uwaga in OKUCIA_ROWS:
        is_warn = any(w in uwaga for w in ('ODRZUCIĆ', 'PUŁAPKA', 'BEZ ', 'NIE ', 'KU9-'))
        cls = ' class="row-warn"' if is_warn else ''
        o_rows.append(
            '<tr%s><td><code>%s</code></td><td>%s</td><td class="num">%s</td><td>%s</td><td>%s</td></tr>'
            % (cls, esc(kod), esc(nazwa), esc(ilosc), esc(gdzie), esc(uwaga))
        )

    return '''
    <section id="inwentarz" class="inv-section">
      <div class="section-head">
        <h2>Inwentarz przed startem — Kuchnia (Egger H3710 Orzech Carini 18 mm)</h2>
        <div class="inv-meta">
          <span><strong>%d</strong> formatek korpus/front (<code>%.2f m²</code>) + <code>6</code> frontów METOD</span>
          <span><strong>%d</strong> konfirmatów <code>7×50</code></span>
          <span><strong>%d</strong> Minifix <code>B24</code> + <strong>%d</strong> kołków <code>Ø8×30</code></span>
          <span><strong>%d</strong> otworów CNC (<code>%d</code> kolizji)</span>
        </div>
      </div>
      <div class="inv-tabs">
        <details open>
          <summary>1. Formatki z <code>wyniki/formatki.csv</code> (%d pozycji / %d szt.)</summary>
          <div class="tbl-wrap">
            <table>
              <thead><tr><th>KOD</th><th>ELEMENT</th><th>DL × SZ (MM)</th><th>SZT</th><th>OKLEINA</th><th>OTWORY CNC</th></tr></thead>
              <tbody>%s</tbody>
            </table>
          </div>
        </details>
        <details open>
          <summary>2. Paczki okuć i materiałów <code>OKUCIA-01</code> (z zaznaczeniem pułapek!)</summary>
          <div class="tbl-wrap">
            <table>
              <thead><tr><th>KOD</th><th>POZYCJA</th><th>ILOŚĆ</th><th>KROK</th><th>UWAGI MONTAŻOWE</th></tr></thead>
              <tbody>%s</tbody>
            </table>
          </div>
        </details>
      </div>
    </section>
    ''' % (
        podsum['formatki']['sztuki'],
        podsum['formatki']['m2'],
        podsum['laczniki']['konfirmaty'],
        4,
        podsum['laczniki']['kolki'],
        podsum['otwory_lacznie'],
        podsum['kolizje_otworow'],
        podsum['formatki']['pozycje'],
        podsum['formatki']['sztuki'],
        '\n'.join(f_rows),
        '\n'.join(o_rows),
    )


def render_step_card(model, idx, step):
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

    extra = step.get('extra_html', '')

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
.inv-meta{display:flex;gap:10px;flex-wrap:wrap;font-size:13px;margin-bottom:12px}
.inv-meta span{padding:4px 9px;border-radius:6px;background:var(--background,#f4f2ec);border:1px solid var(--border,#d4cfc4)}
details{margin-top:10px;border:1px solid var(--border,#d4cfc4);border-radius:8px;padding:8px 10px}
summary{cursor:pointer;font-weight:800;font-size:14px;padding:4px 2px}
.tbl-wrap{overflow-x:auto;margin-top:8px}
table{width:100%;border-collapse:collapse;font-size:12.5px;min-width:560px}
th,td{text-align:left;padding:6px 8px;border-bottom:1px solid var(--border,#e5e0d5);vertical-align:top}
th{font-size:11.5px;letter-spacing:0.04em;text-transform:uppercase;color:var(--muted-foreground,#57534e);background:var(--background,#f6f4ef)}
td.num{text-align:right;font-variant-numeric:tabular-nums;white-space:nowrap}
tr.row-warn td{background:rgba(220,38,38,0.06)}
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
.ortho-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px;margin:12px 0}
.ortho-card{background:#fcfbf8;color:#141413;border:1.5px solid #d4cfc4;border-radius:9px;padding:8px}
.ortho-title{font-size:11px;font-weight:800;text-align:center;margin-bottom:4px;color:#141413}
.hm-legend{display:flex;flex-wrap:wrap;gap:10px 16px;align-items:center;font-size:12.5px;margin:10px 0 12px;padding:8px 12px;border-radius:8px;background:var(--content,#f7f5f0);border:1px solid var(--border,#d4cfc4)}
.hm-lg-item{display:inline-flex;align-items:center;gap:6px}
.hm-dot{display:inline-block;width:12px;height:12px;border-radius:50%;flex:none}
.hm-dot-ok{background:#16a34a;border:2px solid #14532d;box-shadow:0 0 0 2px #dcfce7 inset}
.hm-dot-no{background:#fee2e2;border:2px solid #b91c1c;color:#b91c1c;font-size:9px;font-weight:900;line-height:9px;text-align:center}
.hm-dot-pilot{background:#e5e7eb;border:1.5px solid #6b7280;width:9px;height:9px}
.hm-dot-deep{background:#fef3c7;border:2px solid #d97706}
.table-wrap{overflow-x:auto;-webkit-overflow-scrolling:touch;max-width:100%}
.hm-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;margin:12px 0}
.hm-card{background:#fcfbf8;color:#141413;border:1.5px solid #d4cfc4;border-radius:10px;padding:10px;break-inside:avoid}
.hm-card-wide{grid-column:1 / -1}
.hm-card-stop{border:2px solid #b91c1c;background:#fff8f8}
.hm-title{font-size:12.5px;font-weight:900;margin-bottom:2px;color:#141413;display:flex;flex-wrap:wrap;justify-content:space-between;gap:6px;align-items:center}
.hm-sub{font-size:11.5px;color:#44403c;margin-bottom:6px;line-height:1.35}
.hm-pill{font-size:10.5px;font-weight:900;padding:2px 7px;border-radius:999px;white-space:nowrap}
.hm-pill-ok{background:#dcfce7;color:#14532d;border:1px solid #166534}
.hm-pill-no{background:#fee2e2;color:#7f1d1d;border:1px solid #b91c1c}
.hm-subgrid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}
.hm-subgrid-3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px}
.hm-face-lbl{font-size:11px;font-weight:800;text-align:center;color:#1f2937;margin-bottom:2px}
.hm-svg{display:block;width:100%;height:auto}
.step-list{margin:10px 0 0;padding-left:20px}
.step-list li{font-size:14px;margin-bottom:7px}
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
@media (max-width:520px){
  .page{padding:10px 8px 48px}
  .cover,.step-card,.inv-section{padding:12px}
  .step-num{min-width:44px;height:44px;font-size:22px}
  .toc-bar{position:static}
}
@media print{
  body{background:#ffffff !important;color:#000000 !important}
  .toc-bar,.cover-actions,.done-toggle,.back-top{display:none !important}
  .page{max-width:none;padding:0}
  .cover,.step-card,.inv-section{border-color:#000000;box-shadow:none;break-inside:avoid}
  .hm-card{break-inside:avoid}
  #otwory-powiekszenie{break-inside:auto}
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
  var btnPrint=document.getElementById('btn-print');
  if(btnPrint)btnPrint.addEventListener('click',function(){window.print();});
  var btnWarn=document.getElementById('btn-warn');
  if(btnWarn)btnWarn.addEventListener('click',function(){
    var on=document.body.classList.toggle('only-warn');
    btnWarn.classList.toggle('btn-active',on);
    btnWarn.textContent=on?'Pokaż wszystkie kroki':'Tylko kroki z ostrzeżeniami TAK/NIE';
  });
  sync();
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
    pos = {
        u_ax: p['lo'][u_ax] + du,
        v_ax: p['lo'][v_ax] + h['v'],
        t_ax: p['hi'][t_ax] if h['side'] == 'A' else p['lo'][t_ax],
    }
    return pos


def _fmt_mm(val):
    r = round(val)
    if abs(val - r) < 0.05:
        return '%d' % r
    return ('%.1f' % val).replace('.', ',')


def _render_kuchnia_face_svg(p, side_filter, w_ax, h_ax, labels, flip_w=False, cutout_fn=None, width=260, height=220):
    """Rysuje skalowany widok jednego lica formatki kuchni z zaznaczeniem TAK (Ø5→Ø7) i NIE (ślepe Ø5, piloty Ø3)."""
    x0, x1 = p['lo'][w_ax], p['hi'][w_ax]
    y0, y1 = p['lo'][h_ax], p['hi'][h_ax]
    dw = x1 - x0
    dh = y1 - y0
    # Marginesy pod opisy krawędzi
    ml, mr, mt, mb = 36, 36, 26, 28
    avail_w = width - ml - mr
    avail_h = height - mt - mb
    # Dla wysokich, wąskich boków utrzymujemy czytelną szerokość, skalując pion nieco bardziej kompaktowo
    sx = avail_w / dw
    sy = avail_h / dh
    # Zamiast skrajnie chudego paska (1154×256) używamy spójnego rozciągnięcia tylko do czytelnego kadru
    if sx / sy > 2.2:
        sx = sy * 2.2
    elif sy / sx > 2.2:
        sy = sx * 2.2
    bw = dw * sx
    bh = dh * sy
    ox = ml + (avail_w - bw) / 2.0
    oy = mt + (avail_h - bh) / 2.0

    def tx(wx):
        frac = (wx - x0) / dw
        if flip_w:
            frac = 1.0 - frac
        return ox + frac * bw

    def ty(wy):
        # oś y zawsze rośnie w górę na rysunku
        return oy + (1.0 - (wy - y0) / dh) * bh

    out = [
        '<svg viewBox="0 0 %d %d" class="hm-svg">' % (width, height),
        '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="2" fill="#f3ebd8" stroke="#141413" stroke-width="1.6"/>' % (ox, oy, bw, bh),
    ]
    if cutout_fn:
        out.append(cutout_fn(tx, ty, ox, oy, bw, bh, sx, sy))

    # Opisy 4 krawędzi: (lewa, prawa, góra, dół)
    lbl_l, lbl_r, lbl_t, lbl_b = labels
    out.append('<text x="%.1f" y="%.1f" text-anchor="middle" font-size="8.6" font-weight="800" fill="#374151">%s</text>' % (ox + bw / 2, oy - 8, esc(lbl_t)))
    out.append('<text x="%.1f" y="%.1f" text-anchor="middle" font-size="8.6" font-weight="800" fill="#374151">%s</text>' % (ox + bw / 2, oy + bh + 16, esc(lbl_b)))
    out.append('<text x="%.1f" y="%.1f" text-anchor="middle" font-size="8.2" font-weight="700" fill="#4b5563" transform="rotate(-90 %.1f %.1f)">%s</text>' % (ox - 11, oy + bh / 2, ox - 11, oy + bh / 2, esc(lbl_l)))
    out.append('<text x="%.1f" y="%.1f" text-anchor="middle" font-size="8.2" font-weight="700" fill="#4b5563" transform="rotate(90 %.1f %.1f)">%s</text>' % (ox + bw + 11, oy + bh / 2, ox + bw + 11, oy + bh / 2, esc(lbl_r)))

    # Rysujemy otwory: najpierw szare piloty Ø3, potem czerwone NIE Ø5, na wierzchu zielone TAK Ø5→Ø7
    face_holes = [h for h in p['holes'] if h['kind'] == 'FACE' and h['side'] == side_filter]
    # Rysujemy również otwory przelotowe Ø5→Ø7 z przeciwnej strony? Nie — na danym licu pokazujemy tylko te, których łeb/wejście jest na tym licu,
    # dzięki czemu użytkownik widzi dokładnie, którą stronę położyć do góry pod fazownik 10,4 mm!
    pilots = [h for h in face_holes if h['d'] == 3]
    no_holes = [h for h in face_holes if h['d'] == 5 and (h.get('pin') or h.get('pilot'))]
    ok_holes = [h for h in face_holes if h['d'] == 5 and not h.get('pin') and not h.get('pilot')]

    for h in pilots:
        pos = _hole_world(p, h)
        cx, cy = tx(pos[w_ax]), ty(pos[h_ax])
        out.append('<circle cx="%.1f" cy="%.1f" r="2.6" fill="#e5e7eb" stroke="#6b7280" stroke-width="1"/>' % (cx, cy))

    for h in no_holes:
        pos = _hole_world(p, h)
        cx, cy = tx(pos[w_ax]), ty(pos[h_ax])
        out.append('<circle cx="%.1f" cy="%.1f" r="5.0" fill="#fee2e2" stroke="#b91c1c" stroke-width="1.5"/>' % (cx, cy))
        out.append('<path d="M%.1f %.1f L%.1f %.1f M%.1f %.1f L%.1f %.1f" stroke="#b91c1c" stroke-width="1.3"/>' % (cx - 2.6, cy - 2.6, cx + 2.6, cy + 2.6, cx + 2.6, cy - 2.6, cx - 2.6, cy + 2.6))

    for h in ok_holes:
        pos = _hole_world(p, h)
        cx, cy = tx(pos[w_ax]), ty(pos[h_ax])
        out.append('<circle cx="%.1f" cy="%.1f" r="5.8" fill="#16a34a" stroke="#14532d" stroke-width="1.6"/>' % (cx, cy))
        out.append('<circle cx="%.1f" cy="%.1f" r="2.3" fill="#dcfce7"/>' % (cx, cy))

    # Krótki bilans pod wykresem
    summary_parts = []
    if ok_holes:
        summary_parts.append('TAK Ø5→Ø7: %d×' % len(ok_holes))
    if no_holes:
        summary_parts.append('NIE Ø5 ślepe: %d×' % len(no_holes))
    if pilots:
        summary_parts.append('Ø3 piloty: %d×' % len(pilots))
    if not summary_parts:
        summary_parts.append('Brak otworów na tym licu')
    out.append('<text x="%.1f" y="%d" text-anchor="middle" font-size="8.0" font-weight="700" fill="#1f2937">%s</text>' % (width / 2, height - 2, esc(' • '.join(summary_parts))))
    out.append('</svg>')
    return '\n'.join(out)


def build_widening_map_html(otwory):
    by_code = {p['code']: p for p in otwory}

    def cut_sob2(tx, ty, ox, oy, bw, bh, sx, sy):
        cx, cy = tx(109.5), ty(2564)
        rx, ry = 80 * sx, 80 * sy
        return '<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="#ffffff" fill-opacity="0.72" stroke="#6b7280" stroke-width="1.2" stroke-dasharray="3,2"/><text x="%.1f" y="%.1f" text-anchor="middle" font-size="7.2" font-weight="800" fill="#4b5563">Ø160</text>' % (cx, cy, rx, ry, tx(148), cy + ry + 9.0)

    def cut_wsb2(tx, ty, ox, oy, bw, bh, sx, sy):
        cy = ty(2564)
        x_back = tx(0)
        x_mid = tx(97)
        ry = 70 * sy
        sweep = 0 if x_mid < x_back else 1
        lx = tx(150)
        return '<path d="M%.1f %.1f H%.1f A%.1f %.1f 0 0 %d %.1f %.1f H%.1f Z" fill="#fee2e2" fill-opacity="0.65" stroke="#b91c1c" stroke-width="1.2" stroke-dasharray="3,2"/><text x="%.1f" y="%.1f" text-anchor="middle" font-size="6.8" font-weight="800" fill="#991b1b">U 140</text>' % (x_back, cy - ry, x_mid, 70 * sx, ry, sweep, x_mid, cy + ry, x_back, lx, cy + ry + 8.5)

    def cut_sot(tx, ty, ox, oy, bw, bh, sx, sy):
        cx, cy = tx(2850), ty(2180)
        return '<circle cx="%.1f" cy="%.1f" r="8.5" fill="#fee2e2" fill-opacity="0.7" stroke="#b91c1c" stroke-width="1.2" stroke-dasharray="3,2"/><text x="%.1f" y="%.1f" text-anchor="middle" font-size="6.8" font-weight="800" fill="#991b1b">Ø25</text>' % (cx, cy, cx, cy - 11)

    def cut_wst(tx, ty, ox, oy, bw, bh, sx, sy):
        # x 3086..3186, y 2494..2634
        xl, xr = min(tx(3086), tx(3186)), max(tx(3086), tx(3186))
        yt, yb = min(ty(2634), ty(2494)), max(ty(2634), ty(2494))
        return '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="#fee2e2" fill-opacity="0.7" stroke="#b91c1c" stroke-width="1.2" stroke-dasharray="3,2"/><text x="%.1f" y="%.1f" text-anchor="middle" font-size="6.5" font-weight="800" fill="#991b1b">100×140</text>' % (xl, yt, xr - xl, yb - yt, (xl + xr) / 2, (yt + yb) / 2 + 2.3)

    sob2 = by_code['SOB-2']
    wsb2 = by_code['WSB-2']
    sot = by_code['SOT']
    wst = by_code['WST']
    sob1 = by_code['SOB-1']

    # Weryfikacja sumy z otwory.json
    total_ok = 0
    for code in ('SOB-2', 'SOT', 'WSB-2', 'WST'):
        total_ok += sum(1 for h in by_code[code]['holes'] if h['kind'] == 'FACE' and h['d'] == 5 and not h.get('pin') and not h.get('pilot'))
    assert total_ok == 28, 'Oczekiwano 28 otworów Ø5→Ø7 w kuchni, wyszło %d' % total_ok

    return '''
    <section id="otwory-powiekszenie" class="inv-section">
      <div class="inv-head">
        <h2>01B. Mapa otworów do powiększenia (Ø5 → Ø7 + fazownik) i lista „NIE RUSZAĆ”</h2>
        <span class="badge">28× Ø5→Ø7 • 24× ślepe Ø5 (NIE!) • 8× Ø8×35→85</span>
      </div>
      <div class="taknie-grid" style="margin-top:8px">
        <div class="tak-box">
          <div class="tn-badge tak-badge">TAK &#10003; — POWIĘKSZYĆ (28 OTWORÓW)</div>
          <p><strong>Przelotowe Ø5 (widać światło przez całą płytę 18 mm):</strong> przewierć na wylot wiertłem <code>Maro 7 × 50</code> (<code>6.5a</code>) i sfazuj ok. <strong><code>0,5 mm</code></strong> fazownikiem <code>10,4 mm</code> (<code>6.5b</code>) <strong>PO TEJ STRONIE, NA KTÓREJ SĄ ZIELONE KÓŁKA</strong> (tam schowa się łeb konfirmatu <code>7×50</code>).</p>
        </div>
        <div class="nie-box">
          <div class="tn-badge nie-badge">NIE &#10007; — ZOSTAWIĆ W SPOKOJU!</div>
          <p><strong>Ślepe Ø5 (dno na 5 / 10 / 11 mm):</strong> <code>24×</code> otworów pod podpórki półek, trzpienie <code>Minifix B24</code> i środki otwornic (w tym <code>1× SOP Ø5×5</code>) — <strong>nie wiercić Ø7!</strong> Nie ruszać też małych pilotów <strong><code>Ø3</code></strong> ani otworów <strong><code>Ø4</code> w krawędziach</strong> (tam wkręca się gwint konfirmatu!).</p>
        </div>
      </div>
      <div class="hm-legend">
        <span class="hm-lg-item"><span class="hm-dot hm-dot-ok"></span><strong>POSZERZYĆ Ø5 → Ø7 na wylot + fazownik na TYM licu</strong></span>
        <span class="hm-lg-item"><span class="hm-dot hm-dot-no">&#10005;</span><strong>NIE RUSZAĆ (ślepe Ø5: podpórki / B24 / środki)</strong></span>
        <span class="hm-lg-item"><span class="hm-dot hm-dot-pilot"></span>NIE RUSZAĆ (piloty Ø3: okap / prowadniki F1)</span>
        <span class="hm-lg-item"><span class="hm-dot hm-dot-deep"></span>Czoła P1/P3: Ø8×35 → <strong>pogłębić do 85</strong></span>
      </div>
      <div class="table-wrap">
        <table class="inv-table">
          <thead>
            <tr><th>FORMATKA (MM)</th><th>DO POSZERZENIA Ø5 → Ø7</th><th>PO KTÓREJ STRONIE FAZOWNIK 10,4 MM</th><th>CZEGO NIE RUSZAĆ NA TEJ FORMATCE</th></tr>
          </thead>
          <tbody>
            <tr><td><strong><code>SOB-2</code></strong> (1154×304)</td><td><strong>10×</strong> (6× od WS + 4× od SO)</td><td><strong>Od WS (+X):</strong> 4× tył (<code>SOT</code>, 9 mm od tyłu) + 2× góra (<code>SOW</code>, 9 mm od góry, 215/265 mm od tyłu).<br><strong>Od SO (-X):</strong> 2× dół (<code>WSD</code>, 9 mm od dołu) + 2× pod skrzynką (<code>WSS</code>, 959 mm od dołu).</td><td><strong>9× ślepe Ø5</strong> (<code>4×</code> podpórki <code>WSP</code> od WS, <code>4×</code> podpórki <code>SOD/SOP</code> od SO, <code>1× Ø5×5</code> środek <code>Ø160</code>) + <strong>8× piloty Ø3</strong> (okap + prowadniki F1).</td></tr>
            <tr><td><strong><code>SOT</code></strong> (1154×516)</td><td><strong>3×</strong></td><td><strong>Od zewnątrz / ściany głównej (-Z):</strong> 3× przy samej górnej krawędzi (<code>SOW</code>, 9 mm od góry, 50 / 258 / 466 mm od lewej).</td><td><strong>1× ślepe Ø5×5</strong> (środek <code>Ø25</code> pod przewód okapu).</td></tr>
            <tr><td><strong><code>WSB-2</code></strong> (1154×300)</td><td><strong>9×</strong></td><td><strong>Wszystkie 9× od zewnątrz / ścianki (+X):</strong> 3× tył (<code>WST</code>, 9 mm od tyłu) + 2× dół (<code>WSD</code>) + 2× skrzynka (<code>WSS</code>, 959 mm od dołu) + 2× góra (<code>WSW</code>, 215/265 mm od tyłu).</td><td><strong>5× ślepe Ø5</strong> (<code>4×</code> podpórki <code>WSP-1/2</code> od strony wnętrza WS + <code>1× Ø5×5</code> środek wycięcia <code>U 140</code>).</td></tr>
            <tr><td><strong><code>WST</code></strong> (1154×256)</td><td><strong>6×</strong></td><td><strong>Wszystkie 6× od zewnątrz / ściany głównej (-Z):</strong> 2× góra (<code>WSW</code>, 9 mm od góry), 2× skrzynka (<code>WSS</code>, 195 mm od góry), 2× dół (<code>WSD</code>, 9 mm od dołu) — po 50 mm od boków.</td><td>Wycięcie <code>100×140</code> (już wykonane).</td></tr>
            <tr><td><strong><code>SOB-1</code></strong> (1154×304)</td><td><strong>0× (NIC!)</strong></td><td>— (widoczny bok na <code>Minifix B24</code> i kołki!)</td><td><strong>8× ślepe Ø5</strong> (<code>4× Ø5×10</code> <code>SOD/SOP</code> + <code>4× Ø5×11</code> <code>Minifix B24</code>) + <code>4× Ø8×10</code> + <code>2× Ø3×5</code> okap.</td></tr>
            <tr><td><strong><code>P1</code> / <code>P3</code></strong> (804×400 / 1978×200)</td><td><strong>0× Ø5</strong></td><td>— (średnica <code>Ø8</code> BEZ zmian!)</td><td><strong>8× otwory w czole Ø8×35:</strong> <strong>pogłębić do 85 mm</strong> wiertłem <code>Drel Ø8×250</code> w prowadnicy 3D (<code>P1</code>: 3×, <code>P3</code>: 5×).</td></tr>
            <tr><td><strong><code>SOP</code>, <code>SOD</code>, <code>SOW</code>, <code>WSD</code>, <code>WSS</code>, <code>WSW</code>, <code>WSZ</code>, <code>WSP-1/2</code>, <code>F1</code></strong></td><td><strong>0×</strong></td><td>—</td><td><code>SOP</code>: <code>1× Ø5×5</code> środek <code>U 170</code>; pozostałe: wszystkie <strong><code>Ø4</code> w krawędziach</strong> i puszki <code>Ø35</code> w <code>F1</code> zostawić bez zmian!</td></tr>
          </tbody>
        </table>
      </div>
      <div class="hm-grid">
        <div class="hm-card hm-card-wide">
          <div class="hm-title"><span><code>SOB-2</code> (1154 × 304 mm) — OBIE STRONY!</span><span class="hm-pill hm-pill-ok">10× Ø5→Ø7 • 9× NIE</span></div>
          <div class="hm-sub">Najbardziej podchwytliwa płyta w kuchni: ma <strong>19 otworów Ø5</strong> (10 przelotowych do poszerzenia i 9 ślepych, których NIE wolno ruszać). 6 fazowników robisz od strony WS, a 4 od strony SO!</div>
          <div class="hm-subgrid">
            <div><div class="hm-face-lbl">Strona od WS (+X) — fazownik dla 6× zielonych</div>%s</div>
            <div><div class="hm-face-lbl">Strona od SO (-X) — fazownik dla 4× zielonych</div>%s</div>
          </div>
        </div>
        <div class="hm-card hm-card-wide">
          <div class="hm-title"><span><code>WSB-2</code> (1154 × 300 mm) — OBIE STRONY</span><span class="hm-pill hm-pill-ok">9× Ø5→Ø7 • 5× NIE</span></div>
          <div class="hm-sub">Wszystkie 9 fazowników robisz <strong>od zewnątrz (od ścianki)</strong> — wpuścić łby <strong>~0,5 mm poniżej lica</strong> (zostaje tylko 2 mm luzu do ścianki!). Na wewnętrznym licu od WS są wyłącznie ślepe otwory pod podpórki.</div>
          <div class="hm-subgrid">
            <div><div class="hm-face-lbl">Strona od ścianki (+X) — fazownik dla 9× zielonych</div>%s</div>
            <div><div class="hm-face-lbl">Strona od wnętrza WS (-X) — TYLKO NIE!</div>%s</div>
          </div>
        </div>
        <div class="hm-card">
          <div class="hm-title"><span><code>SOT</code> (1154 × 516 mm)</span><span class="hm-pill hm-pill-ok">3× Ø5→Ø7 • 1× NIE</span></div>
          <div class="hm-sub">Fazownik <strong>od zewnątrz (od ściany głównej)</strong> dla 3 otworów przy samej górnej krawędzi (<code>SOW</code>). Otworu <code>Ø5×5</code> (<code>Ø25</code>) nie poszerzać na <code>Ø7</code>.</div>
          %s
        </div>
        <div class="hm-card">
          <div class="hm-title"><span><code>WST</code> (1154 × 256 mm)</span><span class="hm-pill hm-pill-ok">6× Ø5→Ø7</span></div>
          <div class="hm-sub">Fazownik <strong>od zewnątrz (od ściany głównej)</strong>: 2× góra (<code>WSW</code>), 2× pod skrzynką (<code>WSS</code>, 195 mm od góry) i 2× dół (<code>WSD</code>).</div>
          %s
        </div>
        <div class="hm-card hm-card-wide hm-card-stop">
          <div class="hm-title"><span><code>SOB-1</code> (1154 × 304 mm) — WIDOCZNY BOK</span><span class="hm-pill hm-pill-no">0× Ø7 — NIC NIE POSZERZAĆ!</span></div>
          <div class="hm-sub">Wszystkie 8 otworów <code>Ø5</code> od wnętrza <code>SO</code> są <strong>ślepe</strong> (<code>4× Ø5×10</code> podpórki <code>SOD/SOP</code> + <code>4× Ø5×11</code> krótkie trzpienie <code>Minifix B24</code>). Zewnętrzne lico jest gładkie!</div>
          %s
        </div>
      </div>
    </section>
    ''' % (
        _render_kuchnia_face_svg(sob2, 'A', 'z', 'y', ('PRZÓD (OKLEINA)', 'TYŁ', 'GÓRA (SOW)', 'DÓŁ'), flip_w=True, cutout_fn=cut_sob2),
        _render_kuchnia_face_svg(sob2, 'B', 'z', 'y', ('TYŁ', 'PRZÓD (OKLEINA)', 'GÓRA (SOW)', 'DÓŁ'), flip_w=False, cutout_fn=cut_sob2),
        _render_kuchnia_face_svg(wsb2, 'A', 'z', 'y', ('PRZÓD (OKLEINA)', 'TYŁ', 'GÓRA (WSW)', 'DÓŁ'), flip_w=True, cutout_fn=cut_wsb2),
        _render_kuchnia_face_svg(wsb2, 'B', 'z', 'y', ('TYŁ', 'PRZÓD (OKLEINA)', 'GÓRA (WSW)', 'DÓŁ'), flip_w=False, cutout_fn=cut_wsb2),
        _render_kuchnia_face_svg(sot, 'B', 'x', 'y', ('PRAWA (SOB-2)', 'LEWA (SOB-1)', 'GÓRA (SOW)', 'DÓŁ'), flip_w=True, cutout_fn=cut_sot),
        _render_kuchnia_face_svg(wst, 'B', 'x', 'y', ('PRAWA (WSB-2)', 'LEWA (SOB-2)', 'GÓRA (WSW)', 'DÓŁ'), flip_w=True, cutout_fn=cut_wst),
        _render_kuchnia_face_svg(sob1, 'A', 'z', 'y', ('PRZÓD (OKLEINA)', 'TYŁ', 'GÓRA', 'DÓŁ'), flip_w=True, cutout_fn=None, width=420, height=205),
    )


def main():
    model = load_model()
    otwory = load_otwory()
    formatki = load_formatki()
    podsum = load_podsumowanie()
    stan = git_stamp()

    toc_chips = ['<a class="toc-chip" href="#inwentarz"><span class="tn">00</span> Inwentarz</a>']
    cards_html = []
    widening_html = build_widening_map_html(otwory)
    for i, st in enumerate(STEPS):
        toc_chips.append(
            '<a id="toc-%s" class="toc-chip" href="#krok-%s"><span class="tn">%s</span> %s</a>'
            % (st['num'], st['num'], st['num'], esc(st['title'].split('(')[0].strip()))
        )
        cards_html.append(render_step_card(model, i, st))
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
