/* Each feature is a small self-contained function. */
(() => {
  "use strict";
  const $ = (sel, root = document) => root.querySelector(sel);
  const $$ = (sel, root = document) => [...root.querySelectorAll(sel)];
  const calm = window.matchMedia("(prefers-reduced-motion: reduce)");

  document.documentElement.classList.add("js");

  function navigation() {
    const button = $(".menu-button");
    const nav = $("#nav");
    button.hidden = false;
    const setOpen = (open) => {
      nav.classList.toggle("open", open);
      button.setAttribute("aria-expanded", String(open));
    };
    button.addEventListener("click", () => setOpen(!nav.classList.contains("open")));
    nav.addEventListener("click", (e) => { if (e.target.closest("a")) setOpen(false); });
    document.addEventListener("keydown", (e) => {
      if (e.key === "Escape" && nav.classList.contains("open")) { setOpen(false); button.focus(); }
    });

    // Mark the section currently being read.
    const spy = new IntersectionObserver((entries) => {
      entries.filter((e) => e.isIntersecting).forEach(({ target }) => {
        $$("a", nav).forEach((a) => {
          if (a.hash === `#${target.id}`) a.setAttribute("aria-current", "location");
          else a.removeAttribute("aria-current");
        });
      });
    }, { rootMargin: "-40% 0px -55% 0px" });
    $$("section[id]").forEach((s) => spy.observe(s));
  }

  function reveals() {
    const observer = new IntersectionObserver((entries) => {
      entries.filter((e) => e.isIntersecting).forEach(({ target }) => {
        target.classList.add("shown");
        observer.unobserve(target);
      });
    }, { threshold: 0.1 });
    $$(".reveal").forEach((el) => observer.observe(el));
  }

  function backToTop() {
    const link = $(".to-top");
    const update = () => link.classList.toggle("show", window.scrollY > window.innerHeight * 0.8);
    window.addEventListener("scroll", update, { passive: true });
    update();
  }

  function cursor() {
    if (calm.matches || !window.matchMedia("(pointer: fine)").matches) return;
    const ring = $(".cursor-ring");
    window.addEventListener("pointermove", (e) => {
      ring.style.transform = `translate(${e.clientX}px, ${e.clientY}px)`;
      ring.classList.add("on");
      ring.classList.toggle("grow", Boolean(e.target.closest("a, button, input, textarea")));
    }, { passive: true });
    document.addEventListener("pointerleave", () => ring.classList.remove("on"));
  }

  /* Guilloche rosette: the anti-forgery line work found on certificates. */
  function rosette() {
    const canvas = $(".rosette");
    if (!canvas) return;
    const ctx = canvas.getContext("2d");
    let width, height, frame = 0, visible = true, turn = 0;
    const aim = { x: 0, y: 0 }, lean = { x: 0, y: 0 };

    const resize = () => {
      const ratio = Math.min(window.devicePixelRatio || 1, 2);
      ({ width, height } = canvas.getBoundingClientRect());
      canvas.width = width * ratio;
      canvas.height = height * ratio;
      ctx.setTransform(ratio, 0, 0, ratio, 0, 0);
      draw();
    };

    function draw() {
      ctx.clearRect(0, 0, width, height);
      const narrow = width < 700;
      const cx = width * (narrow ? 0.85 : 0.76) + lean.x;
      const cy = height * (narrow ? 0.22 : 0.44) + lean.y;
      const size = Math.min(width, height) * (narrow ? 0.42 : 0.46);
      ctx.strokeStyle = "#263a8b";
      ctx.lineWidth = 0.6;
      ctx.globalAlpha = narrow ? 0.22 : 0.38;
      for (let ring = 0; ring < 14; ring++) {
        const phase = turn + ring * 0.21;
        ctx.beginPath();
        for (let i = 0; i <= 360; i++) {
          const a = (i / 360) * Math.PI * 2;
          const r = size * (0.74 + 0.17 * Math.sin(12 * a + phase * 3) + 0.09 * Math.sin(5 * a - phase));
          const x = cx + r * Math.cos(a), y = cy + r * Math.sin(a);
          if (i) ctx.lineTo(x, y); else ctx.moveTo(x, y);
        }
        ctx.stroke();
      }
    }

    let last = 0;
    function animate(now) {
      frame = requestAnimationFrame(animate);
      if (now - last < 33) return; // about 30 frames a second is plenty
      last = now;
      turn += 0.004;
      lean.x += (aim.x - lean.x) * 0.06;
      lean.y += (aim.y - lean.y) * 0.06;
      draw();
    }
    const sync = () => {
      cancelAnimationFrame(frame);
      if (visible && !calm.matches) frame = requestAnimationFrame(animate);
    };

    new ResizeObserver(resize).observe(canvas);
    new IntersectionObserver(([entry]) => { visible = entry.isIntersecting; sync(); }).observe(canvas);
    calm.addEventListener("change", sync);
    canvas.parentElement.addEventListener("pointermove", (e) => {
      aim.x = (e.clientX / window.innerWidth - 0.5) * 40;
      aim.y = (e.clientY / window.innerHeight - 0.5) * 40;
    });
  }

  /* Toy Pedersen commitment: C = g^v * h^r mod n. Illustration only. */
  function rangeDemo() {
    const form = $(".demo");
    if (!form) return;
    const n = 3233n, g = 2n, h = 3n, MIN = 0, MAX = 10;
    const modPow = (base, exp) => {
      let result = 1n;
      for (base %= n; exp > 0n; exp >>= 1n, base = (base * base) % n) {
        if (exp & 1n) result = (result * base) % n;
      }
      return result;
    };
    const commitment = $('[data-out="commitment"]', form);
    const result = $('[data-out="result"]', form);
    form.addEventListener("submit", (e) => {
      e.preventDefault();
      const raw = $("#secret", form).value.trim();
      if (!/^\d{1,4}$/.test(raw)) {
        commitment.textContent = "not sealed yet";
        result.textContent = "Enter a whole number, such as 4";
        return;
      }
      const value = Number(raw);
      const r = BigInt(crypto.getRandomValues(new Uint32Array(1))[0]);
      commitment.textContent = String((modPow(g, BigInt(value)) * modPow(h, r)) % n);
      result.textContent = value >= MIN && value <= MAX ? "In range, accepted" : "Out of range, rejected";
    });
  }

  function contactForm() {
    const form = $("#contact-form");
    if (!form) return;
    const button = $("button", form);
    const status = $(".form-status", form);
    button.disabled = false;

    const showErrors = (errors = {}) => {
      $$("[data-error]", form).forEach((el) => {
        const key = el.dataset.error;
        el.textContent = errors[key] || "";
        form.elements.namedItem(key).setAttribute("aria-invalid", String(Boolean(errors[key])));
      });
    };

    form.addEventListener("submit", async (e) => {
      e.preventDefault();
      showErrors();
      status.textContent = "Sending message";
      button.disabled = true;
      try {
        const response = await fetch(form.getAttribute("action"), {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify(Object.fromEntries(new FormData(form))),
        });
        const body = await response.json();
        if (response.ok) {
          form.reset();
          status.textContent = "Message sent. Thank you.";
        } else {
          showErrors(body.fields);
          status.textContent = body.error;
        }
      } catch {
        status.textContent = "The message didn't send. Check your connection or email me directly.";
      } finally {
        button.disabled = false;
      }
    });
  }

  [navigation, reveals, backToTop, cursor, rosette, rangeDemo, contactForm].forEach((start) => start());
})();
