(() => {
  const periods = [
    { name: "night", start: 0 },
    { name: "dawn", start: 330 },
    { name: "day", start: 480 },
    { name: "dusk", start: 1020 },
    { name: "night", start: 1140 },
  ];

  // First matching event wins. Specific dates precede longer seasons.
  const events = [
    { name: "new-year", start: 1231, end: 101 },
    { name: "velitas", start: 1207, end: 1208 },
    { name: "bogota-anniversary", start: 806, end: 806 },
    { name: "halloween", start: 1031, end: 1031 },
    { name: "christmas", start: 1201, end: 1230 },
    { name: "kite-season", start: 801, end: 831 },
  ];

  // Register only files that exist in wallpapers-simon-bolivar.
  const assets = {
    normal: ["dawn", "day", "dusk", "night"],
    christmas: ["night"],
  };

  const clock = new Intl.DateTimeFormat("en-GB", {
    timeZone: "America/Bogota",
    month: "numeric", day: "numeric",
    hour: "numeric", minute: "numeric", hourCycle: "h23",
  });

  function resolve(date) {
    const parts = Object.fromEntries(clock.formatToParts(date)
      .map(({ type, value }) => [type, Number(value)]));
    const minute = parts.hour * 60 + parts.minute;
    const calendarDay = parts.month * 100 + parts.day;
    const period = periods.findLast(({ start }) => minute >= start).name;
    const event = events.find(({ start, end }) => start <= end
      ? calendarDay >= start && calendarDay <= end
      : calendarDay >= start || calendarDay <= end)?.name;
    return { period, event };
  }

  function select(date) {
    const { period, event } = resolve(date);
    const season = assets[event]?.includes(period) ? event : "normal";
    return `${season}/${period}.webp`;
  }

  // Pure selection functions are also available to local tests.
  if (typeof module !== "undefined") {
    module.exports = { resolve, select };
    return;
  }

  const base = document.currentScript.dataset.wallpapers;
  const root = document.documentElement;
  let current;
  let pending;
  let prefetched;
  let layers;
  let active = 0;
  let timer;

  function load(path) {
    const image = new Image();
    image.src = new URL(base + "/" + path, document.baseURI).href;
    const ready = image.decode();
    ready.catch(() => {});
    return { path, image, ready };
  }

  async function render(request) {
    try {
      await request.ready;
      if (pending !== request || !layers || root.dataset.theme !== "pixel-field") return;
      const next = current ? 1 - active : active;
      layers[next].style.backgroundImage = `url("${request.image.src}")`;
      layers[next].classList.add("visible");
      if (current) layers[active].classList.remove("visible");
      active = next;
      current = request.path;
    } catch {
      // Keep the previous background if loading fails.
    } finally {
      if (pending === request && layers) pending = undefined;
    }
  }

  function update() {
    clearTimeout(timer);
    if (root.dataset.theme !== "pixel-field") {
      pending = undefined;
      return;
    }
    const now = new Date();
    const path = select(now);
    if (path === current) pending = undefined;
    if (path !== current && path !== pending?.path) {
      pending = prefetched?.path === path ? prefetched : load(path);
      if (layers) void render(pending);
    }
    const upcoming = select(new Date(now.getTime() + 5 * 60_000));
    if (upcoming !== path && upcoming !== prefetched?.path) {
      prefetched = load(upcoming);
      // A failed speculative load must not produce an unhandled rejection.
      const request = prefetched;
      request.ready.catch(() => {
        if (prefetched === request) prefetched = undefined;
      });
    }
    timer = setTimeout(update, 60_000 - now.getTime() % 60_000);
  }

  // Start the current download in the head, before the body is parsed.
  update();
  document.addEventListener("DOMContentLoaded", () => {
    layers = [...document.querySelectorAll(".wallpaper-layer")];
    if (pending) void render(pending);
    new MutationObserver(update).observe(root, {
      attributes: true, attributeFilter: ["data-theme"],
    });
    document.addEventListener("visibilitychange", () => {
      if (!document.hidden) update();
    });
  });
})();
