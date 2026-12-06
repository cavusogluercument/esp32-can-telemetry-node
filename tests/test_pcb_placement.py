import csv, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]/'hardware'
class PCBPlacementTests(unittest.TestCase):
    def test_coverage_and_bounds(self):
        with (ROOT/'bom.csv').open() as f: bom=list(csv.DictReader(f))
        with (ROOT/'pcb/placement.csv').open() as f: rows=list(csv.DictReader(f))
        self.assertEqual(sorted(r['reference'] for r in bom),sorted(r['reference'] for r in rows))
        for r in rows:
            x,y,w,h=[float(r[k]) for k in ('x_mm','y_mm','width_mm','height_mm')]
            self.assertTrue(0<=x-w/2<x+w/2<=70 and 0<=y-h/2<y+h/2<=50,r)
    def test_body_overlap(self):
        with (ROOT/'pcb/placement.csv').open() as f: rows=list(csv.DictReader(f))
        for i,a in enumerate(rows):
            x,y,w,h=[float(a[k]) for k in ('x_mm','y_mm','width_mm','height_mm')]
            for b in rows[i+1:]:
                X,Y,W,H=[float(b[k]) for k in ('x_mm','y_mm','width_mm','height_mm')]
                self.assertFalse(abs(x-X)<(w+W)/2 and abs(y-Y)<(h+H)/2,(a['reference'],b['reference']))
