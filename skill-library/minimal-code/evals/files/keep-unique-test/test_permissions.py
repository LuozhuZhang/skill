import unittest

from permissions import can_edit


class CanEditTest(unittest.TestCase):
    def test_owner_can_edit(self):
        owner = {"id": 1, "role": "member"}
        self.assertTrue(can_edit(owner, {"owner": 1, "editors": [], "locked": False}))

    def test_owner_can_edit_shared_document(self):
        owner = {"id": 1, "role": "member"}
        self.assertTrue(can_edit(owner, {"owner": 1, "editors": [2, 3], "locked": False}))

    def test_owner_cannot_edit_locked_document(self):
        owner = {"id": 1, "role": "member"}
        self.assertFalse(can_edit(owner, {"owner": 1, "editors": [], "locked": True}))

    def test_editor_can_edit(self):
        editor = {"id": 2, "role": "member"}
        self.assertTrue(can_edit(editor, {"owner": 1, "editors": [2], "locked": False}))

    def test_editor_among_several_can_edit(self):
        editor = {"id": 2, "role": "member"}
        self.assertTrue(can_edit(editor, {"owner": 1, "editors": [3, 2], "locked": False}))
        self.assertFalse(can_edit(editor, {"owner": 1, "editors": [3, 2], "locked": True}))

    def test_stranger_cannot_edit(self):
        stranger = {"id": 4, "role": "member"}
        self.assertFalse(can_edit(stranger, {"owner": 1, "editors": [2], "locked": False}))

    def test_admin_can_edit(self):
        admin = {"id": 9, "role": "admin"}
        self.assertTrue(can_edit(admin, {"owner": 1, "editors": [], "locked": False}))

    def test_admin_can_edit_any_document(self):
        admin = {"id": 9, "role": "admin"}
        self.assertTrue(can_edit(admin, {"owner": 2, "editors": [], "locked": False}))
        self.assertTrue(can_edit(admin, {"owner": 2, "editors": [], "locked": True}))


if __name__ == "__main__":
    unittest.main()
