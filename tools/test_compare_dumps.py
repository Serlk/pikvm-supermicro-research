import tempfile
import unittest
from pathlib import Path
from compare_dumps import load, compare

class TestCompare(unittest.TestCase):
    def test_synthetic(self):
        # Synthetic fixtures only, not hardware results.
        values=bytearray(240);values[:3]=bytes([0x8A,0x28,0xF5])
        def fmt(v):return '\n'.join(f'{i:02X}: '+v[i:i+16].hex(' ') for i in range(0,240,16))
        with tempfile.TemporaryDirectory() as d:
            a=Path(d)/'a';b=Path(d)/'b';a.write_text(fmt(values));values[0x86]=6;b.write_text(fmt(values))
            self.assertEqual(compare(load(a),load(b)),[(0x86,0,6,6)])
            b.write_text('BAD SIGNATURE: 00 00 00\n'+fmt(values))
            with self.assertRaises(ValueError):load(b)
            b.write_text('00: 8A 28 F5\n')
            with self.assertRaises(ValueError):load(b)
if __name__=='__main__':unittest.main()
