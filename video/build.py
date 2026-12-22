"""Builds a single, self-contained preview page from src.html.

Replaces the __I_*__ / __S_*__ placeholders with inline SVG icons, then
writes one HTML file that runs in any browser with no server.

    python3 build.py               -> preview.html (next to this script)
    python3 build.py OUT.html      -> OUT.html
"""
import os, sys

H = os.path.dirname(os.path.abspath(__file__)) + '/'
S = 'fill="none" stroke="url(#g)" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"'
W = 'fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"'
svg = lambda body: f'<svg viewBox="0 0 24 24" {S}>{body}</svg>'
wsvg = lambda body: f'<svg viewBox="0 0 24 24" {W}>{body}</svg>'

icons = {
    '__I_GEAR__': svg('<circle cx="12" cy="12" r="3"/><path d="M12 2v3M12 19v3M4.9 4.9l2.1 2.1M17 17l2.1 2.1M2 12h3M19 12h3M4.9 19.1L7 17M17 7l2.1-2.1"/><circle cx="12" cy="12" r="7"/>'),
    '__I_CAL__': svg('<rect x="3" y="5" width="18" height="16" rx="3"/><path d="M3 10h18M8 3v4M16 3v4"/><path d="M8.5 15l2.2 2.2L15.5 13"/>'),
    '__I_TARGET__': svg('<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.5"/>'),
    '__I_COIN__': svg('<ellipse cx="12" cy="7" rx="7" ry="3"/><path d="M5 7v5c0 1.7 3.1 3 7 3s7-1.3 7-3V7"/><path d="M5 12v5c0 1.7 3.1 3 7 3s7-1.3 7-3v-5"/>'),
    '__I_UP__': svg('<path d="M3 17l6-6 4 4 8-8"/><path d="M15 7h6v6"/>'),
    '__I_UNLINK__': svg('<rect x="1.5" y="8.5" width="8.5" height="7" rx="3.5"/><rect x="14" y="8.5" width="8.5" height="7" rx="3.5"/><path d="M11 4.5l1 2.5M13 4.5l-1 2.5M11 19.5l1-2.5M13 19.5l-1-2.5"/>'),
    '__S_MAIL__': wsvg('<rect x="3" y="5" width="18" height="14" rx="3"/><path d="M3.5 7l8.5 6 8.5-6"/>'),
    '__S_TEL__': wsvg('<path d="M5 3.5h3.2l1.6 4.3-2.1 1.4a11 11 0 0 0 5.1 5.1l1.4-2.1 4.3 1.6V17a2.5 2.5 0 0 1-2.7 2.5C9.6 19 5 14.4 4.5 6.2A2.5 2.5 0 0 1 5 3.5z"/>'),
    '__S_WEB__': wsvg('<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.7 3.8 5.7 3.8 9s-1.3 6.3-3.8 9c-2.5-2.7-3.8-5.7-3.8-9S9.5 5.7 12 3z"/>'),
}

s = open(H + 'src.html').read()
for k, v in icons.items():
    s = s.replace(k, v)
left = [p for p in s.split('__')[1::2] if p.isupper()]
assert not left, f'placeholders left: {left[:3]}'
out = sys.argv[1] if len(sys.argv) > 1 else H + 'preview.html'
open(out, 'w').write(s)
print(out, len(s), 'bytes')
