"""Minimal Factory Crafted Task Board API client (Python 3.9+, needs `requests`)."""
import os
import requests

BASE_URL = os.environ.get("FC_BASE_URL", "https://api.factorycrafted.com").rstrip("/")


class FactoryCrafted:
    def __init__(self, api_key=None, base_url=None, timeout=20):
        self.key = api_key or os.environ["FC_API_KEY"]
        self.base = (base_url or BASE_URL).rstrip("/")
        self.timeout = timeout

    def _call(self, method, path, **kw):
        r = requests.request(
            method,
            f"{self.base}/api/v1{path}",
            headers={"X-API-Key": self.key},
            timeout=self.timeout,
            **kw,
        )
        if not r.ok:
            raise RuntimeError(f"{method} {path} -> {r.status_code}: {r.text[:300]}")
        return r.json()

    def boards(self):
        """Boards this key can access. Roadmap boards have positive ids, standalone boards negative ones."""
        return self._call("GET", "/boards")

    def tasks(self, board_id, external_id=None, external_source=None):
        params = {}
        if external_id:
            params["external_id"] = external_id
        if external_source:
            params["external_source"] = external_source
        return self._call("GET", f"/boards/{board_id}/tasks", params=params)["tasks"]

    def create_task(self, board_id, title, **fields):
        """fields: description, status, priority, due_date (YYYY-MM-DD), assignee_name, external_id, external_source"""
        return self._call("POST", f"/boards/{board_id}/tasks", json={"title": title, **fields})

    def update_task(self, task_id, **fields):
        return self._call("PATCH", f"/tasks/{task_id}", json=fields)

    def delete_task(self, task_id):
        return self._call("DELETE", f"/tasks/{task_id}")

    def import_tasks(self, board_id, rows):
        """Up to 300 rows per request. The same external_source + external_id pair updates the existing task."""
        return self._call("POST", f"/boards/{board_id}/import", json={"rows": rows[:300]})
