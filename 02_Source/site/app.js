'use strict';
const buttons = [...document.querySelectorAll('[data-lang]')];
const status = document.getElementById('status');
const message = document.getElementById('message');
let lang = 'en', result = '';
function setLanguage(value) {
  lang = Object.hasOwn(copy,value) ? value : 'en';
  const t = copy[lang];
  document.documentElement.lang = lang;
  document.title = t.title;
  document.querySelector('meta[name=description]').content = t.description;
  document.querySelector('nav').setAttribute('aria-label',t.nav);
  document.querySelector('.languages').setAttribute('aria-label',t.language);
  document.querySelectorAll('[data-key]').forEach(el => el.textContent = t[el.dataset.key]);
  buttons.forEach(b => b.setAttribute('aria-pressed',String(b.dataset.lang===lang)));
  const link = document.getElementById('contactLink');
  if (/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(profile.email)) {
    link.href = 'mailto:' + profile.email; link.textContent = t.email; link.hidden = false;
    document.querySelector('[data-key=contactText]').hidden = true;
  }
  status.textContent = result ? t[result] : '';
  try { localStorage.setItem('portfolio-language',lang); } catch (_) { /* storage unavailable */ }
}
buttons.forEach(b=>b.addEventListener('click',()=>setLanguage(b.dataset.lang)));
let saved = 'en'; try { saved = localStorage.getItem('portfolio-language') || 'en'; } catch (_) {}
setLanguage(saved);
document.getElementById('contactForm').addEventListener('submit', e=>{
  e.preventDefault();
  result = !message.value.trim() ? 'empty' : message.value.length>500 ? 'tooLong' : 'ready';
  message.setAttribute('aria-invalid',String(result!=='ready'));
  status.textContent = copy[lang][result];
  if(result!=='ready') message.focus();
});
