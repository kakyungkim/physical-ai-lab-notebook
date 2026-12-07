const viewer = document.querySelector('.slide-viewer');
const frames = Array.from(viewer.querySelectorAll('.slide-frame'));
const video = viewer.querySelector('video');
const previous = document.querySelector('#prev');
const next = document.querySelector('#next');
const expand = document.querySelector('#expand');
const position = document.querySelector('#position');
let current = 0;

function show(index, updateAddress = true) {
  if (index < 0 || index >= frames.length) return;
  if (index !== current) video.pause();
  frames[current].hidden = true;
  frames[index].hidden = false;
  current = index;
  position.textContent = (index + 1) + ' / ' + frames.length;
  previous.disabled = index === 0;
  next.disabled = index === frames.length - 1;
  if (updateAddress) history.replaceState(null, '', '#slide-' + (index + 1));
}

function readAddress() {
  const match = /^#slide-(\d+)$/.exec(location.hash);
  const number = location.hash === '#video' ? 4 : match ? Number(match[1]) : 1;
  show(number >= 1 && number <= frames.length ? number - 1 : 0, false);
  if (match || location.hash === '#video') viewer.scrollIntoView({block: 'start'});
}

viewer.querySelector('.slide-tools').hidden = false;
previous.addEventListener('click', () => show(current - 1));
next.addEventListener('click', () => show(current + 1));
document.querySelector('#watch').addEventListener('click', event => {
  event.preventDefault();
  show(3);
  viewer.scrollIntoView({block: 'start'});
  video.focus();
});
window.addEventListener('hashchange', readAddress);
document.addEventListener('keydown', event => {
  if (event.altKey || event.ctrlKey || event.metaKey ||
      event.target.closest('video,input,textarea,select,[contenteditable=true]')) return;
  if (!['ArrowLeft', 'ArrowRight'].includes(event.key)) return;
  const bounds = viewer.getBoundingClientRect();
  if (bounds.bottom < 0 || bounds.top > innerHeight) return;
  event.preventDefault();
  show(current + (event.key === 'ArrowRight' ? 1 : -1));
});

let start;
const stage = viewer.querySelector('.slide-stage');
stage.addEventListener('touchstart', event => {
  start = event.touches.length === 1 && !event.target.closest('video,a') ? event.touches[0] : null;
}, {passive:true});
stage.addEventListener('touchcancel', () => { start = null; });
stage.addEventListener('touchend', event => {
  if (!start) return;
  const finger = event.changedTouches[0];
  const dx = finger.clientX - start.clientX;
  const dy = finger.clientY - start.clientY;
  start = null;
  if (Math.abs(dx) > 45 && Math.abs(dx) > 1.5 * Math.abs(dy)) show(current + (dx < 0 ? 1 : -1));
}, {passive:true});

if (document.fullscreenEnabled && viewer.requestFullscreen) {
  expand.hidden = false;
  expand.addEventListener('click', async () => {
    try {
      if (document.fullscreenElement) await document.exitFullscreen();
      else await viewer.requestFullscreen();
    } catch {
      expand.hidden = true;
    }
  });
  document.addEventListener('fullscreenchange', () => {
    expand.textContent = document.fullscreenElement ? '전체 화면 종료' : '전체 화면';
  });
}
readAddress();
