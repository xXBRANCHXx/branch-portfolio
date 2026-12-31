// Home page: hero entrance, scroll reveals, counting stats, header and progress bar, a light
// parallax on the PORTFOLIO word and the portrait, and the page-to-page zoom into case studies.
import { prepareCount, countUp } from './modules/count.js';
import { initTransitions } from './modules/transitions.js';
import { reducedMotion, enterProgress } from './modules/util.js';
import { initSand } from './modules/sand.js';
import { initCopy } from './modules/interactions.js';

const root = document.documentElement;
const year = document.getElementById('year');
if (year) year.textContent = String(new Date().getFullYear());

const motion = !root.classList.contains('no-motion') && !reducedMotion() && 'IntersectionObserver' in window && 'animate' in Element.prototype;
root.classList.add('js-live', 'has-js');

const hero = document.querySelector('.hero');

// Contact: the Email me / LinkedIn box that fills with sand, and the copy button (same as the case studies).
initCopy();
document.querySelectorAll('[data-sand]').forEach((el) => initSand(el));

try {
  if (motion) {
    root.classList.add('motion');
    document.querySelectorAll('[data-count]').forEach(prepareCount);
    const io = new IntersectionObserver((entries) => {
      entries.forEach((entry) => {
        if (!entry.isIntersecting) return;
        entry.target.classList.add('is-in');
        io.unobserve(entry.target);
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.12 });
    document.querySelectorAll('.reveal, .steps').forEach((el) => io.observe(el));

    // A quick loader holds the page until the display font and the portrait are ready (capped),
    // so the hero is complete when it lifts. Then only the side text and the red word move.
    const wait = (ms) => new Promise((r) => setTimeout(r, ms));
    const fonts = document.fonts && document.fonts.ready ? document.fonts.ready : Promise.resolve();
    const portrait = hero && hero.querySelector('.hero-photo img');
    const img = portrait && portrait.decode ? portrait.decode().catch(() => {}) : Promise.resolve();
    const ready = Promise.race([Promise.all([fonts, img, wait(350)]), wait(2500)]);
    if (hero) ready.then(() => {
      root.classList.add('is-loaded');
      setTimeout(() => requestAnimationFrame(() => {
        hero.classList.add('is-in');
        setTimeout(() => document.querySelectorAll('.stats [data-count]').forEach((el) => countUp(el, { duration: 1400 })), 500);
      }), 220);
    });
  } else {
    root.classList.remove('motion');
    root.classList.add('is-loaded');
    if (hero) hero.classList.add('is-in');
  }
} catch (err) {
  root.classList.remove('motion');
  root.classList.add('is-loaded');
  console.error(err);
}

// Header turns solid once the page scrolls; the thin red bar shows how far down you are.
const header = document.getElementById('site-header');
const progress = document.querySelector('.progress');
const word = hero && hero.querySelector('.hero-word');
const photo = hero && hero.querySelector('.hero-photo');
const contact = document.querySelector('.contact');
const contactImg = contact && contact.querySelector('.contact-bg img');
let ticking = false;
const onScroll = () => {
  ticking = false;
  const y = window.scrollY;
  const max = document.documentElement.scrollHeight - window.innerHeight;
  if (header) header.classList.toggle('is-solid', y > 24);
  if (progress) progress.style.setProperty('--progress', max > 0 ? (y / max).toFixed(4) : 0);
  if (root.classList.contains('motion') && hero && y < hero.offsetHeight * 1.2) {
    if (word) word.style.translate = `0 ${(y * 0.28).toFixed(1)}px`;
    if (photo) photo.style.translate = `0 ${(y * 0.1).toFixed(1)}px`;
  }
  if (root.classList.contains('motion') && contactImg) {
    const e = enterProgress(contact.getBoundingClientRect(), window.innerHeight, 0.2);
    contactImg.style.setProperty('--zoom', (1.18 - 0.18 * e).toFixed(4));
  }
};
window.addEventListener('scroll', () => {
  if (!ticking) { ticking = true; requestAnimationFrame(onScroll); }
}, { passive: true });
onScroll();

initTransitions();

/* Skills: each chip tells where that experience came from */
const story = document.querySelector('.skill-story');
if (story) {
  const chips = [...document.querySelectorAll('.chip')];
  const hint = document.querySelector('.skills-hint');
  chips.forEach((chip) => chip.addEventListener('click', () => {
    const on = chip.getAttribute('aria-pressed') !== 'true';
    chips.forEach((c) => c.setAttribute('aria-pressed', 'false'));
    if (!on) { story.hidden = true; if (hint) hint.hidden = false; return; }
    chip.setAttribute('aria-pressed', 'true');
    story.querySelector('.skill-name').textContent = chip.textContent;
    story.querySelector('.skill-text').textContent = chip.dataset.story;
    story.hidden = false; if (hint) hint.hidden = true;
    story.classList.remove('is-new'); void story.offsetWidth; story.classList.add('is-new');
  }));
}
