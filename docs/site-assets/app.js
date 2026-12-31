"use strict";
const menu = document.querySelector(".menu");
const nav = document.getElementById("nav");
const setMenu = open => {
  menu.setAttribute("aria-expanded", String(open));
  nav.classList.toggle("open", open);
};
menu.addEventListener("click", () => setMenu(menu.getAttribute("aria-expanded") !== "true"));
nav.querySelectorAll("a").forEach(a => a.addEventListener("click", () => setMenu(false)));
document.addEventListener("keydown", e => { if (e.key === "Escape") setMenu(false); });
const dialog = document.getElementById("lightbox");
const zoom = document.getElementById("zoom-img");
const caption = document.getElementById("zoom-caption");
let opener;
document.querySelectorAll("[data-zoom]").forEach(button => button.addEventListener("click", () => {
  opener = button;
  zoom.src = button.dataset.zoom;
  zoom.alt = button.querySelector("img").alt;
  caption.textContent = button.dataset.caption;
  dialog.showModal();
}));
dialog.querySelector(".close").addEventListener("click", () => dialog.close());
dialog.addEventListener("click", event => { if (event.target === dialog) dialog.close(); });
dialog.addEventListener("close", () => { zoom.removeAttribute("src"); opener?.focus(); });
