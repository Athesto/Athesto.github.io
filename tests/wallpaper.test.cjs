const { test } = require("node:test");
const assert = require("node:assert/strict");
const { resolve, select } = require("../pelican_app/themes/shared/static/shared/wallpaper.js");

test("daily boundaries in Bogotá, including midnight", () => {
  for (const [time, period] of [
    ["00:00", "night"], ["05:29", "night"], ["05:30", "dawn"],
    ["07:59", "dawn"], ["08:00", "day"], ["16:59", "day"],
    ["17:00", "dusk"], ["18:59", "dusk"], ["19:00", "night"],
    ["23:59", "night"],
  ]) {
    assert.equal(resolve(new Date(`2026-06-10T${time}:00-05:00`)).period, period);
  }
});

test("visitor timezone does not change the Bogotá calendar or period", () => {
  assert.deepEqual(resolve(new Date("2026-12-08T03:00:00Z")),
    { period: "night", event: "velitas" });
  assert.equal(select(new Date("2026-06-10T15:00:00+02:00")), "normal/day.webp");
});

test("specific events take precedence, including New Year across years", () => {
  for (const [day, event] of [
    ["2026-12-01", "christmas"], ["2026-12-07", "velitas"],
    ["2026-12-08", "velitas"], ["2026-12-09", "christmas"],
    ["2026-12-30", "christmas"], ["2026-12-31", "new-year"],
    ["2027-01-01", "new-year"], ["2027-01-02", undefined],
    ["2026-08-01", "kite-season"], ["2026-08-06", "bogota-anniversary"],
    ["2026-08-31", "kite-season"], ["2026-10-31", "halloween"],
  ]) {
    assert.equal(resolve(new Date(day + "T20:00:00-05:00")).event, event);
  }
});

test("available Christmas night and normal-period fallbacks", () => {
  for (const [instant, expected] of [
    ["2026-12-01T19:00", "christmas/night.webp"],
    ["2026-12-02T05:29", "christmas/night.webp"],
    ["2026-12-02T05:30", "normal/dawn.webp"],
    ["2026-12-02T08:00", "normal/day.webp"],
    ["2026-12-02T17:00", "normal/dusk.webp"],
    ["2026-12-07T00:00", "normal/night.webp"],
    ["2026-12-31T00:00", "normal/night.webp"],
  ]) {
    assert.equal(select(new Date(instant + ":00-05:00")), expected);
  }
});
