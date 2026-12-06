import unittest
from software.can_simulator import frames
from software.dashboard import snapshot
from software.data_logger import rows

class ReleaseTests(unittest.TestCase):
    def test_recovery_history(self):
        records = list(rows(8, 'bus_off', 2, 3))
        self.assertEqual([r.get('bus_off_count') for r in records], [0,0,None,None,None,1,1,1])
        self.assertEqual(records[5]['diagnostics_frame'], frames(5,'normal',1)[3].line())
        self.assertEqual(snapshot(5,'normal',1)['messages'][3]['bus_off_count'],1)
    def test_empty_fault_and_bounds(self):
        self.assertTrue(all(r['bus_off_count']==0 for r in rows(5,'bus_off',1,0)))
        self.assertEqual(snapshot(5,'normal',254)['messages'][3]['bus_off_count'],254)
        for count in (-1,255):
            with self.assertRaises(ValueError): snapshot(5,'normal',count)
