# Factory Crafted API examples

Ready-to-run examples for the [Factory Crafted](https://www.factorycrafted.com) **Task Board API** and **webhooks** (Enterprise plan).

- Full reference: <https://www.factorycrafted.com/api-endpoint>
- Create API keys and webhooks: <https://www.factorycrafted.com/integrations>
- Machine-readable spec: [`openapi.yaml`](openapi.yaml)

## What is inside

| Path | What it does |
| --- | --- |
| `python/fc_client.py`, `python/example.py` | Small client + a script that lists boards, creates a task and moves it to Done |
| `python/webhook_receiver.py` | Webhook server with signature verification (standard library only) |
| `node/fc-client.mjs`, `node/example.mjs` | The same client and example in Node 18+ (no dependencies) |
| `node/webhook-receiver.mjs` | Webhook server with signature verification |
| `openapi.yaml` | OpenAPI 3 description of the Task Board API |

## Quick start

1. Create an API key on the [Integrations](https://www.factorycrafted.com/integrations) page. A key can have access to all boards or to a single board.
   The examples create and change a task, so run them on a **test board**: webhooks of that board will fire.
2. Copy `.env.example` to `.env` (or export the variables) and set `FC_API_KEY`.

```bash
# Python
cd python && pip install -r requirements.txt
export FC_API_KEY=sk-your-key
python example.py        # prints your boards, pick a TEST board id
export FC_BOARD_ID=-9     # id of a test board from the list
python example.py

# Node 18+
cd node
export FC_API_KEY=sk-your-key
node example.mjs         # prints your boards, pick a TEST board id
export FC_BOARD_ID=-9
node example.mjs
```

## Authentication

Send the key in the `X-API-Key` header. A key limited to one board gets `403` for any other board or task.

```bash
curl -H "X-API-Key: $FC_API_KEY" https://api.factorycrafted.com/api/v1/boards
```

## Endpoints

| Method | Path | |
| --- | --- | --- |
| GET | `/api/v1/boards` | Boards the key can access (roadmap boards have positive ids, standalone boards negative) |
| GET | `/api/v1/boards/{id}/tasks` | List tasks, optional `external_id` / `external_source` filters |
| POST | `/api/v1/boards/{id}/tasks` | Create a task |
| POST | `/api/v1/boards/{id}/import` | Bulk import, up to 300 rows per request |
| PATCH | `/api/v1/tasks/{task_id}` | Update a task |
| DELETE | `/api/v1/tasks/{task_id}` | Delete a task |

Task fields: `title`, `description`, `status` (`backlog`, `in_progress`, `review`, `done`, or a custom column key/name), `priority` (`low`, `medium`, `high`), `due_date` (`YYYY-MM-DD`), `assignee_name`, `labels`, `checklist`, `external_source` + `external_id`.

**Idempotent sync.** Send `external_source` and `external_id` with a task (or with import rows): the same pair updates the existing task instead of creating a duplicate.

## Webhooks

Add an HTTPS address on the Integrations page and choose **All boards** or a single board. You get one request per event:

- `X-FC-Event`: `task.created`, `task.updated` or `task.deleted`
- `X-FC-Signature`: `sha256=` + hex HMAC-SHA256 of the **raw request body**, key = the webhook secret (shown once when you add the webhook)
- Body: `{"event": "...", "data": { ...task... }, "ts": "..."}`. `data.execution_id` is the board id.

Always verify the signature on the raw body before parsing it. Run the receivers:

```bash
export FC_WEBHOOK_SECRET=whsec_your-secret
python python/webhook_receiver.py     # or: node node/webhook-receiver.mjs
```

Tests for the verification code: `cd python && pytest` and `cd node && node test-signature.mjs`.

## License

MIT. Questions: <https://t.me/thecraft_dev>

## Postman

Import [`postman/factorycrafted.postman_collection.json`](postman/factorycrafted.postman_collection.json) into Postman (**Import → File**).

1. Open the collection → **Variables**.
2. Paste your API key into `apiKey` (create it in **Integrations** on factorycrafted.com).
3. Run **List boards**, copy the `id` of your board into `boardId`.
4. Run the other requests: list tasks, create or update a task, update, import, delete.

`baseUrl` is already set to `https://api.factorycrafted.com`. Keep your key in the *current value* column so it is not synced or shared.
