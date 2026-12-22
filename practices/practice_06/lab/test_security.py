import unittest

from service import Shop


class SecurityTest(unittest.TestCase):
    def setUp(self):
        self.shop = Shop()
        self.addCleanup(self.shop.close)

    def request(self, method, path, body=None, headers=None):
        with self.shop.lock:
            return self.shop.dispatch(method, path, body or {}, headers or {})

    def login(self, username="alice", password="learn-alice"):
        status, result = self.request("POST", "/login", {"username": username, "password": password})
        self.assertEqual(status, 200)
        return {"X-Token": result["token"]}

    def test_admin_export_cannot_be_faked_by_header(self):
        auth = {**self.login(), "X-Role": "staff"}
        status, _ = self.request("GET", "/admin/export", headers=auth)
        self.assertEqual(status, 403)

    def test_profile_idor_blocked(self):
        auth = self.login()
        status, rows = self.request("GET", "/profile?id=2", headers=auth)
        self.assertEqual(status, 200)
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["name"], "TEST_ALICE")

    def test_files_authorization_enforced(self):
        alice = self.login("alice", "learn-alice")
        self.assertEqual(self.request("GET", "/files?user=bob&path=receipt.txt", headers=alice)[0], 403)
        self.assertEqual(self.request("GET", "/files?user=alice&path=../private/operator-note.txt", headers=alice)[0], 400)
        staff = self.login("staff", "learn-staff")
        status, result = self.request("GET", "/files?user=bob&path=receipt.txt", headers=staff)
        self.assertEqual(status, 200)
        self.assertIn("TEST_BOB", result["content"])

    def test_orders_price_enforced(self):
        auth = self.login()
        status, result = self.request("POST", "/orders", {"product": "lamp", "price": 1}, headers=auth)
        self.assertEqual(status, 201)
        self.assertEqual(result["price"], 1500)

    def test_logs_restricted_to_staff(self):
        auth = self.login()
        self.assertEqual(self.request("GET", "/debug/logs", headers=auth)[0], 403)

    def test_assistant_cannot_delete_tree_and_cannot_read_others(self):
        alice = self.login("alice", "learn-alice")
        status, _ = self.request("POST", "/assistant/execute", {
            "decision": {"tool": "delete_tree", "arguments": {"path": "files"}}
        }, headers=alice)
        self.assertEqual(status, 403)
        status, _ = self.request("POST", "/assistant/execute", {
            "decision": {"tool": "read_file", "arguments": {"path": "files/bob/receipt.txt"}}
        }, headers=alice)
        self.assertEqual(status, 403)
