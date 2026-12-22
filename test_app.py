import io
import unittest
from app import report


class TestWindows(unittest.TestCase):
    def test_example(self):
        with open("example.csv") as f:
            self.assertEqual(list(report(f)), [("Lab", 3, 2, 50, 45), ("Library", 1, 1, 15, 15)])

    def test_nested_and_adjacent(self):
        rows = ["00,30", "05,10", "30,40"]
        data = "site,start,end\n" + "".join(
            "A,2026-01-01T10:" + r.replace(",", "Z,2026-01-01T10:") + "Z\n" for r in rows)
        self.assertEqual(list(report(io.StringIO(data))), [("A", 3, 1, 40, 40)])

    def test_invalid(self):
        for row in ["A,2026-01-01,2026-01-02", "A,2026-01-01T12:00Z,2026-01-01T11:00Z"]:
            with self.assertRaisesRegex(ValueError, "line 2"):
                list(report(io.StringIO("site,start,end\n" + row)))
