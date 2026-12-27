// Receive Factory Crafted webhooks and verify the signature.
//   FC_WEBHOOK_SECRET=whsec_your-secret node webhook-receiver.mjs
// Header X-FC-Signature = "sha256=" + hex HMAC-SHA256 of the RAW body, key = your webhook secret.
import { createServer } from "node:http";
import { createHmac, timingSafeEqual } from "node:crypto";

export function verify(rawBody, signature, secret) {
  const expected = Buffer.from("sha256=" + createHmac("sha256", secret).update(rawBody).digest("hex"));
  const got = Buffer.from(signature || "");
  return expected.length === got.length && timingSafeEqual(expected, got);
}

if (import.meta.url === `file://${process.argv[1]}`) {
  const secret = process.env.FC_WEBHOOK_SECRET;
  if (!secret) throw new Error("Set FC_WEBHOOK_SECRET first");
  createServer((req, res) => {
    const chunks = [];
    req.on("data", (c) => chunks.push(c));
    req.on("end", () => {
      const raw = Buffer.concat(chunks);
      if (!verify(raw, req.headers["x-fc-signature"], secret)) { res.writeHead(401).end(); return; }
      const { event, data } = JSON.parse(raw);
      // data.execution_id is the board id: use it to route events when you have several boards
      console.log(event, "board", data.execution_id, "task", data.id, data.title);
      res.writeHead(200).end("ok");
    });
  }).listen(8080, () => console.log("Listening on :8080"));
}
