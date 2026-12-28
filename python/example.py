"""List boards, create a task, move it to Done.

    export FC_API_KEY=sk-your-key
    export FC_BOARD_ID=<id of a TEST board from the list>
    python example.py
"""
from fc_client import FactoryCrafted

fc = FactoryCrafted()
boards = fc.boards()
for b in boards:
    print(b["id"], b["kind"], b["idea"])

import os
if not os.environ.get("FC_BOARD_ID"):
    raise SystemExit("Set FC_BOARD_ID to one of the ids above, e.g. export FC_BOARD_ID=-9")
board_id = int(os.environ["FC_BOARD_ID"])
task = fc.create_task(
    board_id,
    "Hello from the API",
    description="Created with the Factory Crafted API",
    status="backlog",
    priority="high",
    external_source="my-app",
    external_id="demo-1",
)
print("created", task["id"])

fc.update_task(task["id"], status="done")
print("moved to done")
