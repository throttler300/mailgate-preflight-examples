// Usage: MAILGATE_API_KEY=rev_live_... node check.mjs example.com
// Without MAILGATE_API_KEY it uses the free demo endpoint (3 checks/IP/UTC day).
const base = "https://rev-engine-c001.escalatorbrief.workers.dev";
const domain = process.argv[2] || "example.com";
const key = process.env.MAILGATE_API_KEY;
const res = await fetch(base + (key ? "/api/deliver" : "/api/demo"), {
  method: "POST",
  headers: { "Content-Type": "application/json", ...(key ? { Authorization: "Bearer " + key } : {}) },
  body: JSON.stringify({ domain }),
});
console.log(res.status, JSON.stringify(await res.json(), null, 2));
