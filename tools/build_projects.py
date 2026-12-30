"""Generates projects/<slug>/index.html (case-study pages). Run from the repo root: python tools/build_projects.py"""
import html, json, os

E = html.escape

PROJECTS = {
  "grafo": {
    "icon": "🕒", "title": "Grafo",
    "badge": ("In production", "En producción"),
    "tagline": ("Multi-tenant SaaS ecosystem for biometric attendance control.",
                "Ecosistema SaaS multitenant para control de asistencias por marcación biométrica."),
    "stack": ["Java", "Spring Boot", "Angular", "Tailwind", "Capacitor", "PostgreSQL", "Docker", "Caddy", "GitHub Actions"],
    "cta": {"url": "https://grafo.biz", "host": "grafo.biz", "live": ("Live", "En vivo")},
    "problem": ("Companies need to control employee attendance with reliable biometric clock-ins, keep each company's data strictly isolated, and have several apps share one login.",
                "Las empresas necesitan controlar la asistencia con marcaciones biométricas confiables, aislar estrictamente los datos de cada empresa y que varias apps compartan un solo login."),
    "solution": ("A shared platform with a single login and an app launcher. Attendance is the first app built; each new app lives on its own subdomain and joins the platform without touching the others.",
                 "Una plataforma compartida con un solo login y un launcher de apps. Asistencias es la primera app; cada app nueva vive en su propio subdominio y se suma sin tocar a las demás."),
    "highlights": [
      ("Tenant isolation enforced by the database with PostgreSQL Row-Level Security.", "Aislamiento por tenant garantizado por la base de datos con Row-Level Security de PostgreSQL."),
      ("One web panel and a mobile app (Capacitor) on the same Angular codebase.", "Un panel web y una app móvil (Capacitor) sobre el mismo código Angular."),
      ("Stateless sessions with JWT in a header, no cookies.", "Sesiones sin estado con JWT en un header, sin cookies."),
      ("Wildcard DNS plus an auto-configuring reverse proxy: a new app gets its subdomain and TLS certificate by just declaring labels.", "DNS wildcard y un proxy inverso autoconfigurable: una app nueva obtiene subdominio y certificado TLS solo con declarar etiquetas."),
      ("Push to main builds the image, publishes it and redeploys the stack automatically.", "Cada push a main construye la imagen, la publica y redespliega el stack automáticamente."),
      ("Architecture rules enforced by tooling: ArchUnit tests, commit hooks and a code-style gate in CI.", "Reglas de arquitectura impuestas por herramientas: tests ArchUnit, hooks de commit y una compuerta de estilo en CI."),
    ],
    "diagrams": [
      ("ecosystem-architecture", "Ecosystem architecture", "Arquitectura del ecosistema"),
      ("clock-in-sequence", "Clock-in sequence", "Secuencia de marcación"),
      ("event-dataflow", "Event data flow", "Flujo de eventos"),
    ],
  },
  "claims-classifier": {
    "icon": "🧭", "title": "Claims Classifier",
    "github": "https://github.com/josedubrez/claims-classifier",
    "badge": ("Side project", "Proyecto personal"),
    "tagline": ("Claims intake and classification with a LangGraph4j workflow and a read-only MCP server.",
                "Recepción y clasificación de reclamos con un flujo LangGraph4j y un servidor MCP de solo lectura."),
    "stack": ["Java", "Spring Boot", "Spring AI", "LangGraph4j", "MCP", "Angular", "PostgreSQL"],
    "problem": ("Incoming claims have to be routed to the right module and prioritized before anyone can act on them, and that triage is slow and inconsistent when done by hand.",
                "Los reclamos entrantes deben dirigirse al módulo correcto y priorizarse antes de actuar, y ese triage manual es lento e inconsistente."),
    "solution": ("An orchestrator detects the affected module, looks up related incidents through a domain MCP server, applies priority rules and suggests actions. It only classifies and suggests: nothing is executed.",
                 "Un orquestador detecta el módulo afectado, consulta incidentes relacionados en un servidor MCP de dominio, aplica reglas de prioridad y sugiere acciones. Solo clasifica y sugiere: no ejecuta nada."),
    "highlights": [
      ("ClaimGraph workflow: detect module, fetch incidents, classify with a priority policy, suggest actions.", "Flujo ClaimGraph: detectar módulo, traer incidentes, clasificar con una política de prioridad y sugerir acciones."),
      ("A claim with no detectable module ends as NEEDS_REVIEW instead of guessing.", "Un reclamo sin módulo detectable termina en NEEDS_REVIEW en lugar de adivinar."),
      ("Hexagonal design: the assessor is a port with a keyword heuristic by default and an optional LLM adapter.", "Diseño hexagonal: el evaluador es un puerto con una heurística por palabras clave por defecto y un adaptador LLM opcional."),
      ("Read-only MCP server exposes the modules catalog, incidents and available actions.", "El servidor MCP de solo lectura expone el catálogo de módulos, los incidentes y las acciones disponibles."),
      ("Explicit failure path: processing errors mark the claim FAILED and return HTTP 502 with the claim stored.", "Camino de falla explícito: los errores de procesamiento marcan el reclamo como FAILED y devuelven HTTP 502 con el reclamo guardado."),
      ("Stateless JWT authentication with ADMIN, ANALYST and VIEWER roles enforced in the API and reflected in the UI; users and roles are versioned with Flyway.", "Autenticación JWT sin estado con roles ADMIN, ANALYST y VIEWER aplicados en la API y reflejados en la interfaz; usuarios y roles versionados con Flyway."),
      ("Tailwind and Angular Material interface with dashboard, claim detail and light and dark themes, localized to Spanish through central label maps.", "Interfaz con Tailwind y Angular Material: dashboard, detalle del reclamo y temas claro y oscuro, localizada al español mediante mapas de etiquetas centralizados."),
    ],
    "diagrams": [
      ("component-architecture", "Component architecture", "Arquitectura de componentes"),
      ("login-auth-sequence", "Login and authorization", "Login y autorización"),
      ("submit-claim-sequence", "Submit claim", "Envío de reclamo"),
      ("claim-graph-workflow", "Claim graph", "Grafo del reclamo"),
      ("failure-path-sequence", "Claim processing failure", "Falla en el procesamiento"),
    ],
  },
  "vendor-inbox": {
    "icon": "📥", "title": "Vendor Inbox",
    "github": "https://github.com/josedubrez/vendor-inbox",
    "badge": ("Side project", "Proyecto personal"),
    "tagline": ("Triage of vendor commercial documents: classify, extract, prioritize and suggest actions.",
                "Triage de documentos comerciales de proveedores: clasificar, extraer, priorizar y sugerir acciones."),
    "stack": ["Java", "Spring Boot", "Spring AI", "LangGraph4j", "MCP", "Angular", "PostgreSQL"],
    "problem": ("Vendors send invoices, purchase orders, delivery notes, credit notes and quotations in any format, and someone has to read, classify and route each one.",
                "Los proveedores envían facturas, órdenes de compra, remitos, notas de crédito y cotizaciones en cualquier formato, y alguien debe leer, clasificar y derivar cada uno."),
    "solution": ("An API that accepts text, JSON, XML or CSV, detects the format, extracts the fields with an LLM, classifies and prioritizes the document and suggests the next actions, keeping every extra field the vendor sent.",
                 "Una API que acepta texto, JSON, XML o CSV, detecta el formato, extrae los campos con un LLM, clasifica y prioriza el documento y sugiere las próximas acciones, conservando todo campo extra que envíe el proveedor."),
    "highlights": [
      ("Idempotent ingestion: a hash of vendor and document number (or content) prevents duplicates.", "Ingesta idempotente: un hash de proveedor y número de documento (o contenido) evita duplicados."),
      ("Automatic format detection for plain text, JSON, XML and CSV.", "Detección automática de formato para texto plano, JSON, XML y CSV."),
      ("Unknown fields are preserved as additional fields, so nothing the vendor sends is lost.", "Los campos desconocidos se conservan como campos adicionales, así no se pierde nada de lo que envía el proveedor."),
      ("Processing status is separate from sync status; if the LLM fails the document is saved as NEEDS_REVIEW with the error.", "El estado de procesamiento es independiente del de sincronización; si falla el LLM el documento se guarda como NEEDS_REVIEW con el error."),
      ("Domain MCP server with a document catalog, area policies and available actions.", "Servidor MCP de dominio con catálogo de documentos, políticas por área y acciones disponibles."),
      ("Suggestions only: nothing is synced to an ERP.", "Solo sugerencias: no se sincroniza nada con un ERP."),
      ("JWT authentication with admin, analyst and viewer roles, login lockout after repeated failures, and user status and role revalidated on every token.", "Autenticación JWT con roles administrador, analista y lector, bloqueo de login tras intentos fallidos y revalidación del estado y rol del usuario en cada token."),
      ("Material and Tailwind interface with dark and light themes and role-aware screens.", "Interfaz con Material y Tailwind, temas oscuro y claro y pantallas según el rol."),
    ],
    "diagrams": [
      ("architecture", "Architecture", "Arquitectura"),
      ("workflow", "Processing flow", "Flujo de procesamiento"),
      ("sequence", "Submit sequence", "Secuencia de envío"),
      ("login-sequence", "Sign-in sequence", "Secuencia de login"),
    ],
  },
  "nuevamente": {
    "icon": "🧠", "title": "NuevaMente",
    "badge": ("Team hackathon", "Hackathon en equipo"),
    "tagline": ("Institutional e-learning platform that turns internal documents into flashcards, quizzes and summaries, grounded in the sources and checked by a reviewer agent.",
                "Plataforma institucional de e-learning que convierte documentos internos en flashcards, quizzes y resúmenes, basados en las fuentes y revisados por un agente revisor."),
    "stack": ["Python", "FastAPI", "LangGraph", "FAISS", "Gemini", "Streamlit", "SQLite", "OCI Object Storage"],
    "problem": ("Passive reading of manuals and policies has low retention, instructional design is slow when done by hand, and generated content is risky in regulated sectors like health and fintech because of hallucinations.",
                "La lectura pasiva de manuales y políticas retiene poco, el diseño instruccional manual es lento y el contenido generado es riesgoso en sectores regulados como salud y fintech por las alucinaciones."),
    "solution": ("Admins upload documents and assign topics to students. A LangGraph pipeline retrieves the relevant fragments, writes the material in the requested format and a reviewer agent scores it before a student sees it, with cited sources.",
                 "Los administradores suben documentos y asignan temas a los estudiantes. Un pipeline LangGraph recupera los fragmentos relevantes, redacta el material en el formato pedido y un agente revisor lo puntúa antes de que lo vea el estudiante, con fuentes citadas."),
    "role": ("Team project, built during the hackathon. My contribution was on the backend/API track: generation contracts per topic with error handling, the SQLite schema v4 migration with a centralized data Store, content generation per topic with permissions and admin review, and topic creation with documents.",
             "Proyecto en equipo, construido durante el hackathon. Mi aporte fue en el backend/API: contratos de generación por tema con manejo de errores, la migración del esquema SQLite a la v4 con un Store de datos centralizado, la generación de contenido por tema con permisos y revisión del administrador, y la creación de temas con documentos."),
    "highlights": [
      ("Review loop: a reviewer agent scores source fidelity, pedagogical quality and format; below the thresholds the writer retries, up to 3 attempts.", "Ciclo de revisión: un agente revisor puntúa fidelidad a las fuentes, calidad pedagógica y formato; si no alcanza los umbrales el redactor reintenta, hasta 3 veces."),
      ("Content that is never approved is returned as requires-review instead of being passed off as valid.", "El contenido que nunca se aprueba se devuelve como requiere revisión en lugar de hacerse pasar por válido."),
      ("Roles: students generate only for assigned topics; their pending results wait for admin approval.", "Roles: los estudiantes generan solo para temas asignados; sus resultados pendientes esperan la aprobación del administrador."),
      ("Five output formats (flashcards, quiz, tutorial, summary, script) with structured output and cited sources.", "Cinco formatos de salida (flashcards, quiz, tutorial, resumen, guion) con salida estructurada y fuentes citadas."),
      ("Safe uploads: PDF, Markdown and text with size, page and character limits; encrypted and scanned PDFs are rejected with clear errors.", "Cargas seguras: PDF, Markdown y texto con límites de tamaño, páginas y caracteres; los PDF cifrados o escaneados se rechazan con errores claros."),
      ("Argon2 password hashing, Bearer sessions and login throttling; originals and approved content backed up to OCI Object Storage.", "Hash de contraseñas con Argon2, sesiones Bearer y límite de intentos de login; originales y contenido aprobado respaldados en OCI Object Storage."),
      ("Around 400 automated tests across the graph, API, OCI storage and UI.", "Alrededor de 400 tests automatizados sobre el grafo, la API, el almacenamiento en OCI y la interfaz."),
    ],
    "diagrams": [
      ("component-architecture", "Component architecture", "Arquitectura de componentes"),
      ("ingestion-flow", "Document ingestion", "Ingesta de documentos"),
      ("generation-graph", "Generation graph", "Grafo de generación"),
      ("generate-content-sequence", "Generate content (sequence)", "Generar contenido (secuencia)"),
    ],
  },
}

UI = {
  "back": ("Back to portfolio", "Volver al portfolio"),
  "problem": ("The problem", "El problema"),
  "solution": ("The solution", "La solución"),
  "highlights": ("Highlights", "Puntos destacados"),
  "diagrams": ("Architecture diagrams", "Diagramas de arquitectura"),
  "diagrams_hint": ("Interactive: pan, zoom and hover the nodes.", "Interactivos: mové, hacé zoom y pasá el mouse sobre los nodos."),
  "fullscreen": ("Open full screen ↗", "Abrir en pantalla completa ↗"),
  "shots": ("Screenshots", "Capturas de pantalla"),
  "role": ("My contribution", "Mi aporte"),
  "close": ("Close", "Cerrar"),
}


SHOT_CAPTIONS = {
  "02-dashboard.png": ("Dashboard", "Dashboard"),
  "03-new-claim.png": ("New claim", "Nuevo reclamo"),
  "04-claim-detail.png": ("Claim detail", "Detalle del reclamo"),
  "05-viewer-dashboard.png": ("Viewer role", "Rol lector"),
  "06-dashboard-light.png": ("Light theme", "Tema claro"),
  "07-viewer-forbidden.png": ("Access denied", "Acceso denegado"),
  "02-inbox.png": ("Inbox", "Bandeja"),
  "03-detail.png": ("Document detail", "Detalle del documento"),
  "04-submit-dialog.png": ("Submit a document", "Nuevo documento"),
  "05-inbox-viewer.png": ("Viewer role", "Rol lector"),
  "06-inbox-light.png": ("Light theme", "Tema claro"),
}

def key(slug, name):
    return f"{slug}.{name}"


def build(slug, p, shots):
    es = {}
    def t(name, pair):
        k = key(slug, name); es[k] = pair[1]
        return f'data-i18n="{k}"', pair[0]
    def ui(name):
        k = "ui." + name; es[k] = UI[name][1]
        return f'data-i18n="{k}"', UI[name][0]
    a, tx = t("badge", p["badge"]); badge = f'<span class="badge" {a}>{E(tx)}</span>'
    a, tx = t("tagline", p["tagline"]); tagline = f'<p class="lead" {a}>{E(tx)}</p>'
    chips = "".join(f'<span class="chip">{E(s)}</span>' for s in p["stack"])
    a, tx = t("problem", p["problem"]); problem = f'<p {a}>{E(tx)}</p>'
    a, tx = t("solution", p["solution"]); solution = f'<p {a}>{E(tx)}</p>'
    lis = ""
    for i, h in enumerate(p["highlights"]):
        a, tx = t(f"h{i}", h); lis += f'<li {a}>{E(tx)}</li>'
    tabs, panels = "", ""
    for i, (f, en, esn) in enumerate(p["diagrams"]):
        k = key(slug, f"d{i}"); es[k] = esn
        sel = "true" if i == 0 else "false"
        tabs += f'<button class="dtab" role="tab" aria-selected="{sel}" data-src="diagrams/{f}.html" data-i18n="{k}">{E(en)}</button>'
    first = p["diagrams"][0][0]
    shot_html = ""
    if shots:
        a, tx = ui("shots")
        items = ""
        for i, s in enumerate(shots):
            cen, ces = SHOT_CAPTIONS.get(s, (s, s))
            k = key(slug, f"shot{i}"); es[k] = ces
            act = "true" if i == 0 else "false"
            items += (f'<div class="shot-item" data-active="{act}">'
                      f'<button class="shot-btn" type="button" aria-expanded="{act}" aria-label="{E(cen)}">'
                      f'<img src="shots/{s}" alt="{E(p["title"])}: {E(cen)}" loading="lazy">'
                      f'<span class="shot-cap" data-i18n="{k}">{E(cen)}</span></button>'
                      f'<button class="shot-zoom" type="button" aria-label="Expand">⤢</button></div>')
        shot_html = f'<section><div class="container"><p class="eyebrow reveal" {a}>{E(tx)}</p><div class="shots reveal" role="group">{items}</div></div></section>'
    def U(n):
        a, tx = ui(n); return a, E(tx)
    cta_html = ""
    c = p.get("cta")
    if c:
        k = key(slug, "live"); es[k] = c["live"][1]
        badge = (f'<a class="live-pill" href="{E(c["url"])}" target="_blank" rel="noopener" aria-label="{E(c["host"])}">'
                 f'<i></i><span data-i18n="{k}">{E(c["live"][0])}</span><em>· {E(c["host"])} ↗</em></a>')
    if p.get("github"):
        badge = (f'<a class="gh-pill" href="{E(p["github"])}" target="_blank" rel="noopener" aria-label="GitHub: {E(p["title"])}">'
                 f'<svg viewBox="0 0 16 16" aria-hidden="true"><path fill="currentColor" d="M8 0C3.58 0 0 3.58 0 8c0 3.54 2.29 6.53 5.47 7.59.4.07.55-.17.55-.38 0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-.82-1.13-.28-.15-.68-.52-.01-.53.63-.01 1.08.58 1.23.82.72 1.21 1.87.87 2.33.66.07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82.64-.18 1.32-.27 2-.27.68 0 1.36.09 2 .27 1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48 0 1.07-.01 1.93-.01 2.2 0 .21.15.46.55.38A8.013 8.013 0 0016 8c0-4.42-3.58-8-8-8z"/></svg><span>GitHub ↗</span></a>')
    role_html = ""
    if p.get("role"):
        ra, rt = t("role", p["role"]); rha, rht = U("role")
        role_html = f'<div class="skill role reveal"><h3 {rha}>{rht}</h3><p {ra}>{E(rt)}</p></div>'
    close_a, close_t = U("close")
    back_a, back_t = U("back"); pr_a, pr_t = U("problem"); so_a, so_t = U("solution")
    hi_a, hi_t = U("highlights"); di_a, di_t = U("diagrams"); dh_a, dh_t = U("diagrams_hint"); fs_a, fs_t = U("fullscreen")
    extra = json.dumps(es, ensure_ascii=False)
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(p["title"])} · Jose Luis Dubrez</title>
<meta name="description" content="{E(p["tagline"][0])}">
<script>
(function(){{var d=document.documentElement;d.classList.add('js');var t=localStorage.getItem('theme')||(matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light');d.dataset.theme=t;var l=localStorage.getItem('lang')||((navigator.language||'en').startsWith('es')?'es':'en');d.lang=l;}})();
</script>
<link rel="icon" type="image/svg+xml" href="../../assets/favicon.svg">
<link rel="apple-touch-icon" href="../../assets/apple-touch-icon.png">
<link rel="stylesheet" href="../../assets/styles.css?v=24">
</head>
<body>
<div class="progress" id="progress"></div>
<div class="bg" aria-hidden="true"><div class="blob b1"></div><div class="blob b2"></div><div class="blob b3"></div><div class="grid-bg"></div></div>
<div class="cursor-glow" aria-hidden="true"></div>
<header class="site-header">
  <div class="container bar">
    <a class="brand" href="../../index.html">JL<b>D</b></a>
    <div class="controls">
      <button class="switch lang" id="lang-switch" role="switch" aria-label="Language">
        <span class="l en">EN</span><span class="l es">ES</span><span class="knob" id="lang-knob">EN</span>
      </button>
      <button class="switch" id="theme-switch" role="switch" aria-label="Toggle dark mode">
        <span class="knob">
          <svg class="sun" viewBox="0 0 24 24"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg>
          <svg class="moon" viewBox="0 0 24 24"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg>
        </span>
      </button>
    </div>
  </div>
</header>
<main>
  <section class="case-hero">
    <div class="container">
      <a class="back-link reveal" href="../../index.html#projects"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M19 12H5M11 6l-6 6 6 6"/></svg><span {back_a}>{back_t}</span></a>
      <div class="case-title reveal">
        <div class="ico">{p["icon"]}</div>
        <h1>{E(p["title"])} {badge}</h1>
      </div>
      <div class="reveal" style="--d:.12s">{tagline}</div>
      <div class="chips reveal" style="--d:.18s">{chips}</div>
    </div>
  </section>
  <section>
    <div class="container">
      <div class="two">
        <div class="skill reveal"><h3 {pr_a}>{pr_t}</h3>{problem}</div>
        <div class="skill reveal" style="--d:.08s"><h3 {so_a}>{so_t}</h3>{solution}</div>
        {role_html}
      </div>
    </div>
  </section>
  <section>
    <div class="container">
      <p class="eyebrow reveal" {hi_a}>{hi_t}</p>
      <ul class="hl reveal">{lis}</ul>
    </div>
  </section>
  <section>
    <div class="container">
      <p class="eyebrow reveal" {di_a}>{di_t}</p>
      <p class="hint reveal" {dh_a}>{dh_t}</p>
      <div class="dviewer reveal">
        <div class="dtabs" role="tablist">{tabs}</div>
        <div class="dframe"><iframe id="dframe" title="diagram" src="diagrams/{first}.html" loading="lazy"></iframe></div>
        <a class="btn" id="dfull" href="diagrams/{first}.html" target="_blank" rel="noopener" {fs_a}>{fs_t}</a>
      </div>
    </div>
  </section>
  {shot_html}
</main>
<footer>© <span id="year"></span> Jose Luis Dubrez</footer>
<button class="totop" id="totop" aria-label="Back to top">↑</button>
<div class="lightbox" id="lightbox" role="dialog" aria-modal="true" aria-labelledby="lb-title" hidden>
  <div class="lb-bar">
    <span class="lb-title" id="lb-title"></span>
    <button class="lb-close" id="lb-close" type="button"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg><span {close_a}>{close_t}</span><kbd aria-hidden="true">Esc</kbd></button>
  </div>
  <div class="lb-stage"><img alt=""></div>
</div>
<script>window.ES_EXTRA={extra};</script>
<script src="../../assets/main.js?v=3"></script>
<script src="../../assets/project.js?v=6"></script>
</body>
</html>
'''


for slug, p in PROJECTS.items():
    shots_dir = os.path.join("projects", slug, "shots")
    shots = sorted(os.listdir(shots_dir)) if os.path.isdir(shots_dir) else []
    shots = [s for s in shots if s.lower().endswith((".png", ".jpg", ".webp"))]
    os.makedirs(os.path.join("projects", slug), exist_ok=True)
    with open(os.path.join("projects", slug, "index.html"), "w", encoding="utf-8", newline="\n") as f:
        f.write(build(slug, p, shots))
    print(slug, "diagrams:", len(p["diagrams"]), "shots:", len(shots))
