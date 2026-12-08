import unittest

from records import load_record


class LoadRecordTest(unittest.TestCase):
    def test_current_version(self):
        self.assertEqual(load_record({"version": 3, "id": 7, "title": "Notes"}), {"id": 7, "title": "Notes"})

    def test_upgrades_v1(self):
        self.assertEqual(load_record({"version": 1, "id": 7, "name": "Notes"}), {"id": 7, "title": "Notes"})

    def test_rejects_unknown_version(self):
        with self.assertRaises(ValueError):
            load_record({"version": 2, "id": 7, "title": "Notes"})


if __name__ == "__main__":
    unittest.main()
