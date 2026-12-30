const ES = {
  'nav.about': 'Sobre mí', 'nav.projects': 'Proyectos', 'nav.experience': 'Experiencia', 'nav.skills': 'Habilidades', 'nav.contact': 'Contacto', 'proj.live': 'En vivo', 'proj.more': 'Ver caso de estudio →',
  'hero.cta1': 'Ver mis proyectos', 'stat.years': 'años de experiencia', 'stat.companies': 'empresas usan mi módulo de facturación', 'stat.events': 'eventos Kafka por día',
  'proj.title': 'Lo que construí por mi cuenta', 'exp.title': 'Dónde trabajé', 'sk.title': 'Mi caja de herramientas', 'contact.title': 'Construyamos algo juntos',
  'hero.role': 'Ingeniero Fullstack Senior · Especialista en Java',
  'hero.summary': 'Ingeniero Fullstack Senior con 10 años de experiencia, especializado en el ecosistema Java (Spring Boot), arquitectura distribuida y migración de sistemas empresariales a la nube (AWS). Con experiencia en decisiones de arquitectura, optimización de bases de datos y buenas prácticas de desarrollo.',
  'hero.location': 'Asunción, Paraguay', 'hero.cv': 'Descargar CV',
  'proj.grafo.badge': 'En producción', 'proj.badge.ai': 'Proyecto personal',
  'proj.grafo.desc': 'Ecosistema SaaS multitenant para control de asistencias por marcación biométrica, con base compartida y un solo login. Aislamiento por tenant con Row-Level Security, panel web, app móvil y despliegue automatizado a un VPS.',
  'proj.claims.desc': 'Recepción y clasificación de reclamos. Un flujo LangGraph4j detecta el módulo, consulta incidentes mediante un servidor MCP de solo lectura, aplica reglas de prioridad y sugiere acciones. Evaluador heurístico o LLM, con puertos y adaptadores hexagonales.',
  'proj.vendor.desc': 'Triage de documentos comerciales de proveedores (facturas, órdenes de compra, remitos, notas de crédito, cotizaciones). Almacena, clasifica, extrae datos, prioriza y sugiere acciones, con ingesta idempotente de texto, JSON, XML y CSV.',
  'job1.date': 'Dic 2024 – Actualidad',
  'job1.b2': 'Lideré la migración estratégica de un sistema financiero core a AWS, asegurando alta disponibilidad y compatibilidad con la nube.',
  'job1.b3': 'Lideré la adopción de IA del equipo mediante un framework de Spec-Driven Development, con skills y subagentes que aceleran la entrega.',
  'job1.b4': 'Diseñé una arquitectura orientada a eventos sobre Apache Kafka para notificaciones y correos, procesando entre 500 y 1.000 eventos por día.',
  'job1.b5': 'Construí flujos de integración con Apache Camel hacia servicios externos (SOAP, REST) y protocolos de mensajería.',
  'job1.b6': 'Mejoré el rendimiento con caché Spring Data Redis y New Relic APM para monitoreo y observabilidad.',
  'job1.b7': 'Diseño end-to-end de campañas de cobranza, segmentación automática de clientes, préstamos, pagos, gestión de caja y tesorería.',
  'job2.date': 'Mar 2023 – Nov 2024',
  'job2.b1': 'Modernicé módulos clave de un ERP legacy hacia una arquitectura desacoplada con Spring Boot 3 y Angular 17.',
  'job2.b2': 'Construí el módulo de Facturación Electrónica, en producción y adoptado por más de 50 empresas clientes.',
  'job2.b3': 'Implementé un sincronizador en segundo plano y un portal centralizado de gestión de comprobantes electrónicos.',
  'job3.date': 'Sep 2023 – Feb 2024',
  'job3.b1': 'Mantuve y evolucioné el portal web institucional para pacientes y personal médico, reduciendo los tiempos de respuesta de las consultas.',
  'job3.b2': 'Implementé facturación electrónica conforme a la normativa para las tres empresas del grupo económico.',
  'job4.date': 'Oct 2018 – Ago 2022',
  'job4.b1': 'Construí desde cero un sistema de gestión operativa para restaurantes y plataformas de fidelización de clientes.',
  'job4.b2': 'Extendí y di soporte a módulos core de ERP para cadenas de supermercados, distribuidoras y redes de estaciones de servicio.',
  'job5.date': 'Feb 2018 – Sep 2018',
  'job5.b1': 'Mantuve el ERP corporativo interno y entregué nuevas funcionalidades.',
  'job5.b2': 'Desarrollé software a medida para campañas promocionales e inventario de productos.',
  'job6.date': 'Jun 2017 – Ene 2018',
  'job6.b1': 'Desarrollé módulos de gestión deportiva dentro de la plataforma ERP SaaS multitenant de la empresa.',
  'proj.badge.hack': 'Hackathon en equipo',
  'proj.hack.desc': 'Plataforma de e-learning construida en un hackathon en equipo: los documentos internos se convierten en flashcards, quizzes y resúmenes mediante un pipeline LangGraph con un agente revisor que verifica cada salida contra sus fuentes. Trabajé en el backend FastAPI.',
  'sk.lang': 'Lenguajes y Frameworks', 'sk.arch': 'Arquitectura y Mensajería', 'sk.cloud': 'Cloud y DevOps', 'sk.db': 'Bases de Datos y Testing',
  'edu.title': 'Educación', 'edu.degree': 'Ingeniería en Informática', 'edu.grad': 'Egresado 2021',
  'edu.langs': 'Idiomas', 'edu.langsval': 'Español (nativo) · Inglés (B1/B2)'
};

const ROLES = {
  en: ['Senior Fullstack Engineer', 'Java & Spring Boot Specialist', 'Cloud & Event-Driven Systems'],
  es: ['Ingeniero Fullstack Senior', 'Especialista en Java y Spring Boot', 'Sistemas en la nube y orientados a eventos']
};
Object.assign(ES, window.ES_EXTRA || {});
const CV_VERSION = '20261231a'; // bump when the CV PDFs change so browsers fetch the new file
const root = document.documentElement;
const $ = (s, c = document) => c.querySelector(s);
const $$ = (s, c = document) => [...c.querySelectorAll(s)];
const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
const nodes = $$('[data-i18n]');
const EN = Object.fromEntries(nodes.map(n => [n.dataset.i18n, n.textContent]));

function applyLang(lang) {
  const dict = lang === 'es' ? ES : EN;
  nodes.forEach(n => { n.textContent = dict[n.dataset.i18n]; });
  root.lang = lang;
  $('#lang-knob').textContent = lang.toUpperCase();
  $('#lang-switch').setAttribute('aria-checked', String(lang === 'es'));
  const cv = $('[data-cv]');
  if (cv) cv.href = `cv/cv-jose-luis-dubrez-2026${lang === 'es' ? '' : '-en'}.pdf?v=${CV_VERSION}`;
  localStorage.setItem('lang', lang);
  restartTyping();
}
function applyTheme(theme) {
  root.dataset.theme = theme;
  $('#theme-switch').setAttribute('aria-checked', String(theme === 'dark'));
  localStorage.setItem('theme', theme);
}
$('#lang-switch').addEventListener('click', () => applyLang(root.lang === 'es' ? 'en' : 'es'));
$('#theme-switch').addEventListener('click', () => applyTheme(root.dataset.theme === 'dark' ? 'light' : 'dark'));

/* Typing effect */
let typeToken = 0;
function restartTyping() {
  const el = $('#typed'); if (!el) return; const token = ++typeToken;
  const words = ROLES[root.lang] || ROLES.en;
  if (reduce) { el.textContent = words[0]; return; }
  let w = 0, c = 0, del = false;
  (function tick() {
    if (token !== typeToken) return;
    const word = words[w];
    c += del ? -1 : 1;
    el.textContent = word.slice(0, c);
    let delay = del ? 28 : 65;
    if (!del && c === word.length) { del = true; delay = 1600; }
    else if (del && c === 0) { del = false; w = (w + 1) % words.length; delay = 350; }
    setTimeout(tick, delay);
  })();
}

/* Marquee */
const TECH = ['Java', 'Spring Boot', 'Spring AI', 'Kafka', 'Angular', 'TypeScript', 'PostgreSQL', 'AWS', 'Docker', 'Redis', 'Camel', 'LangGraph', 'MCP', 'Python', 'FastAPI', 'Jenkins', 'Liquibase', 'New Relic'];
if ($('#track')) $('#track').innerHTML = [...TECH, ...TECH].map(t => `<span>${t}</span>`).join('');

/* Reveal + counters */
function countUp(el) {
  const target = +el.dataset.count, pre = el.dataset.prefix || '', suf = el.dataset.suffix || '';
  if (reduce) { el.textContent = pre + target.toLocaleString('en') + suf; return; }
  const start = performance.now(), dur = 1400;
  (function step(now) {
    const t = Math.min(1, (now - start) / dur), e = 1 - Math.pow(1 - t, 3);
    el.textContent = pre + Math.round(target * e).toLocaleString('en') + suf;
    if (t < 1) requestAnimationFrame(step);
  })(start);
}
const io = new IntersectionObserver(entries => {
  entries.forEach(en => {
    if (!en.isIntersecting) return;
    en.target.classList.add('in');
    $$('[data-count]', en.target).forEach(countUp);
    if (en.target.dataset.count) countUp(en.target);
    io.unobserve(en.target);
  });
}, { threshold: .15 });
$$('.reveal').forEach(el => io.observe(el));

/* Scroll: progress bar, scroll-spy, back-to-top */
const links = $$('#menu a');
const sections = links.map(a => $(a.getAttribute('href')));
const progress = $('#progress'), totop = $('#totop');
function onScroll() {
  const h = document.documentElement;
  progress.style.transform = `scaleX(${h.scrollTop / (h.scrollHeight - h.clientHeight || 1)})`;
  totop.classList.toggle('show', h.scrollTop > 700);
  const y = h.scrollTop + innerHeight * .35;
  let cur = 0;
  sections.forEach((s, i) => { if (s && s.offsetTop <= y) cur = i; });
  links.forEach((a, i) => a.classList.toggle('active', i === cur && h.scrollTop > 200));
}
addEventListener('scroll', onScroll, { passive: true });
totop.addEventListener('click', () => scrollTo({ top: 0, behavior: 'smooth' }));

/* Mobile menu */
const burger = $('#burger'), menu = $('#menu');
if (burger && menu) burger.addEventListener('click', () => {
  const open = menu.classList.toggle('open');
  burger.setAttribute('aria-expanded', String(open));
});
links.forEach(a => a.addEventListener('click', () => { menu.classList.remove('open'); burger.setAttribute('aria-expanded', 'false'); }));

/* Cursor glow + card spotlight/tilt */
if (matchMedia('(hover: hover)').matches && !reduce) {
  addEventListener('pointermove', e => {
    root.style.setProperty('--cx', e.clientX + 'px');
    root.style.setProperty('--cy', e.clientY + 'px');
  }, { passive: true });
  $$('.card').forEach(card => {
    card.addEventListener('pointermove', e => {
      const r = card.getBoundingClientRect();
      const x = (e.clientX - r.left) / r.width, y = (e.clientY - r.top) / r.height;
      card.style.setProperty('--mx', x * 100 + '%');
      card.style.setProperty('--my', y * 100 + '%');
      card.style.transform = `rotateX(${(.5 - y) * 8}deg) rotateY(${(x - .5) * 8}deg) translateY(-4px)`;
    });
    card.addEventListener('pointerleave', () => { card.style.transform = ''; });
  });
}

/* Experience tabs */
const tabs = $$('.tab');
function selectTab(tab, focus) {
  tabs.forEach(t => {
    const on = t === tab;
    t.setAttribute('aria-selected', String(on));
    t.tabIndex = on ? 0 : -1;
    const p = document.getElementById(t.getAttribute('aria-controls'));
    p.hidden = !on;
    p.classList.toggle('show', on);
  });
  if (focus) tab.focus();
}
tabs.forEach((t, i) => {
  t.addEventListener('click', () => selectTab(t));
  t.addEventListener('keydown', e => {
    const k = { ArrowDown: 1, ArrowRight: 1, ArrowUp: -1, ArrowLeft: -1 }[e.key];
    if (k) { e.preventDefault(); selectTab(tabs[(i + k + tabs.length) % tabs.length], true); }
  });
});

$('#year').textContent = new Date().getFullYear();
applyLang(root.lang === 'es' ? 'es' : 'en');
applyTheme(root.dataset.theme);
onScroll();
