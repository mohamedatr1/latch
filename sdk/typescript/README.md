# latch-sdk (TypeScript/JavaScript)

Zero-dependency client for the Latch durable workflow engine (Node 18+ / browsers).

```bash
npm install
npm run build
```

```ts
import { LatchClient } from "latch-sdk";

const client = new LatchClient("http://localhost:8000", { apiKey: "latch_..." });
const run = await client.startRun("order-fulfilment", {
  input: { order_id: "1001" },
  idempotencyKey: "order-1001", // safe to retry: never creates a duplicate run
});
const finished = await client.waitForRun(run.id);
console.log(finished.status, finished.output);
```

See `examples/demo.mjs` for a runnable end-to-end demo. API surface mirrors
the Python SDK (`src/latch_sdk`): definitions, runs, schedules, signals,
approvals inbox, notifications, quotas, platform tenants, MFA, and health.
