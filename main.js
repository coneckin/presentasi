/**
 * Presentasi Crootss - Coneckin Proyek 2
 * Menggunakan engine crootss dari https://crootss.if.co.id
 */

import { croot } from 'https://cdn.jsdelivr.net/gh/crootss/crootss@v0.4.0/croot.min.js';

// Inisialisasi engine crootss
const deck = croot('.croot-viewport');

// Elemen HUD
const posElem = document.querySelector('.hud-pos');
const temaLabel = document.querySelector('.hud-tema');
const temaLink = document.getElementById('tema');

const TEMAS = [
  { name: 'Poster', url: 'https://cdn.jsdelivr.net/gh/crootss/themes@v0.4.0/poster.min.css' },
  { name: 'Gelap', url: 'https://cdn.jsdelivr.net/gh/crootss/themes@v0.4.0/gelap.min.css' },
  { name: 'Minimal', url: 'https://cdn.jsdelivr.net/gh/crootss/themes@v0.4.0/minimal.min.css' }
];

let temaIndex = 0;

function updateHUD() {
  if (!posElem || !deck) return;
  const current = deck.currentStepIndex + 1;
  const total = deck.nodes ? deck.nodes.length : 8;
  posElem.textContent = `${current} / ${total}`;
}

// Event listener navigasi
document.querySelector('[data-act="prev"]')?.addEventListener('click', () => {
  deck.prev();
  updateHUD();
});

document.querySelector('[data-act="next"]')?.addEventListener('click', () => {
  deck.next();
  updateHUD();
});

document.querySelector('[data-act="overview"]')?.addEventListener('click', () => {
  deck.overview();
});

document.querySelector('[data-act="tema"]')?.addEventListener('click', () => {
  temaIndex = (temaIndex + 1) % TEMAS.length;
  const nextTema = TEMAS[temaIndex];
  if (temaLink) temaLink.href = nextTema.url;
  if (temaLabel) temaLabel.textContent = nextTema.name;
});

// Event listener saat slide berubah
deck.root?.addEventListener('croot:enter', () => {
  updateHUD();
});

// Inisialisasi awal
updateHUD();
