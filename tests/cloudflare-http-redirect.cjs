const assert = require("node:assert/strict");

(async () => {
  const { default: worker } = await import("../worker.mjs");
  const assetCalls = [];
  const env = {
    ASSETS: {
      async fetch(request) {
        assetCalls.push(request);
        return new Response("asset response", {
          status: 200,
          headers: { "content-type": "text/html" },
        });
      },
    },
  };

  for (const method of ["GET", "HEAD", "POST"]) {
    const incoming = new Request(
      "http://calculators.malikadeelbhatti.workers.dev/bmi-calculator/?x=1",
      { method, ...(method === "POST" ? { body: "preserve-body" } : {}) },
    );
    const response = await worker.fetch(incoming, env);
    assert.equal(response.status, 308, `${method} HTTP requests must redirect permanently`);
    assert.equal(
      response.headers.get("location"),
      "https://calculators.malikadeelbhatti.workers.dev/bmi-calculator/?x=1",
      "HTTPS redirect must preserve hostname, path, and query",
    );
  }

  const secureRequest = new Request(
    "https://calculators.malikadeelbhatti.workers.dev/bmi-calculator/?x=1",
  );
  const secureResponse = await worker.fetch(secureRequest, env);
  assert.equal(secureResponse.status, 200, "HTTPS requests must be served normally");
  assert.equal(assetCalls.length, 1, "Only HTTPS requests may reach the static asset binding");
  assert.equal(assetCalls[0], secureRequest, "HTTPS request must be forwarded unchanged");

  console.log("Cloudflare HTTP-to-HTTPS Worker contract: PASS");
})().catch((error) => {
  console.error(error);
  process.exitCode = 1;
});
