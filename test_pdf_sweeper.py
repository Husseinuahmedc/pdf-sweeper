import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from pdf_sweeper import get_unique_destination


class UniqueDestinationTests(unittest.TestCase):
    def setUp(self):
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.target = Path(directory.name)

    def test_available_name_is_unchanged(self):
        destination = get_unique_destination(self.target, "report.pdf")
        self.assertEqual(destination, self.target / "report.pdf")
        self.assertFalse(destination.exists())

    def test_existing_name_gets_number_before_extension(self):
        (self.target / "report.v2.PDF").touch()
        self.assertEqual(
            get_unique_destination(self.target, "report.v2.PDF"),
            self.target / "report.v2_1.PDF",
        )

    def test_multiple_collisions_use_first_free_number(self):
        for name in ("report.pdf", "report_1.pdf", "report_2.pdf", "report_4.pdf"):
            (self.target / name).touch()

        self.assertEqual(
            get_unique_destination(self.target, "report.pdf"),
            self.target / "report_3.pdf",
        )


if __name__ == "__main__":
    unittest.main()
