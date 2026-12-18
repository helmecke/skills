import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";
import test from "node:test";

const source = await readFile(new URL("../examples/vault-rethink-audit.js", import.meta.url), "utf8");
const AsyncFunction = Object.getPrototypeOf(async function () {}).constructor;

// Workflows allow a top-level return. Supply only mocked orchestration callbacks.
const script = new AsyncFunction("args", "agent", "parallel", "observe", source
  .replace("export const meta =", "const meta =")
  .replace("\nfunction validPaths", "\nobserve(meta);\nfunction validPaths"));
const request = {
  focus: "Check navigation.",
  rules: ["System/Auditregeln.md"],
  cases: Array.from({ length: 8 }, (_, index) => `Notizen/Entität/Case ${index + 1}.md`),
};
const parallel = (jobs) => Promise.all(jobs.map((job) => job()));

test("manual-only workflow dispatches disjoint bounded batches to the read-only profile", async () => {
  const seen = [];
  const result = await script(request, async (prompt, options) => {
    assert.equal(options.agent, "vault-discovery");
    const scope = JSON.parse(prompt.split("\nINPUT: ")[1]);
    assert.ok(scope.cases.length <= 2);
    assert.deepEqual(scope.rules, request.rules);
    seen.push(options.id);
    return seen.length === 2 ? null : "mock evidence";
  }, parallel, (meta) => assert.equal(meta.triggers, undefined));

  assert.equal(new Set(seen).size, 4);
  assert.deepEqual(result.batches.flatMap((batch) => batch.cases), request.cases);
  assert.match(result.batches[1].leads, /did not return evidence/);
  assert.match(result.next, /independently read/);
});

test("a single exact case needs only one worker", async () => {
  const result = await script(
    { ...request, cases: ["Notizen/Übersicht/Lantern.md"] },
    async () => "mock evidence", parallel, () => {},
  );
  assert.equal(result.batches.length, 1);
});

test("unsafe, missing, duplicate and oversized scopes stop before dispatch", async () => {
  const invalidCases = [
    [], ["../Case.md"], ["/vault/Case.md"], ["C:/vault/Case.md"], ["Notizen\\Case.md"],
    ["Notizen/*.md"], [".obsidian/Case.md"], ["Notizen/Case.js"], ["Notizen/Case.md\n"],
    ["Notizen/Case.md", "notizen/case.md"], [...request.cases, "Notizen/Extra.md"],
  ];
  const invalid = [
    ...invalidCases.map((cases) => ({ ...request, cases })),
    { ...request, focus: " " },
    { ...request, focus: "x".repeat(301) },
    { ...request, rules: undefined },
    { ...request, rules: [...request.rules, "R1.md", "R2.md", "R3.md"] },
  ];
  for (const args of invalid) {
    const noDispatch = () => assert.fail(JSON.stringify(args));
    await assert.rejects(script(args, noDispatch, noDispatch, () => {}), /exact vault-relative/);
  }
});

test("the permission example denies every operation except allowlisted reads", async () => {
  const path = new URL("../examples/vault-discovery.opencode.jsonc", import.meta.url);
  const config = JSON.parse(await readFile(path, "utf8"));
  const profile = config.agents["vault-discovery"];
  assert.equal(profile.mode, "subagent");
  assert.deepEqual(profile.permissions[0], { action: "*", resource: "*", effect: "deny" });
  assert.deepEqual(profile.permissions.slice(1), [
    { action: "read", resource: "System/Auditregeln.md", effect: "allow" },
    { action: "read", resource: "Notizen/*.md", effect: "allow" },
  ]);
});
