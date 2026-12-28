"""Draw the normalized single-slit intensity against a common screen scale."""
from math import sin, pi
from pathlib import Path

for width in (100, 200):
    # Fraunhofer approximation, x in mm, slit width in micrometres.
    points = []
    for step in range(-800, 801):
        x = step / 100
        beta = pi * width * x / (0.5 * 1000)
        intensity = (sin(beta) / beta)**2 if beta else 1
        points.append(f'{180 + 18*x:.2f},{166 - 130*intensity:.2f}')
    ticks = ''.join(f'<text x="{180 + 18*x}" y="185">{x}</text>' for x in (-8,-4,0,4,8))
    minima = ''.join(f'<path d="M{180 + sign*18*500/width} 36v130" stroke="#ac491c" stroke-dasharray="4 4"/>' for sign in (-1,1))
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 216" width="360" height="216">
<title>Normalized intensity for a {width} μm slit</title>
<rect width="360" height="216" fill="white"/>
<g font-family="sans-serif" font-size="14" text-anchor="middle" fill="#172d45">
<text x="180" y="19" font-weight="bold">Slit width {width} μm</text>
<path d="M36 36V166H324" stroke="#172d45" fill="none"/>
<text x="19" y="41">1</text><text x="19" y="169">0</text>
{ticks}<text x="180" y="207">Screen position (mm)</text>
{minima}<polyline points="{' '.join(points)}" stroke="#006a83" stroke-width="2.5" fill="none"/>
</g></svg>
'''
    (Path(__file__).resolve().parents[1] / f'images/slit-{width}.svg').write_text(svg)
