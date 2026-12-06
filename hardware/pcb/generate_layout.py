"""Generate a mechanical placement preview, not a routed PCB."""
import csv
from pathlib import Path
from xml.sax.saxutils import escape
ROOT=Path(__file__).resolve().parent

def generate():
    rows=list(csv.DictReader((ROOT/'placement.csv').open()))
    svg=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="-5 -5 80 65">','<rect width="70" height="50" rx="1" fill="#164e3c" stroke="#0f3026" stroke-width=".3"/>','<rect x="11" y="0" width="48" height="8" fill="#c084fc" opacity=".5"/>','<text x="35" y="4" text-anchor="middle" font-size="1.5" fill="white">ANTENNA KEEP-OUT (PROVISIONAL)</text>']
    for r in rows:
        x,y,w,h=[float(r[k]) for k in ('x_mm','y_mm','width_mm','height_mm')]
        svg.append(f'<rect x="{x-w/2}" y="{y-h/2}" width="{w}" height="{h}" fill="#243344" fill-opacity=".75" stroke="#e2e8f0" stroke-width=".15"/>')
        svg.append(f'<text x="{x}" y="{y+.5}" font-size="1.6" text-anchor="middle" fill="white">{escape(r["reference"])}</text>')
    svg.append('<text x="35" y="55" text-anchor="middle" font-size="2">70 x 50 mm | placement study only | NOT FOR FABRICATION</text></svg>')
    (ROOT/'placement.svg').write_text('\n'.join(svg))
if __name__=='__main__': generate()
