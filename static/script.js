const menuBtn = document.getElementById("menuBtn");
const navLinks = document.getElementById("navLinks");
const toast = document.getElementById("toast");
const scrollProgress = document.getElementById("scrollProgress");
const backTop = document.getElementById("backTop");
let toastTimer;

// Small message shown at the bottom of the screen
function showToast(text) {
  toast.textContent = text;
  toast.classList.add("show");
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => toast.classList.remove("show"), 3200);
}

// Mobile menu: open and close
menuBtn.addEventListener("click", () => {
  const open = navLinks.classList.toggle("open");
  menuBtn.classList.toggle("open", open);
  menuBtn.setAttribute("aria-expanded", open);
});
navLinks.querySelectorAll("a").forEach((link) =>
  link.addEventListener("click", () => {
    navLinks.classList.remove("open");
    menuBtn.classList.remove("open");
    menuBtn.setAttribute("aria-expanded", "false");
  })
);

// Highlight the menu link of the section you are viewing
const sections = document.querySelectorAll("main section[id]");
const observer = new IntersectionObserver(
  (entries) => {
    entries.forEach((entry) => {
      if (entry.isIntersecting) {
        navLinks.querySelectorAll("a").forEach((a) =>
          a.classList.toggle("active", a.getAttribute("href") === "#" + entry.target.id)
        );
      }
    });
  },
  { rootMargin: "-45% 0px -50% 0px" }
);
sections.forEach((s) => observer.observe(s));

// Scroll progress bar & Back-to-Top button
function updateScrollUI() {
  const scrollTop = window.scrollY;
  const maxScroll = document.documentElement.scrollHeight - window.innerHeight;
  if (scrollProgress && maxScroll > 0) {
    scrollProgress.style.width = Math.min(100, (scrollTop / maxScroll) * 100) + "%";
  }
  if (backTop) {
    backTop.classList.toggle("show", scrollTop > 420);
  }
}
window.addEventListener("scroll", updateScrollUI, { passive: true });
updateScrollUI();

backTop?.addEventListener("click", () => {
  window.scrollTo({ top: 0, behavior: "smooth" });
});

// Copy email/phone buttons for quick laptop UX
document.querySelectorAll(".copy-btn").forEach((btn) => {
  btn.addEventListener("click", async () => {
    const value = btn.dataset.copy;
    if (!value) return;
    try {
      await navigator.clipboard.writeText(value);
    } catch {
      const temp = document.createElement("textarea");
      temp.value = value;
      document.body.appendChild(temp);
      temp.select();
      document.execCommand("copy");
      temp.remove();
    }
    const prev = btn.textContent;
    btn.textContent = "Copied!";
    showToast("Copied: " + value);
    setTimeout(() => {
      btn.textContent = prev;
    }, 1800);
  });
});

// Footer year
document.getElementById("year").textContent = new Date().getFullYear();

// Photo load jhala nahi tar monogram dakhav
document.getElementById("profilePhoto")?.addEventListener("error", (e) => e.target.remove());

// Resume preview modal
const resumeModal = document.getElementById("resumeModal");
const previewResumeBtn = document.getElementById("previewResumeBtn");
const closeResumeModal = document.getElementById("closeResumeModal");
const resumeModalBackdrop = document.getElementById("resumeModalBackdrop");

function setResumeModal(open) {
  if (!resumeModal) return;
  resumeModal.classList.toggle("open", open);
  resumeModal.setAttribute("aria-hidden", String(!open));
  document.body.style.overflow = open ? "hidden" : "";
}

if (previewResumeBtn && resumeModal) {
  previewResumeBtn.addEventListener("click", () => setResumeModal(true));
  closeResumeModal?.addEventListener("click", () => setResumeModal(false));
  resumeModalBackdrop?.addEventListener("click", () => setResumeModal(false));
}

// Certificate lightbox modal
const certModal = document.getElementById("certModal");
const certModalTitle = document.getElementById("certModalTitle");
const certModalImg = document.getElementById("certModalImg");
const certModalCaption = document.getElementById("certModalCaption");
const closeCertModal = document.getElementById("closeCertModal");
const certModalBackdrop = document.getElementById("certModalBackdrop");

function setCertModal(open, card) {
  if (!certModal) return;
  if (open && card) {
    const img = card.querySelector("img");
    if (!img) return;
    const title = card.querySelector("figcaption h3")?.textContent || "Certificate Preview";
    const meta = card.querySelector("figcaption p")?.textContent || "";
    certModalTitle.textContent = title;
    certModalImg.src = img.src;
    certModalImg.alt = img.alt;
    certModalCaption.textContent = meta;
  }
  certModal.classList.toggle("open", open);
  certModal.setAttribute("aria-hidden", String(!open));
  document.body.style.overflow = open ? "hidden" : "";
}

document.querySelectorAll(".cert").forEach((card) => {
  card.addEventListener("click", () => setCertModal(true, card));
  card.addEventListener("keydown", (e) => {
    if (e.key === "Enter" || e.key === " ") {
      e.preventDefault();
      setCertModal(true, card);
    }
  });
});
closeCertModal?.addEventListener("click", () => setCertModal(false));
certModalBackdrop?.addEventListener("click", () => setCertModal(false));

document.addEventListener("keydown", (e) => {
  if (e.key === "Escape") {
    if (resumeModal?.classList.contains("open")) setResumeModal(false);
    if (certModal?.classList.contains("open")) setCertModal(false);
  }
});

// If a certificate image is not found, show which file name is expected
document.querySelectorAll(".cert img").forEach((img) => {
  img.addEventListener("error", () => {
    const box = document.createElement("div");
    box.className = "missing";
    box.textContent = "Image not found. Upload it again in admin.";
    const wrap = img.closest(".cert-img-wrap");
    if (wrap) {
      wrap.replaceWith(box);
    } else {
      img.replaceWith(box);
    }
  });
});

// Django messages (contact form) toast madhe dakhav
if (toast.textContent.trim()) showToast(toast.textContent.trim());

// URL madhe #section yeu naye: smooth scroll karto pan address bar badalat nahi
document.querySelectorAll('a[href^="#"]').forEach((a) => {
  a.addEventListener("click", (e) => {
    const id = a.getAttribute("href");
    if (id.length < 2) return;
    const target = document.querySelector(id);
    if (!target) return;
    e.preventDefault();
    target.scrollIntoView({ behavior: "smooth", block: "start" });
  });
});
// Page open hotana URL madhe junha #hash asel tar kadhun taka
if (location.hash) history.replaceState(null, "", location.pathname + location.search);
// Contact form submit nantar message section var ja
if (document.querySelector(".toast").textContent.trim()) {
  document.getElementById("contact")?.scrollIntoView();
}


// ===== v4 animations =====
const calm = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

// Scroll kartana cards ek-ek karun yetat
if (!calm && "IntersectionObserver" in window && Element.prototype.animate) {
  const reveal = new IntersectionObserver((entries) => {
    entries.filter((e) => e.isIntersecting).forEach((e, i) => {
      const el = e.target;
      const from = el.matches(".item") ? "translateX(-28px)" : "translateY(30px)";
      el.animate(
        [{ opacity: 0, transform: from }, { opacity: 1, transform: "none" }],
        { duration: 600, delay: i * 90, easing: "cubic-bezier(.2,.7,.2,1)", fill: "backwards" }
      );
      el.classList.remove("pre-reveal");
      reveal.unobserve(el);
    });
  }, { threshold: 0.08 });
  document.querySelectorAll(".section .title, .section .card").forEach((el) => {
    el.classList.add("pre-reveal");
    reveal.observe(el);
  });
}

// Role typing effect
const role = document.querySelector(".role");
if (role && !calm) {
  const full = role.textContent.trim().replace(/_$/, "");
  role.setAttribute("aria-label", full);
  role.style.minHeight = role.offsetHeight + "px"; // page halu naye
  role.classList.add("typing");
  role.textContent = "";
  let n = 0;
  const type = () => {
    role.textContent = full.slice(0, ++n);
    if (n < full.length) setTimeout(type, 60);
  };
  setTimeout(type, 500);
}

// Phone var PDF iframe madhe disat nahi, mhanun direct ughad
const pdfFrame = document.querySelector(".resume-frame");
if (pdfFrame && previewResumeBtn && window.matchMedia("(max-width: 600px)").matches) {
  previewResumeBtn.addEventListener("click", () => {
    setResumeModal(false);
    window.open(pdfFrame.src, "_blank", "noopener");
  });
}
