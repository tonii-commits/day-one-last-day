const test = require("node:test");
const assert = require("node:assert/strict");
const { CHECKS, SETUPS, check, email } = require("../rules.js");
const fill = (v, over = {}) => ({ ...Object.fromEntries(CHECKS.map((c) => [c.id, v])), ...over });

test("all yes means nothing to fix and no sales push", () => {
  const r = check(fill("yes"), 40, "someone");
  assert.equal(r.covered, 6); assert.equal(r.gaps.length, 0); assert.equal(r.priority, "Low");
  assert.match(email(r).body, /don't need anything from us/);
});
test("shutting accounts off comes before everything else", () => assert.equal(check(fill("no"), 0, "nobody").gaps[0].id, "off"));
test("a full gap beats a partial one with the same or lower risk", () => {
  const r = check(fill("yes", { off: "partly", list: "no" }), 5, "team");
  assert.deepEqual(r.gaps.map((g) => g.id), ["list", "off"]);
});
test("partly is not counted as covered", () => assert.equal(check(fill("yes", { laptop: "partly" }), 1, "team").covered, 5));
test("high priority needs fast hiring and a last-day gap", () => {
  assert.equal(check(fill("yes", { off: "no" }), 10, "someone").priority, "High");
  assert.equal(check(fill("yes", { laptop: "no" }), 10, "someone").priority, "Medium");
  assert.equal(check(fill("yes", { off: "no" }), 2, "someone").priority, "Medium");
  assert.equal(check(fill("yes", { laptop: "no" }), 2, "someone").priority, "Low");
});
test("strange hire numbers become zero, not an error", () => { for (const v of ["", -4, "abc", null]) assert.equal(check(fill("no"), v, "nobody").hires, 0); });
test("one hire reads as one person", () => assert.match(email(check(fill("no"), 1, "nobody")).body, /1 person starting/));
test("every setup has its own question", () => assert.equal(new Set(Object.values(SETUPS).map((s) => s.line)).size, 4));
test("a missing answer is an error, not a guess", () => assert.throws(() => check({}, 3, "team")));
