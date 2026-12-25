"""Convert the bundled display font into portable SVG paths.

Optional: install requirements-font.txt before changing the name or type weight.
The main build_profile.py script uses the generated fragment without dependencies.
"""
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.transformPen import TransformPen

NAME = 'Aditya Tiwari'
WEIGHT = 700
SIZE = 100
WIDTH, HEIGHT = 800, 140
FOLDER = Path(__file__).resolve().parent / 'fonts'

font = instantiateVariableFont(TTFont(FOLDER / 'SpaceGrotesk.ttf'), {'wght': WEIGHT}, inplace=True)
glyphs = font.getGlyphSet()
cmap = font.getBestCmap()
outline = SVGPathPen(glyphs)
bounds = BoundsPen(glyphs)
offset = 0
for character in NAME:
    glyph_name = cmap[ord(character)]
    transform = (1, 0, 0, 1, offset, 0)
    glyphs[glyph_name].draw(TransformPen(outline, transform))
    glyphs[glyph_name].draw(TransformPen(bounds, transform))
    offset += glyphs[glyph_name].width

x_min, y_min, x_max, y_max = bounds.bounds
scale = min(SIZE / font['head'].unitsPerEm, 740 / (x_max - x_min), 110 / (y_max - y_min))
left = (WIDTH - (x_max - x_min) * scale) / 2 - x_min * scale
baseline = (HEIGHT - (y_max - y_min) * scale) / 2 + y_max * scale
fragment = f'''<defs><linearGradient id="name-gradient" x1="0" y1="0" x2="1" y2="0"><stop stop-color="#C9F0FF"/><stop offset="0.55" stop-color="#A5E4FF"/><stop offset="1" stop-color="#38BDF8"/></linearGradient></defs>
<g transform="translate({left:.4f} {baseline:.4f}) scale({scale:.6f} {-scale:.6f})"><path fill="url(#name-gradient)" d="{outline.getCommands()}"/></g>'''
(FOLDER / 'name-fragment.svg').write_text(fragment, encoding='utf-8')
print(f'Created {NAME} in Space Grotesk Bold with portable glyph outlines')
print(f'Visible glyph bounds: {(x_max-x_min)*scale:.1f} by {(y_max-y_min)*scale:.1f} within {WIDTH} by {HEIGHT}')
