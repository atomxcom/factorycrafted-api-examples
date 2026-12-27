"""List boards, create a task, move it to Done.

    export FC_API_KEY=sk-your-key
    python example.py
"""
from fc_client import FactoryCrafted

fc = FactoryCrafted()
boards = fc.boards()
for b in boards:
    print(b["id"], b["kind"], b["idea"])

board_id = boards[0]["id"]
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
