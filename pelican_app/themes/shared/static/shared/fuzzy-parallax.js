(() => {
  const maxDisplacement = 12;

  // Triangular membership functions, including shoulders at 0 and 1.
  function infer(distance) {
    const radius = Math.min(1, Math.max(0, distance));
    const center = Math.max(0, 1 - 2 * radius);
    const middle = Math.max(0, 1 - Math.abs(2 * radius - 1));
    const edge = Math.max(0, 2 * radius - 1);

    // Zero-order Sugeno rules: center -> 0, middle -> 3, edge -> 12.
    return (middle * 3 + edge * maxDisplacement) / (center + middle + edge);
  }

  function displacement(x, y, width, height) {
    const horizontal = 2 * x / width - 1;
    const vertical = 2 * y / height - 1;
    const radius = Math.hypot(horizontal, vertical);
    if (radius === 0) return { x: 0, y: 0 };

    const strength = infer(radius);
    return {
      x: -horizontal / radius * strength,
      y: -vertical / radius * strength,
    };
  }

  function initialize() {
    const root = document.documentElement;
    const wallpaper = document.querySelector(".wallpaper");
    if (!wallpaper) return;

    const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)");
    let active = false;
    let frame;
    let previousTime;
    let position = { x: 0, y: 0 };
    let target = { x: 0, y: 0 };

    function animate(time) {
      const elapsed = previousTime === undefined ? 16 : time - previousTime;
      previousTime = time;
      const smoothing = 1 - Math.exp(-elapsed / 110);
      position.x += (target.x - position.x) * smoothing;
      position.y += (target.y - position.y) * smoothing;

      const settled = Math.hypot(target.x - position.x, target.y - position.y) < 0.02;
      if (settled) position = { ...target };
      wallpaper.style.setProperty("--parallax-x", `${position.x}px`);
      wallpaper.style.setProperty("--parallax-y", `${position.y}px`);

      frame = settled ? undefined : window.requestAnimationFrame(animate);
      if (settled) previousTime = undefined;
    }

    function move(event) {
      if (event.pointerType === "touch") return;
      target = displacement(event.clientX, event.clientY, window.innerWidth, window.innerHeight);
      if (frame === undefined) frame = window.requestAnimationFrame(animate);
    }

    function recenter() {
      target = { x: 0, y: 0 };
      if (frame === undefined) frame = window.requestAnimationFrame(animate);
    }

    function update() {
      const enabled = root.dataset.theme === "pixel-field" && !reducedMotion.matches;
      if (enabled === active) return;
      active = enabled;
      if (active) {
        wallpaper.classList.add("fuzzy-parallax");
        window.addEventListener("pointermove", move, { passive: true });
        root.addEventListener("pointerleave", recenter);
        window.addEventListener("blur", recenter);
      } else {
        window.removeEventListener("pointermove", move);
        root.removeEventListener("pointerleave", recenter);
        window.removeEventListener("blur", recenter);
        if (frame !== undefined) window.cancelAnimationFrame(frame);
        frame = previousTime = undefined;
        position = { x: 0, y: 0 };
        target = { x: 0, y: 0 };
        wallpaper.classList.remove("fuzzy-parallax");
        wallpaper.style.removeProperty("--parallax-x");
        wallpaper.style.removeProperty("--parallax-y");
      }
    }

    new MutationObserver(update).observe(root, {
      attributes: true, attributeFilter: ["data-theme"],
    });
    reducedMotion.addEventListener("change", update);
    update();
  }

  if (typeof module !== "undefined") {
    module.exports = { infer, displacement };
  } else {
    initialize();
  }
})();
