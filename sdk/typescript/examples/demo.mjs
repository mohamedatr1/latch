// TypeScript/JavaScript SDK demo against a running Latch API.
//   node sdk/typescript/examples/demo.mjs
// Env: LATCH_URL, LATCH_TENANT_SLUG, LATCH_EMAIL, LATCH_PASSWORD
import { LatchClient } from "../dist/index.js";

const client = new LatchClient(process.env.LATCH_URL ?? "http://127.0.0.1:8010");
const login = await client.login(
  process.env.LATCH_TENANT_SLUG ?? "mohamed",
  process.env.LATCH_EMAIL ?? "crisxr40@gmail.com",
  process.env.LATCH_PASSWORD ?? "LatchPass2026!",
);
client.setToken(login.access_token);
console.log("signed in:", login.user.email);

const workflowId = `ts-hello-${Date.now()}`;
const def = await client.createDefinition(workflowId, "TS Hello", [
  { id: "shout", type: "upper", input: { text: "hello from typescript" } },
]);
console.log(`definition published: ${def.workflow_id} v${def.version}`);

const run = await client.startRun(workflowId, { idempotencyKey: `ts-${Date.now()}` });
console.log(`run started: ${run.id} (${run.status})`);
const finished = await client.waitForRun(run.id, 120_000);
console.log(`run finished: ${finished.status}`, JSON.stringify(finished.output));
process.exit(finished.status === "COMPLETED" ? 0 : 1);
