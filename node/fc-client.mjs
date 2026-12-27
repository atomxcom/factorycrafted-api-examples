// Minimal Factory Crafted Task Board API client (Node 18+, no dependencies).
const BASE = (process.env.FC_BASE_URL || "https://api.factorycrafted.com").replace(/\/$/, "");

export class FactoryCrafted {
  constructor(apiKey = process.env.FC_API_KEY, base = BASE) {
    if (!apiKey) throw new Error("Set FC_API_KEY");
    this.key = apiKey;
    this.base = base;
  }

  async call(method, path, body) {
    const r = await fetch(`${this.base}/api/v1${path}`, {
      method,
      headers: { "X-API-Key": this.key, ...(body ? { "Content-Type": "application/json" } : {}) },
      body: body ? JSON.stringify(body) : undefined,
    });
    if (!r.ok) throw new Error(`${method} ${path} -> ${r.status}: ${(await r.text()).slice(0, 300)}`);
    return r.json();
  }

  boards() { return this.call("GET", "/boards"); }
  async tasks(boardId) { return (await this.call("GET", `/boards/${boardId}/tasks`)).tasks; }
  createTask(boardId, title, fields = {}) { return this.call("POST", `/boards/${boardId}/tasks`, { title, ...fields }); }
  updateTask(taskId, fields) { return this.call("PATCH", `/tasks/${taskId}`, fields); }
  deleteTask(taskId) { return this.call("DELETE", `/tasks/${taskId}`); }
  // up to 300 rows per request; the same external_source + external_id pair updates the existing task
  importTasks(boardId, rows) { return this.call("POST", `/boards/${boardId}/import`, { rows: rows.slice(0, 300) }); }
}
