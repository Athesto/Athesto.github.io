const { test } = require("node:test");
const assert = require("node:assert/strict");
const { infer, displacement } = require("../pelican_app/themes/shared/static/shared/fuzzy-parallax.js");

test("Sugeno inference blends the center, middle and edge rules", () => {
  assert.deepEqual([0, 0.25, 0.5, 0.75, 1].map(infer), [0, 1.5, 3, 7.5, 12]);
  assert.equal(infer(-1), 0);
  assert.equal(infer(2), 12);
});

test("cursor movement is centered, symmetric and capped at 12 pixels", () => {
  assert.deepEqual(displacement(600, 300, 1200, 600), { x: 0, y: 0 });
  const left = displacement(0, 300, 1200, 600);
  const right = displacement(1200, 300, 1200, 600);
  assert.equal(left.x, 12);
  assert.equal(right.x, -12);

  for (const x of [0, 300, 600, 900, 1200]) {
    for (const y of [0, 150, 300, 450, 600]) {
      const offset = displacement(x, y, 1200, 600);
      assert.ok(Math.hypot(offset.x, offset.y) <= 12 + Number.EPSILON * 12);
    }
  }
});
