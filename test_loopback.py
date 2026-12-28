import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from loopback import modem, verify, encoder, RATES


class Test(unittest.TestCase):
    def test_profiles(self):
        for rate in RATES:
            for tx in (True, False):
                args = modem(rate, tx, 4)
                for key, value in (("--source", "fd"), ("--sink", "fd"),
                                   ("--sym-rate", str(rate*1000)), ("--out-fd", "4")):
                    self.assertEqual(args[args.index(key)+1], value)
                self.assertIn("--pilots", args)
            self.assertIn({333:"483541", 125:"181510"}[rate], encoder(rate))

    def test_reject_bad_ts(self):
        with TemporaryDirectory() as d:
            a, b = Path(d)/"in", Path(d)/"out"
            packet = b"G" + bytes(187)
            a.write_bytes(packet * 50)
            for data in (b"", packet, packet * 49 + b"G", packet * 49 + bytes(188)):
                b.write_bytes(data)
                with self.assertRaises(RuntimeError):
                    verify(a, b)


if __name__ == "__main__":
    unittest.main()
