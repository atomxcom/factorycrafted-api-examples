import assert from "node:assert";
import { createHmac } from "node:crypto";
import { verify } from "./webhook-receiver.mjs";

const sign = (b, s) => "sha256=" + createHmac("sha256", s).update(b).digest("hex");
const body = Buffer.from('{"event":"task.created","data":{"id":1}}');
assert(verify(body, sign(body, "whsec_x"), "whsec_x"));
assert(!verify(Buffer.concat([body, Buffer.from(" ")]), sign(body, "whsec_x"), "whsec_x"));
assert(!verify(body, sign(body, "other"), "whsec_x"));
assert(!verify(body, "", "whsec_x"));
console.log("ok");
