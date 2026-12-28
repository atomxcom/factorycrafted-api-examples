function pickBoard() {
  if (!process.env.FC_BOARD_ID) {
    console.log("Set FC_BOARD_ID to one of the ids above, e.g. export FC_BOARD_ID=-9");
    process.exit(0);
  }
  return Number(process.env.FC_BOARD_ID);
}
// FC_API_KEY=sk-your-key node example.mjs
import { FactoryCrafted } from "./fc-client.mjs";

const fc = new FactoryCrafted();
const boards = await fc.boards();
boards.forEach((b) => console.log(b.id, b.kind, b.idea));

const task = await fc.createTask(pickBoard(), "Hello from the API", {
  description: "Created with the Factory Crafted API",
  status: "backlog",
  priority: "high",
  external_source: "my-app",
  external_id: "demo-1",
});
console.log("created", task.id);

await fc.updateTask(task.id, { status: "done" });
console.log("moved to done");
