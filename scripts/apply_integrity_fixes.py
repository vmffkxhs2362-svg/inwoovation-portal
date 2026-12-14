"""
Idempotent integrity & SEO/AdSense fixer for inwoovation.com (pairs with Engine/Gates/verify_site_integrity.py).

Each fixer is a pure html -> html transform; run_all() applies them to every page and
writes only files that changed. Safe to re-run: a second run must report 0 changes.

Usage:  python apply_integrity_fixes.py [--dry-run]
"""
import html as html_lib
import math
import os
import re
import sys

PORTAL_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://inwoovation.com/"
GA4_ID = "G-V4RYJBMEDE"
ADSENSE_CLIENT = "ca-pub-8597809158257497"
DEFAULT_OG_IMAGE = SITE + "og-cover.jpg"
WORDS_PER_MINUTE = 200
SKIP_DIRS = {".git", "__pycache__", "node_modules"}

BOT_GUARD_JS = (
    "if ((function(){try{"
    "if(navigator.webdriver||/HeadlessChrome|PhantomJS|Lighthouse|PTST|bot|crawler|spider|slurp|facebookexternalhit|Bytespider|GPTBot|ClaudeBot/i.test(navigator.userAgent)"
    "||location.hostname==='localhost'||location.hostname==='127.0.0.1'"
    "||(window.outerWidth===0&&window.outerHeight===0)||window.innerHeight>=4000||screen.height>=4000"
    "||(screen.width===1366&&screen.height===1366)||(screen.width===800&&screen.height===600)"
    "||(/iPhone|iPod/i.test(navigator.userAgent)&&Math.max(screen.width,screen.height)>=1400)"
    "||(/Chrome\\//i.test(navigator.userAgent)&&!window.chrome)"
    "||(!navigator.languages||navigator.languages.length===0))return true;"
    "if(/X11;\\s*Linux/i.test(navigator.userAgent)&&!/Android/i.test(navigator.userAgent)){"
    "var c=document.createElement('canvas'),g=c.getContext('webgl')||c.getContext('experimental-webgl');"
    "if(g){var d=g.getExtension('WEBGL_debug_renderer_info');"
    "if(d&&/SwiftShader|llvmpipe|Mesa OffScreen|Software Rasterizer/i.test(String(g.getParameter(d.UNMASKED_RENDERER_WEBGL)||'')))return true;}}"
    "}catch(_e){}return false;})()) { window['ga-disable-G-V4RYJBMEDE'] = true; }"
)

LEGACY_BOT_GUARD_RE = re.compile(
    r"if\s*\([^\n]*?\)\s*\{\s*window\['ga-disable-G-V4RYJBMEDE'\]\s*=\s*true;\s*\}"
)

HUB_DIRS_GROUP = (
    "articles/de|articles/ja|tools|grants|articles|crops|climate|wiki|"
    "handbooks|smartfarm|suite|podcasts|benchmarks|parts|embed"
)
HUB_DIRS_SET = {
    "articles/de", "articles/ja", "tools", "grants", "articles", "crops", "climate",
    "wiki", "handbooks", "smartfarm", "suite", "podcasts", "benchmarks", "parts", "embed",
}

STD_TOP_NAV_BLOCK_RE = re.compile(
    r"<!-- INW-STD-NAV-START -->[\s\S]*?<!-- INW-STD-NAV-END -->"
)

STD_TOP_NAV_HTML = """<!-- INW-STD-NAV-START -->
<nav class="inw-top-nav" aria-label="Main Navigation" style="background: #0f172a; border-bottom: 1px solid #1e293b; padding: 12px 20px; font-family: system-ui, -apple-system, sans-serif; box-sizing: border-box; width: 100%;">
  <div style="max-width: 1200px; margin: 0 auto; display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 12px;">
    <a href="/" style="color: #10b981; font-weight: 800; font-size: 1.15rem; text-decoration: none; letter-spacing: -0.02em;">Inwoovation Lab</a>
    <div style="display: flex; flex-wrap: wrap; gap: 14px; font-size: 0.9rem;">
      <a href="/" style="color: #e2e8f0; text-decoration: none;">Home</a>
      <a href="/tools/" style="color: #e2e8f0; text-decoration: none;">Calculators</a>
      <a href="/grants/" style="color: #34d399; font-weight: 600; text-decoration: none;">Grants</a>
      <a href="/articles/" style="color: #38bdf8; font-weight: 600; text-decoration: none;">Articles</a>
      <a href="/wiki/" style="color: #e2e8f0; text-decoration: none;">Wiki</a>
      <a href="/climate/" style="color: #e2e8f0; text-decoration: none;">Climate Hub</a>
      <a href="/crops/" style="color: #e2e8f0; text-decoration: none;">Crops</a>
      <a href="/tools/venlocad-3d.html" style="color: #10b981; font-weight: 600; text-decoration: none;">VenloCAD 3D</a>
      <button type="button" onclick="window.InwooPalette && window.InwooPalette.open()" style="background: rgba(15, 23, 42, 0.9); color: #38bdf8; border: 1px solid rgba(56, 189, 248, 0.4); padding: 6px 12px; border-radius: 6px; font-size: 0.85rem; font-weight: 700; cursor: pointer; display: inline-flex; align-items: center; gap: 6px;">🔍 Search <kbd style="background: rgba(255,255,255,0.1); padding: 1px 5px; border-radius: 4px; font-size: 0.72rem;">Ctrl+K</kbd></button>
      <a href="/about.html" style="color: #e2e8f0; text-decoration: none;">About</a>
    </div>
  </div>
</nav>
<!-- INW-STD-NAV-END -->"""

CONSENT_DEFAULT_JS = (
    "gtag('consent', 'default', {"
    "'ad_storage':'denied','ad_user_data':'denied','ad_personalization':'denied','analytics_storage':'denied',"
    "'wait_for_update':500,"
    "'region':['AT','BE','BG','HR','CY','CZ','DK','EE','FI','FR','DE','GR','HU','IS','IE','IT','LV','LI','LT','LU','MT','NL','NO','PL','PT','RO','SK','SI','ES','SE','GB','CH']"
    "});"
    "try{var _c=localStorage.getItem('inw_gdpr_consent_v2');"
    "if(_c==='granted')gtag('consent','update',{'ad_storage':'granted','ad_user_data':'granted','ad_personalization':'granted','analytics_storage':'granted'});}"
    "catch(_e){}"
)

GA4_SNIPPET = f"""
    <!-- Google tag (gtag.js) -->
    <script async src="https://www.googletagmanager.com/gtag/js?id={GA4_ID}"></script>
    <script>
       {BOT_GUARD_JS}
       window.dataLayer = window.dataLayer || [];
       function gtag(){{dataLayer.push(arguments);}}
       {CONSENT_DEFAULT_JS}
       gtag('js', new Date());
       gtag('config', '{GA4_ID}');
    </script>"""

ADSENSE_META_SNIPPET = f'\n    <meta name="google-adsense-account" content="{ADSENSE_CLIENT}">'
ADSENSE_SCRIPT_SNIPPET = f'\n    <script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client={ADSENSE_CLIENT}" crossorigin="anonymous"></script>'

# Self-applied authority claims -> truthful wording. External-literature citations
# ("grounded in peer-reviewed engineering standards") are intentionally left untouched.
CLAIM_REWRITES = [
    (r"(\d+)-volume peer-reviewed", r"\1-volume open-access"),
    (r"(\d+) peer-reviewed monographs", r"\1 technical monographs"),
    (r"Peer-Reviewed (?:SOTA|Agronomy) Monograph", "Engineering Monograph"),
    (r"Peer-Reviewed Whitepaper", "Engineering Whitepaper"),
    (r"(>\s*)Peer-Reviewed(\s*</span>)", r"\1Technical Note\2"),
    (r"Peer-Reviewed Engineering Standards\.", "Grounded in Published Engineering Standards."),
    (r"Peer-reviewed computational formulations strictly adhere to", "Computational formulations follow"),
    (r"Peer-Reviewed Citations", "Cited References"),
    (r"Peer-Reviewed Agricultural Science Papers", "Agricultural Science Research Notes"),
    (r"(?i)doctoral and peer-reviewed plant physiology", "In-depth plant physiology"),
    (r"peer-reviewed botanical science papers", "botanical science research notes"),
    (r"Peer-Reviewed Vacuum Systems Engineering Guides", "Vacuum Systems Engineering Guides"),
    (r"Peer-Reviewed Reference Index", "Academic Literature Reference Index"),
    (r"read our peer-reviewed guide", "read our technical guide"),
    (r"free, peer-reviewed precision", "free, literature-grounded precision"),
]
EXPLORE_FIX = (r"Explore In-depth plant physiology", "Explore in-depth plant physiology")

CTRL_FIXES = [
    ("\x09ext{", r"\text{"),
    ("\x09imes", r"\times"),
    ("\x09au", r"\tau"),
    ("\x09heta", r"\theta"),
    ("\x07pprox", r"\approx"),
    ("\x07lpha", r"\alpha"),
    ("\x08eta", r"\beta"),
    ("\x0barepsilon", r"\varepsilon"),
    ("\x0crac{", r"\frac{"),
]

GREEK_AND_SYMBOLS = [
    (r"\\Delta(?![a-zA-Z])", "Δ"),
    (r"\\Gamma(?![a-zA-Z])", "Γ"),
    (r"\\Theta(?![a-zA-Z])", "Θ"),
    (r"\\Lambda(?![a-zA-Z])", "Λ"),
    (r"\\Phi(?![a-zA-Z])", "Φ"),
    (r"\\Psi(?![a-zA-Z])", "Ψ"),
    (r"\\Omega(?![a-zA-Z])", "Ω"),
    (r"\\alpha(?![a-zA-Z])", "α"),
    (r"\\beta(?![a-zA-Z])", "β"),
    (r"\\gamma(?![a-zA-Z])", "γ"),
    (r"\\delta(?![a-zA-Z])", "δ"),
    (r"\\varepsilon(?![a-zA-Z])", "ε"),
    (r"\\epsilon(?![a-zA-Z])", "ε"),
    (r"\\zeta(?![a-zA-Z])", "ζ"),
    (r"\\eta(?![a-zA-Z])", "η"),
    (r"\\theta(?![a-zA-Z])", "θ"),
    (r"\\kappa(?![a-zA-Z])", "κ"),
    (r"\\lambda(?![a-zA-Z])", "λ"),
    (r"\\mu(?![a-zA-Z])", "μ"),
    (r"\\nu(?![a-zA-Z])", "ν"),
    (r"\\xi(?![a-zA-Z])", "ξ"),
    (r"\\pi(?![a-zA-Z])", "π"),
    (r"\\rho(?![a-zA-Z])", "ρ"),
    (r"\\sigma(?![a-zA-Z])", "σ"),
    (r"\\tau(?![a-zA-Z])", "τ"),
    (r"\\phi(?![a-zA-Z])", "φ"),
    (r"\\chi(?![a-zA-Z])", "χ"),
    (r"\\psi(?![a-zA-Z])", "ψ"),
    (r"\\omega(?![a-zA-Z])", "ω"),
    (r"\\cdot(?![a-zA-Z])", "·"),
    (r"\\times(?![a-zA-Z])", "×"),
    (r"\\pm(?![a-zA-Z])", "±"),
    (r"\\mp(?![a-zA-Z])", "∓"),
    (r"\\ge(?![a-zA-Z])", "≥"),
    (r"\\geq(?![a-zA-Z])", "≥"),
    (r"\\le(?![a-zA-Z])", "≤"),
    (r"\\leq(?![a-zA-Z])", "≤"),
    (r"\\ne(?![a-zA-Z])", "≠"),
    (r"\\neq(?![a-zA-Z])", "≠"),
    (r"\\approx(?![a-zA-Z])", "≈"),
    (r"\\sim(?![a-zA-Z])", "∼"),
    (r"\\propto(?![a-zA-Z])", "∝"),
    (r"\\infty(?![a-zA-Z])", "∞"),
    (r"\\partial(?![a-zA-Z])", "∂"),
    (r"\\nabla(?![a-zA-Z])", "∇"),
    (r"\\int(?![a-zA-Z])", "∫"),
    (r"\\sum(?![a-zA-Z])", "∑"),
    (r"\\prod(?![a-zA-Z])", "∏"),
    (r"\\xrightarrow\{([^}]*)\}", r"→(\1)"),
    (r"\\rightarrow(?![a-zA-Z])", "→"),
    (r"\\to(?![a-zA-Z])", "→"),
    (r"\\leftarrow(?![a-zA-Z])", "←"),
    (r"\\downarrow(?![a-zA-Z])", "↓"),
    (r"\\uparrow(?![a-zA-Z])", "↑"),
    (r"\\implies(?![a-zA-Z])", "⇒"),
    (r"\\Rightarrow(?![a-zA-Z])", "⇒"),
    (r"\\in(?![a-zA-Z])", "∈"),
    (r"\\ll(?![a-zA-Z])", "≪"),
    (r"\\gg(?![a-zA-Z])", "≫"),
    (r"\\circ(?![a-zA-Z])", "°"),
    (r"\^\{\\circ\}", "°"),
    (r"\^°", "°"),
    (r"\\%", "%"),
    (r"\\quad(?![a-zA-Z])", " "),
    (r"\\,", " "),
    (r"\\;", " "),
    (r"\\left\s*([(\[\{|])", r"\1"),
    (r"\\right\s*([)\]\}|])", r"\1"),
    (r"\\exp(?![a-zA-Z])", "exp"),
    (r"\\ln(?![a-zA-Z])", "ln"),
    (r"\\log(?![a-zA-Z])", "log"),
    (r"\\min(?![a-zA-Z])", "min"),
    (r"\\max(?![a-zA-Z])", "max"),
    (r"\\sin(?![a-zA-Z])", "sin"),
    (r"\\cos(?![a-zA-Z])", "cos"),
    (r"\\tan(?![a-zA-Z])", "tan"),
]

LATEX_DOLLAR_RE = re.compile(
    r"\$(?!\d[\d,]*\.?\d*\s+(?:to|and|or|per|in|for|of|million|billion|thousand|USD|k|M|B)\b)"
    r"([^$\n]{1,160})\$"
)


def _convert_math_inner(expr):
    s = expr.strip()
    for bad, good in CTRL_FIXES:
        s = s.replace(bad, good)
    s = s.replace("{,}", ",")
    s = s.replace(r"\_", "_")
    for pat, rep in GREEK_AND_SYMBOLS:
        s = re.sub(pat, rep, s)
    for _ in range(5):
        s = re.sub(r"\\(?:text|mathrm|textit|mathcal)\{([^{}]*)\}", r"\1", s)
        s = re.sub(r"\\mathbf\{([^{}]*)\}", r"<strong>\1</strong>", s)
        s = re.sub(r"\\dot\{([^{}]*)\}", r"\1&#775;", s)
        s = re.sub(r"\\vec\{([^{}]*)\}", r"\1&#8407;", s)
        s = re.sub(r"_\{([^{}]+)\}", r"<sub>\1</sub>", s)
        s = re.sub(r"\^\{([^{}]+)\}", r"<sup>\1</sup>", s)
        s = re.sub(r"\\sqrt\{([^{}]*)\}", r"√(\1)", s)
        s = re.sub(r"\\frac\{([^{}]*)\}\{([^{}]*)\}", r"(\1)/(\2)", s)
    s = re.sub(r"_([a-zA-Z0-9+\-]+)", r"<sub>\1</sub>", s)
    s = re.sub(r"\^([a-zA-Z0-9+\-]+)", r"<sup>\1</sup>", s)
    s = s.replace("{", "").replace("}", "")
    s = re.sub(r"\s{2,}", " ", s)
    return s


def fix_html_math_and_escapes(html):
    """Heal control-character escape corruptions and render raw LaTeX ($...$, \\(...\\)) into semantic HTML."""
    parts = re.split(r"(<(?:script|style)\b[^>]*>.*?</(?:script|style)>)", html, flags=re.S | re.I)
    for i in range(0, len(parts), 2):
        chunk = parts[i]
        for bad, good in CTRL_FIXES:
            chunk = chunk.replace(bad, good)
        chunk = re.sub(r"\\\[(.*?)\\\]", lambda m: _convert_math_inner(m.group(1)), chunk, flags=re.S)
        chunk = re.sub(r"\$\$(.*?)\$\$", lambda m: _convert_math_inner(m.group(1)), chunk, flags=re.S)
        chunk = re.sub(r"\\\(([^)\n]{1,160})\\\)", lambda m: _convert_math_inner(m.group(1)), chunk)

        def _replace_dollar(m):
            inner = m.group(1)
            if re.search(r"</?[a-zA-Z]", inner):
                return m.group(0)
            if re.search(r"\\|[_^%]|[=<>±×·Δσλτμρηαβγθ–—]", inner) or re.fullmatch(r"[A-Za-z0-9_.+\-–—]+", inner):
                return _convert_math_inner(inner)
            return m.group(0)

        chunk = LATEX_DOLLAR_RE.sub(_replace_dollar, chunk)
        # Convert any residual bare LaTeX commands (\frac, \sqrt, \dot, \text, \cdot, etc.) outside $...$
        if any(tok in chunk for tok in ("\\frac{", "\\sqrt{", "\\dot{", "\\text{", "\\cdot", "\\times", "\\approx", "\\pm", "\\Delta", "_{", "^{")):
            chunk = chunk.replace("{,}", ",")
            chunk = chunk.replace(r"\_", "_")
            for pat, rep in GREEK_AND_SYMBOLS:
                chunk = re.sub(pat, rep, chunk)
            for _ in range(5):
                chunk = re.sub(r"\\(?:text|mathrm|textit|mathcal)\{([^{}]*)\}", r"\1", chunk)
                chunk = re.sub(r"\\mathbf\{([^{}]*)\}", r"<strong>\1</strong>", chunk)
                chunk = re.sub(r"\\dot\{([^{}]*)\}", r"\1&#775;", chunk)
                chunk = re.sub(r"\\vec\{([^{}]*)\}", r"\1&#8407;", chunk)
                chunk = re.sub(r"_\{([^{}]+)\}", r"<sub>\1</sub>", chunk)
                chunk = re.sub(r"\^\{([^{}]+)\}", r"<sup>\1</sup>", chunk)
                chunk = re.sub(r"\\sqrt\{([^{}]*)\}", r"√(\1)", chunk)
                chunk = re.sub(r"\\frac\{([^{}]*)\}\{([^{}]*)\}", r"(\1)/(\2)", chunk)
        parts[i] = chunk
    return "".join(parts)


def visible_words(html):
    body = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", html, flags=re.S | re.I)
    return len(re.sub(r"<[^>]+>", " ", body).split())


def fix_dead_host(html):
    """smartfarm.inwoovation.com is a dead legacy host; also heal legacy broken internal tool links."""
    html = re.sub(r"https?://smartfarm\.inwoovation\.com/?", SITE + "smartfarm/", html)
    html = html.replace("smartfarm.inwoovation.com", "inwoovation.com/smartfarm")
    html = re.sub(r"https?://wiki\.inwoovation\.com/?", SITE + "wiki/", html)
    # Heal legacy internal tool links & protocol-relative scripts
    html = html.replace('href="/smartfarm/nutrient.html"', 'href="/tools/hydroponic-nutrient-solution-calculator.html"')
    html = html.replace('href="/tools/psychrometric-chart.html"', 'href="/tools/psychrometric-mollier-greenhouse-dehumidifier.html"')
    html = html.replace('src="//translate.google.com/translate_a/element.js', 'src="https://translate.google.com/translate_a/element.js')
    return html


def fix_claims(html):
    for pattern, replacement in CLAIM_REWRITES + [EXPLORE_FIX]:
        html = re.sub(pattern, replacement, html)
    return html


def fix_reading_time(html):
    minutes = max(1, math.ceil(visible_words(html) / WORDS_PER_MINUTE))
    return re.sub(r"((?:Reading|Read)\s*Time:?\s*)\d+(\s*min)", rf"\g<1>{minutes}\g<2>", html)


def fix_ga4(html):
    if not re.search(r"<head[^>]*>", html, re.I):
        return html
    if GA4_ID in html:
        if "ga-disable-G-V4RYJBMEDE" in html:
            if BOT_GUARD_JS not in html:
                html = LEGACY_BOT_GUARD_RE.sub(lambda _m: BOT_GUARD_JS, html, count=1)
        elif "window.dataLayer = window.dataLayer || [];" in html:
            html = html.replace(
                "window.dataLayer = window.dataLayer || [];",
                BOT_GUARD_JS + "\n       window.dataLayer = window.dataLayer || [];",
                1,
            )
        head_m = re.search(r"<head\b[^>]*>[\s\S]*?</head>", html, re.I)
        if head_m and "gtag('consent'" not in head_m.group(0):
            html = re.sub(
                r"(?=(?:window\.)?gtag\(\s*['\"]js['\"])",
                lambda _m: CONSENT_DEFAULT_JS + "\n       ",
                html,
                count=1,
            )
        return html
    return re.sub(r"(<head[^>]*>)", lambda m: m.group(1) + GA4_SNIPPET, html, count=1, flags=re.I)


def fix_std_nav(html):
    """Ensure every INW-STD-NAV block across subpages uses canonical trailing-slash hub links and includes /grants/."""
    if "<!-- INW-STD-NAV-START -->" not in html:
        return html
    return STD_TOP_NAV_BLOCK_RE.sub(lambda _m: STD_TOP_NAV_HTML, html, count=1)


def fix_canonical_internal_links(html, rel_path):
    """Normalize internal hub links from .../index.html to canonical trailing-slash URLs outside <script>/<style>."""
    parts = re.split(r"(<(?:script|style)\b[^>]*>[\s\S]*?</(?:script|style)>)", html, flags=re.I)
    parent_dir = os.path.dirname(rel_path).replace("\\", "/")
    for i in range(0, len(parts), 2):
        chunk = parts[i]
        # 1. Absolute site origin index.html links
        chunk = re.sub(
            rf'(href=["\'])https://inwoovation\.com/({HUB_DIRS_GROUP})/index\.html((?:[#?][^"\']*)?)(["\'])',
            r"\1https://inwoovation.com/\2/\3\4",
            chunk,
            flags=re.I,
        )
        chunk = re.sub(
            r'(href=["\'])https://inwoovation\.com/index\.html((?:[#?][^"\']*)?)(["\'])',
            r"\1https://inwoovation.com/\2\3",
            chunk,
            flags=re.I,
        )
        # 2. Root-relative or parent-relative hub index.html links -> /<hub>/
        chunk = re.sub(
            rf'(href=["\'])(?:/|(?:\.\./)+)({HUB_DIRS_GROUP})/index\.html((?:[#?][^"\']*)?)(["\'])',
            r"\1/\2/\3\4",
            chunk,
            flags=re.I,
        )
        # 3. Root-relative or parent-relative root index.html links -> /
        chunk = re.sub(
            r'(href=["\'])(?:/|(?:\.\./)+)index\.html((?:[#?][^"\']*)?)(["\'])',
            r"\1/\2\3",
            chunk,
            flags=re.I,
        )
        # 4. Bare relative hub/index.html on root-level pages -> /<hub>/
        if not parent_dir:
            chunk = re.sub(
                rf'(href=["\'])(?:\./)?({HUB_DIRS_GROUP})/index\.html((?:[#?][^"\']*)?)(["\'])',
                r"\1/\2/\3\4",
                chunk,
                flags=re.I,
            )
            chunk = re.sub(
                r'(href=["\'])(?:\./)?index\.html((?:[#?][^"\']*)?)(["\'])',
                r"\1/\2\3",
                chunk,
                flags=re.I,
            )
        elif parent_dir in HUB_DIRS_SET:
            chunk = re.sub(
                r'(href=["\'])(?:\./)?index\.html((?:[#?][^"\']*)?)(["\'])',
                rf"\1/{parent_dir}/\2\3",
                chunk,
                flags=re.I,
            )
        parts[i] = chunk
    return "".join(parts)


def fix_defer_search_palette(html):
    """Defer the 248 KB global-search-palette.js bundle so it never blocks First Contentful Paint."""
    def _add_defer(match):
        attrs = match.group(1)
        if re.search(r"\bdefer\b", attrs, re.I):
            return match.group(0)
        return f"<script defer{attrs}>"
    return re.sub(r"<script(\b[^>]*global-search-palette\.js[^>]*)>", _add_defer, html, flags=re.I)


def fix_favicon(html):
    """Ensure every live page declares the portal favicon suite in <head>."""
    head_m = re.search(r"<head\b[^>]*>[\s\S]*?</head>", html, re.I)
    if not head_m or re.search(r'<link\b[^>]*\brel=["\'](?:shortcut\s+)?icon["\']', head_m.group(0), re.I):
        return html
    fav_tags = (
        '\n    <link rel="icon" href="/favicon.ico" sizes="any">'
        '\n    <link rel="icon" href="/favicon.svg" type="image/svg+xml">'
        '\n    <link rel="apple-touch-icon" href="/apple-touch-icon.png">'
    )
    if re.search(r'<meta\b[^>]*name=["\']viewport["\'][^>]*>', html, re.I):
        return re.sub(r'(<meta\b[^>]*name=["\']viewport["\'][^>]*>)', lambda m: m.group(1) + fav_tags, html, count=1, flags=re.I)
    return re.sub(r"(</title>)", lambda m: m.group(1) + fav_tags, html, count=1, flags=re.I)


DUMMY_OR_SLOTLESS_INS_RE = re.compile(
    r'\s*(?:<!--[^>]*AdSense[^>]*-->\s*)?'
    r'(?:<div\s+class=["\']ad-space-container["\'][^>]*>\s*<div\s+class=["\']ad-space-placeholder["\'][^>]*>\s*<ins\s+class=["\']adsbygoogle["\'][^>]*>\s*</ins>\s*(?:<script>\s*\(adsbygoogle\s*=\s*window\.adsbygoogle\s*\|\|\s*\[\]\)\.push\(\{\}\);\s*</script>\s*)?</div>\s*</div>'
    r'|<div\s+class=["\']ad-(?:slot|banner|container|unit|box)[^"\']*["\'][^>]*>\s*(?:<div[^>]*>[^<]*</div>\s*)?<ins\s+class=["\']adsbygoogle["\'](?![^>]*data-ad-slot=["\'](?!1234567890|2345678901|3456789012|9876543210|5405747210)[0-9]{10}["\'])[^>]*>\s*</ins>\s*(?:<script>\s*\(adsbygoogle\s*=\s*window\.adsbygoogle\s*\|\|\s*\[\]\)\.push\(\{\}\);\s*</script>\s*)?</div>'
    r'|<div[^>]*>\s*<ins\s+class=["\']adsbygoogle["\'](?![^>]*data-ad-slot=["\'](?!1234567890|2345678901|3456789012|9876543210|5405747210)[0-9]{10}["\'])[^>]*>\s*</ins>\s*(?:<script>\s*\(adsbygoogle\s*=\s*window\.adsbygoogle\s*\|\|\s*\[\]\)\.push\(\{\}\);\s*</script>\s*)?</div>'
    r'|<ins\s+class=["\']adsbygoogle["\'](?![^>]*data-ad-slot=["\'](?!1234567890|2345678901|3456789012|9876543210|5405747210)[0-9]{10}["\'])[^>]*>\s*</ins>\s*(?:<script>\s*\(adsbygoogle\s*=\s*window\.adsbygoogle\s*\|\|\s*\[\]\)\.push\(\{\}\);\s*</script>)?)',
    re.I | re.S,
)


def fix_head_meta_inequalities(html):
    """Escape raw > or < inside <meta ... content="..."> in <head> so regex/HTML parsers never split <meta> tags."""
    head_m = re.search(r"<head\b[^>]*>.*?</head>", html, flags=re.I | re.S)
    if not head_m:
        return html
    head = head_m.group(0)

    def _escape_meta_attr(m):
        prefix, quote, val, suffix = m.group(1), m.group(2), m.group(3), m.group(4)
        if ">" not in val and "<" not in val:
            return m.group(0)
        val_clean = val.replace(">", "&gt;").replace("<", "&lt;")
        return f"{prefix}{quote}{val_clean}{quote}{suffix}"

    new_head = re.sub(
        r'(<meta\b[^>]*?\bcontent=)(")([^"]*)("[^>]*?>)',
        _escape_meta_attr,
        head,
        flags=re.I | re.S,
    )
    if new_head == head:
        return html
    return html[:head_m.start()] + new_head + html[head_m.end():]


def fix_adsense(html, rel_path):
    """Ensure every live content page (except 404.html) carries AdSense account meta & script and zero dummy/slotless <ins>."""
    if os.path.basename(rel_path) == "404.html" or not re.search(r"<head[^>]*>", html, re.I):
        return html
    if not re.search(r'name=["\']google-adsense-account["\']', html, re.I):
        html = re.sub(r"(<head[^>]*>)", lambda m: m.group(1) + ADSENSE_META_SNIPPET, html, count=1, flags=re.I)
    if "adsbygoogle.js" not in html:
        html = re.sub(r"(</head>)", lambda m: ADSENSE_SCRIPT_SNIPPET + "\n" + m.group(1), html, count=1, flags=re.I)
    if 'class="adsbygoogle"' in html or "class='adsbygoogle'" in html:
        html = DUMMY_OR_SLOTLESS_INS_RE.sub("", html)
    return html


def _extract_title(html):
    m = re.search(r"<title[^>]*>(.*?)</title>", html, re.I | re.S)
    if not m:
        return "Inwoovation Lab — Controlled Environment Agriculture Engineering"
    clean = re.sub(r"\s+", " ", html_lib.unescape(m.group(1))).strip()
    return clean.replace('"', "&quot;")


def _extract_meta_desc(html):
    m = re.search(r'<meta\s+[^>]*name=["\']description["\'][^>]*content=["\']([^"\']*)["\']', html, re.I)
    if not m:
        m = re.search(r'<meta\s+[^>]*content=["\']([^"\']*)["\'][^>]*name=["\']description["\']', html, re.I)
    if m and len(m.group(1).strip()) >= 30:
        return m.group(1).strip()
    title = _extract_title(html)
    body_p = re.search(r"<p[^>]*>(.*?)</p>", html, re.I | re.S)
    if body_p:
        p_txt = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", html_lib.unescape(body_p.group(1)))).strip()
        if len(p_txt) >= 50:
            return p_txt[:152].replace('"', "&quot;").rstrip() + "..."
    return f"{title} — Quantitative thermodynamic models, crop steering parameters, and CEA systems engineering by Inwoovation Lab."[:155]


def fix_meta_description(html):
    """Ensure a non-empty <meta name="description" content="..."> is present in <head>."""
    if not re.search(r"</title>", html, re.I):
        return html
    desc = _extract_meta_desc(html)
    html = re.sub(
        r'<meta\s+[^>]*name=["\']description["\'][^>]*content=["\']\s*["\'][^>]*>',
        f'<meta name="description" content="{desc}">',
        html,
        flags=re.I,
    )
    html = re.sub(
        r'<meta\s+content=["\']([^"\']+)["\']\s+name=["\']description["\']\s*/?>',
        r'<meta name="description" content="\1">',
        html,
        flags=re.I,
    )
    if not re.search(r'<meta\s+[^>]*name=["\']description["\']', html, re.I):
        tag = f'\n    <meta name="description" content="{desc}">'
        html = re.sub(r"(</title>)", lambda m: m.group(1) + tag, html, count=1, flags=re.I)
    return html


def fix_opengraph(html, rel_path):
    """Ensure complete OpenGraph and Twitter Card metadata on every live page."""
    if not re.search(r"</head>", html, re.I):
        return html
    title = _extract_title(html)
    desc = _extract_meta_desc(html)
    url = self_url(rel_path)
    og_type = "article" if rel_path.startswith(("articles/", "wiki/", "crops/", "climate/", "benchmarks/")) else "website"

    html = re.sub(
        r'<meta\s+[^>]*property=["\']og:description["\'][^>]*content=["\']\s*["\'][^>]*>',
        f'<meta property="og:description" content="{desc}">',
        html,
        flags=re.I,
    )
    html = re.sub(
        r'<meta\s+[^>]*property=["\']og:image["\'][^>]*content=["\']\s*["\'][^>]*>',
        f'<meta property="og:image" content="{DEFAULT_OG_IMAGE}">',
        html,
        flags=re.I,
    )

    additions = []
    if not re.search(r'property=["\']og:type["\']', html, re.I):
        additions.append(f'    <meta property="og:type" content="{og_type}">')
    if not re.search(r'property=["\']og:title["\']', html, re.I):
        additions.append(f'    <meta property="og:title" content="{title}">')
    if not re.search(r'property=["\']og:description["\']', html, re.I):
        additions.append(f'    <meta property="og:description" content="{desc}">')
    if not re.search(r'property=["\']og:url["\']', html, re.I):
        additions.append(f'    <meta property="og:url" content="{url}">')
    if not re.search(r'property=["\']og:image["\']', html, re.I):
        additions.append(f'    <meta property="og:image" content="{DEFAULT_OG_IMAGE}">')
    if not re.search(r'name=["\']twitter:card["\']', html, re.I):
        additions.append('    <meta name="twitter:card" content="summary_large_image">')

    if additions:
        block = "\n" + "\n".join(additions) + "\n"
        html = re.sub(r"(</head>)", lambda m: block + m.group(1), html, count=1, flags=re.I)
    return html


def fix_img_alt(html):
    """Ensure every <img> tag has a non-empty alt attribute."""
    title = _extract_title(html).split("|")[0].strip() or "CEA Engineering Visual"
    html = re.sub(r'(<img\b[^>]*?)\balt=["\']\s*["\']', rf'\1alt="{title}"', html, flags=re.I)

    def _ensure_alt(match):
        tag = match.group(0)
        if re.search(r'\balt\s*=', tag, re.I):
            return tag
        return tag[:-1] + f' alt="{title}">'

    return re.sub(r"<img\b[^>]*>", _ensure_alt, html, flags=re.I)


def self_url(rel_path):
    is_index = os.path.basename(rel_path) == "index.html"
    return SITE + (rel_path[:-len("index.html")] if is_index else rel_path)


def fix_canonical(html, rel_path):
    if re.search(r'rel=["\']canonical["\']', html, re.I):
        return html
    tag = f'\n    <link rel="canonical" href="{self_url(rel_path)}" />'
    return re.sub(r"(</title>)", lambda m: m.group(1) + tag, html, count=1, flags=re.I)


def _url_key(url):
    """Form-insensitive identity: '/x', '/x.html', '/x/index.html' and '/x/' style variants compare equal."""
    url = re.sub(r"(?:/index)?\.html$", "", url)
    return url.rstrip("/")


def fix_canonical_self(html, rel_path):
    """Normalise a canonical that names this same page in another URL form (e.g. extensionless)."""
    match = re.search(r'<link[^>]*rel=["\']canonical["\'][^>]*>', html, re.I)
    href = re.search(r'href=["\']([^"\']+)', match.group(0)) if match else None
    target = self_url(rel_path)
    if not href or href.group(1) == target or _url_key(href.group(1)) != _url_key(target):
        return html
    return html.replace(f'"{href.group(1)}"', f'"{target}"')


SOCIAL_IMAGE_RE = re.compile(r'(<meta[^>]*(?:og|twitter):image"[^>]*>|<meta[^>]*content="https://inwoovation\.com/'
                             r'[^"]+"[^>]*(?:og|twitter):image"[^>]*>)')


def fix_social_image(html):
    """og:image/twitter:image pointing at a file that does not exist -> site-wide cover image."""
    def repair(tag_match):
        tag = tag_match.group(0)
        url = re.search(r'content="(https://inwoovation\.com/[^"]+)"', tag)
        if url and not os.path.isfile(os.path.join(PORTAL_DIR, url.group(1)[len(SITE):].split("?")[0])):
            return tag.replace(url.group(1), DEFAULT_OG_IMAGE)
        return tag
    return SOCIAL_IMAGE_RE.sub(repair, html)


def fix_home_schema(html, rel_path):
    """Homepage ResearchOrganization: logo pointed at a non-existent file; sameAs listed own dead host."""
    if rel_path != "index.html":
        return html
    html = html.replace('"logo": "https://inwoovation.com/cover.png"', '"logo": "https://inwoovation.com/og-cover.jpg"')
    return re.sub(r',\s*"sameAs":\s*\[[^\]]*\]', "", html, count=1)


def fix_embed_widgets(html, rel_path):
    """Raw iframe widgets in embed/ (except embed/index.html) and redirect stubs must be noindex and must not load adsbygoogle.js."""
    is_raw_embed = rel_path.startswith("embed/") and os.path.basename(rel_path) != "index.html"
    is_redirect = bool(re.search(r'http-equiv=["\']refresh', html, re.I))
    if not (is_raw_embed or is_redirect):
        return html
    html = re.sub(r'\s*<meta\s+name=["\']google-adsense-account["\'][^>]*>', "", html, flags=re.I)
    html = re.sub(r'\s*<script[^>]*adsbygoogle\.js[^>]*></script>', "", html, flags=re.I)
    if not re.search(r'name=["\']robots["\'][^>]*noindex', html, re.I):
        robots_val = "noindex, follow" if is_redirect else "noindex, nofollow"
        html = re.sub(r"(<head[^>]*>)", rf'\1\n  <meta name="robots" content="{robots_val}">', html, count=1, flags=re.I)
    return html


TRUST_FOOTER_BAR = """    <div class="inw-trust-links" style="margin-top:16px; padding-top:14px; border-top:1px solid rgba(148,163,184,0.16); display:flex; justify-content:center; align-items:center; flex-wrap:wrap; gap:16px; font-size:0.84rem; color:#94a3b8;">
      <a href="/" style="color:#94a3b8; text-decoration:none; font-weight:600;">Home</a>
      <a href="/about.html" style="color:#94a3b8; text-decoration:none; font-weight:600;">About Lab</a>
      <a href="/contact.html" style="color:#94a3b8; text-decoration:none; font-weight:600;">Contact</a>
      <a href="/privacy-policy.html" style="color:#94a3b8; text-decoration:none; font-weight:600;">Privacy Policy</a>
      <a href="/terms-of-service.html" style="color:#94a3b8; text-decoration:none; font-weight:600;">Terms of Service</a>
    </div>"""


def fix_trust_footer(html, rel_path):
    """Ensure every live content page contains crawlable links to About, Contact, Privacy Policy, and Terms of Service."""
    has_priv = bool(re.search(r'href=["\'][^"\']*?(?:privacy-policy\.html|privacy\.html|/privacy(?:["\'#?]|$))', html, re.I)) or ("privacy" in rel_path)
    has_terms = bool(re.search(r'href=["\'][^"\']*?(?:terms-of-service\.html|terms\.html|/terms(?:["\'#?]|$))', html, re.I)) or ("terms" in rel_path)
    has_about = bool(re.search(r'href=["\'][^"\']*?(?:about\.html|/about(?:["\'#?]|$))', html, re.I)) or ("about" in rel_path)
    has_contact = bool(re.search(r'href=["\'][^"\']*?(?:contact\.html|/contact(?:["\'#?]|$))', html, re.I)) or ("contact" in rel_path)
    if has_priv and has_terms and has_about and has_contact:
        return html
    if re.search(r"</footer>", html, re.I):
        return re.sub(r"(</footer>)", lambda m: TRUST_FOOTER_BAR + "\n  " + m.group(1), html, count=1, flags=re.I)
    if re.search(r"</body>", html, re.I):
        footer_wrap = f'\n  <footer style="max-width:1100px; margin:40px auto 24px; padding:0 20px; text-align:center;">\n{TRUST_FOOTER_BAR}\n  </footer>\n'
        return re.sub(r"(</body>)", lambda m: footer_wrap + m.group(1), html, count=1, flags=re.I)
    return html


def _smart_truncate(text, max_len, is_title=False):
    """Trim plain text cleanly at sentence/clause/word boundaries within max_len without splitting tokens."""
    t = re.sub(r"\s+", " ", text).strip()
    if len(t) <= max_len:
        return t

    if not is_title:
        for punct in (". ", "! ", "? ", "。", "．"):
            cut = t[: max_len + 1].rfind(punct)
            if cut >= 75:
                return t[: cut + 1].strip()

    has_cjk = bool(re.search(r"[\u3040-\u30ff\u4e00-\u9fff]", t))
    if not has_cjk or " " in t[:max_len]:
        # Break on major delimiters first for clean titles
        if is_title:
            for sep in (" | ", " — ", " – ", ": "):
                idx = t[: max_len + 1].rfind(sep)
                if idx >= 22:
                    candidate = t[:idx].strip(" ,;:-–—(&")
                    if len(candidate) <= max_len:
                        return candidate
        if not is_title:
            comma_cut = t[: max_len + 1].rfind(", ")
            if comma_cut >= 95:
                cand_clause = t[:comma_cut].strip(" ,;:-–—&/|(")
                if cand_clause.count("(") == cand_clause.count(")"):
                    return cand_clause.rstrip(".。") + "."
        slice_txt = t[:max_len]
        if " " in slice_txt:
            sp = slice_txt.rfind(" ")
            if sp >= int(max_len * 0.5):
                slice_txt = slice_txt[:sp]
        # Clean unbalanced parens and dangling stopwords/adjectives/punctuation
        if slice_txt.count("(") > slice_txt.count(")"):
            op = slice_txt.rfind("(")
            if op >= int(max_len * 0.45):
                slice_txt = slice_txt[:op]
        stop_tail = {
            "of", "in", "for", "and", "or", "the", "with", "via", "to", "a", "an", "on",
            "und", "für", "im", "bei", "mit", "des", "der", "die", "das",
            "agricultural", "hermetic", "commercial", "horticultural", "precision",
            "optimal", "thermal", "global", "solar", "dynamic", "closed", "open",
            "including", "featuring", "covering", "across", "automated",
        }
        parts = slice_txt.strip(" ,;:-–—&/|").split()
        while len(parts) > 2 and parts[-1].lower().strip(",;:-–—&") in stop_tail:
            parts.pop()
        res = " ".join(parts).strip(" ,;:-–—&/|(")
        if not res:
            res = t[:max_len].strip()
        return res if is_title else (res.rstrip(".。") + ".")

    # Pure CJK fallback without ASCII spaces
    limit = max_len if is_title else max_len - 1
    sub = t[:limit]
    for sep in ("。", "・", "：", "、", "）"):
        idx = sub.rfind(sep)
        if idx >= int(limit * 0.6):
            sub = sub[: idx + (1 if sep in ("。", "）") else 0)]
            break
    if sub.count("（") > sub.count("）"):
        op = sub.rfind("（")
        if op >= int(limit * 0.5):
            sub = sub[:op]
    sub = sub.rstrip(" ・：、")
    return sub if is_title else (sub if sub.endswith(("。", ".")) else sub + "。")


def _title_disambiguator(rel_path):
    m_art = re.search(r"article-(\d+)", rel_path)
    if rel_path.startswith("articles/de/") and m_art:
        return f"(DE #{m_art.group(1)})"
    if rel_path.startswith("articles/ja/") and m_art:
        return f"(JA #{m_art.group(1)})"
    if m_art:
        return f"(Vol. {m_art.group(1)})"
    sec = rel_path.split("/")[0] if "/" in rel_path else "Hub"
    tag_map = {"tools": "[Tool]", "crops": "[Crop]", "climate": "[Climate]", "wiki": "[Wiki]", "smartfarm": "[Sim]", "benchmarks": "[Bench]", "parts": "[Parts]"}
    return tag_map.get(sec, f"[{sec[:8].title()}]")


def fix_serp_title(html, rel_path, used_titles=None):
    """Keep every live <title> <= 65 visible chars and globally unique across Inwoovation Portal."""
    head_m = re.search(r"<head\b[^>]*>[\s\S]*?</head>", html, re.I)
    if not head_m:
        return html
    head = head_m.group(0)
    mt = re.search(r"<title\b[^>]*>(.*?)</title>", head, re.I | re.S)
    if not mt:
        return html
    raw_inner = mt.group(1)
    title = re.sub(r"\s+", " ", html_lib.unescape(raw_inner)).strip()
    key = title.lower()

    if len(title) <= 65 and (used_titles is None or key not in used_titles):
        if used_titles is not None:
            used_titles.add(key)
        return html

    brand = " | Inwoovation"
    core = title
    for suf, repl_brand in (
        (" | AgriAtlas CEA Engineering Wiki", " | Inwoovation Wiki"),
        (" | Inwoovation Engineering Lab", " | Inwoovation"),
        (" | Inwoovation Smart Farming", " | Inwoovation"),
        (" | Inwoovation Lab", " | Inwoovation"),
        (" — Inwoovation Lab", " | Inwoovation"),
        (" – Inwoovation Lab", " | Inwoovation"),
        (" | Inwoovation", " | Inwoovation"),
    ):
        if core.endswith(suf):
            core = core[: -len(suf)].strip()
            brand = repl_brand
            break

    if len(core) + len(brand) > 65:
        for pat, rep in (
            (r"\s*Microclimate,\s*VPD\s*&\s*DLI\s*Precision\s*Steering\s*Guide$", " CEA Steering Guide"),
            (r"\s*Greenhouse\s*Microclimate\s*&\s*CEA\s*Engineering\s*Almanac$", " Climate Guide"),
            (r"^Commercial\s+Greenhouse\s+", ""),
            (r"^Commercial\s+", ""),
            (r"^Industrial-Grade\s+", ""),
            (r"^Biophysical\s+Foundations\s+of\s+", ""),
            (r"^Precision\s+CEA\s+&\s+", ""),
            (r"^Comprehensive\s+Guide\s+to\s+", ""),
            (r"\s+in\s+Commercial\s+Greenhouses$", " in Greenhouses"),
            (r"\s+in\s+Precision\s+CEA$", ""),
            (r"\s+im\s+Gewächshaus$", " Gewächshaus"),
        ):
            core = re.sub(pat, rep, core, flags=re.I).strip()

    budget = 65 - len(brand)
    if len(core) > budget:
        core = _smart_truncate(core, budget, is_title=True)

    candidate = f"{core}{brand}"
    if used_titles is not None and candidate.lower() in used_titles:
        tag = _title_disambiguator(rel_path)
        n_suffix = 1
        base_tag = tag
        while candidate.lower() in used_titles:
            t_use = base_tag if n_suffix == 1 else f"{base_tag}-{n_suffix}"
            sub_budget = 65 - len(brand) - len(t_use) - 1
            sub_core = _smart_truncate(core, max(15, sub_budget), is_title=True)
            candidate = f"{sub_core} {t_use}{brand}"
            n_suffix += 1
        used_titles.add(candidate.lower())
    elif used_titles is not None:
        used_titles.add(candidate.lower())

    if candidate == title:
        return html
    escaped = html_lib.escape(candidate, quote=False)
    new_head = head[: mt.start()] + f"<title>{escaped}</title>" + head[mt.end() :]
    return html[: head_m.start()] + new_head + html[head_m.end() :]


def fix_serp_description(html, rel_path, used_descs=None):
    """Keep every live <meta name="description"> within 70..160 visible chars without splitting HTML quotes."""
    head_m = re.search(r"<head\b[^>]*>[\s\S]*?</head>", html, re.I)
    if not head_m:
        return html
    head = head_m.group(0)
    desc_m = None
    for tm in re.finditer(r"<meta\b[^>]*>", head, re.I):
        tag_str = tm.group(0)
        if re.search(r"""\bname\s*=\s*(["'])description\1""", tag_str, re.I):
            desc_m = tm
            break
    if not desc_m:
        return html

    tag_str = desc_m.group(0)
    cm = re.search(r"""\bcontent\s*=\s*(["'])(.*?)\1""", tag_str, re.I | re.S)
    if not cm:
        return html
    desc = re.sub(r"\s+", " ", html_lib.unescape(cm.group(2))).strip()
    key = desc.lower()

    if 70 <= len(desc) <= 160 and (used_descs is None or key not in used_descs):
        if used_descs is not None:
            used_descs.add(key)
        return html

    if len(desc) < 70:
        is_ja = rel_path.startswith("articles/ja/") or bool(re.search(r"[\u3040-\u30ff]", desc))
        is_de = rel_path.startswith("articles/de/") or "meister" in rel_path or bool(re.search(r"[äöüß]", desc.lower()))
        if is_ja:
            pad = " 施設園芸・植物工場の定量工学解説と無料計算シミュレーターを公開 (Inwoovation Lab)。"
        elif is_de:
            pad = " Quantitative Gewächshaus- und CEA-Ingenieuranalyse von Inwoovation Lab."
        else:
            pad = " Quantitative CEA physics model and interactive calculator by Inwoovation Lab."
        desc = (desc.rstrip(" .。") + ("" if is_ja else ".") + pad).strip()

    if len(desc) > 160:
        desc = _smart_truncate(desc, 158, is_title=False)

    if used_descs is not None and desc.lower() in used_descs:
        tag = _title_disambiguator(rel_path)
        n_idx = 1
        while desc.lower() in used_descs:
            t_use = f" {tag}" if n_idx == 1 else f" {tag}-{n_idx}"
            desc = _smart_truncate(desc, 158 - len(t_use), is_title=False) + t_use
            n_idx += 1
        used_descs.add(desc.lower())
    elif used_descs is not None:
        used_descs.add(desc.lower())

    escaped_val = html_lib.escape(desc, quote=True)
    new_tag = tag_str[: cm.start()] + f'content="{escaped_val}"' + tag_str[cm.end() :]
    if new_tag == tag_str:
        return html
    new_head = head[: desc_m.start()] + new_tag + head[desc_m.end() :]
    return html[: head_m.start()] + new_head + html[head_m.end() :]


def is_live(rel_path, html):
    if os.path.basename(rel_path) == "404.html":
        return False
    is_embed_widget = rel_path.startswith("embed/") and os.path.basename(rel_path) != "index.html"
    return not is_embed_widget and not re.search(r'http-equiv=["\']refresh', html, re.I)


def transform(rel_path, html, used_titles=None, used_descs=None):
    html = fix_dead_host(html)
    html = fix_head_meta_inequalities(html)
    html = fix_html_math_and_escapes(html)
    html = fix_embed_widgets(html, rel_path)
    if not is_live(rel_path, html):
        return html
    html = fix_claims(html)
    html = fix_reading_time(html)
    html = fix_ga4(html)
    html = fix_std_nav(html)
    html = fix_canonical_internal_links(html, rel_path)
    html = fix_adsense(html, rel_path)
    html = fix_defer_search_palette(html)
    html = fix_favicon(html)
    html = fix_meta_description(html)
    html = fix_serp_title(html, rel_path, used_titles=used_titles)
    html = fix_serp_description(html, rel_path, used_descs=used_descs)
    html = fix_canonical(html, rel_path)
    html = fix_canonical_self(html, rel_path)
    html = fix_opengraph(html, rel_path)
    html = fix_social_image(html)
    html = fix_img_alt(html)
    html = fix_trust_footer(html, rel_path)
    return fix_home_schema(html, rel_path)


def iter_targets():
    for root, dirs, files in os.walk(PORTAL_DIR):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for name in files:
            is_page = name.endswith(".html") and not name.startswith(("naver", "google", "_"))
            if is_page or name.endswith(".js"):
                path = os.path.join(root, name)
                yield path, os.path.relpath(path, PORTAL_DIR).replace("\\", "/")


def _extract_title_desc_keys(html_text):
    t_m = re.search(r"<title[^>]*>(.*?)</title>", html_text, re.I | re.S)
    d_m = re.search(
        r'<meta[^>]+name=["\']description["\'][^>]+content=["\']([^"\']*)["\']|'
        r'<meta[^>]+content=["\']([^"\']*)["\'][^>]+name=["\']description["\']',
        html_text,
        re.I | re.S,
    )
    t_val = html_lib.unescape(re.sub(r"\s+", " ", t_m.group(1)).strip()).lower() if t_m else ""
    d_raw = (d_m.group(1) or d_m.group(2)) if d_m else ""
    d_val = html_lib.unescape(re.sub(r"\s+", " ", d_raw).strip()).lower() if d_raw else ""
    return t_val, d_val


def run_all(dry_run=False, force=False):
    import json as _json
    from concurrent.futures import ThreadPoolExecutor

    hq_dir = os.path.dirname(os.path.dirname(PORTAL_DIR))
    cache_path = os.path.join(hq_dir, "Engine", "Data", "portal_integrity_clean_hashes.json")
    prev_cache = {}
    if not force and os.path.isfile(cache_path):
        try:
            with open(cache_path, "r", encoding="utf-8") as cfh:
                prev_cache = _json.load(cfh)
        except Exception:
            prev_cache = {}

    targets = sorted(iter_targets(), key=lambda item: item[1])

    def _stat_target(item):
        path, rel_path = item
        st = os.stat(path)
        return path, rel_path, f"{st.st_mtime_ns}:{st.st_size}"

    with ThreadPoolExecutor(max_workers=16) as pool:
        statted = list(pool.map(_stat_target, targets))

    used_titles = set()
    used_descs = set()
    to_process = []
    next_cache = {}
    skipped = 0

    for path, rel_path, sig in statted:
        cached = prev_cache.get(rel_path)
        if (
            not force
            and isinstance(cached, dict)
            and cached.get("sig") == sig
            and (not cached.get("title") or cached["title"] not in used_titles)
            and (not cached.get("desc") or cached["desc"] not in used_descs)
        ):
            if cached.get("title"):
                used_titles.add(cached["title"])
            if cached.get("desc"):
                used_descs.add(cached["desc"])
            next_cache[rel_path] = cached
            skipped += 1
        else:
            to_process.append((path, rel_path, sig))

    def _read_target(item):
        path, rel_path, sig = item
        with open(path, encoding="utf-8", newline="") as fh:
            return path, rel_path, sig, fh.read()

    loaded = []
    if to_process:
        with ThreadPoolExecutor(max_workers=16) as pool:
            loaded = list(pool.map(_read_target, to_process))

    changed = []
    for path, rel_path, sig, original in loaded:
        updated = (
            fix_dead_host(original)
            if rel_path.endswith(".js")
            else transform(rel_path, original, used_titles=used_titles, used_descs=used_descs)
        )
        final_text = original
        final_sig = sig
        if updated != original:
            changed.append(rel_path)
            if not dry_run:
                with open(path, "w", encoding="utf-8", newline="") as fh:
                    fh.write(updated)
                st_after = os.stat(path)
                final_sig = f"{st_after.st_mtime_ns}:{st_after.st_size}"
                final_text = updated
        t_key, d_key = ("", "") if rel_path.endswith(".js") else _extract_title_desc_keys(final_text)
        next_cache[rel_path] = {"sig": final_sig, "title": t_key, "desc": d_key}

    if not dry_run and next_cache != prev_cache:
        os.makedirs(os.path.dirname(cache_path), exist_ok=True)
        with open(cache_path, "w", encoding="utf-8", newline="\n") as cfh:
            _json.dump(dict(sorted(next_cache.items())), cfh, indent=1)

    print(
        f"{'[DRY-RUN] ' if dry_run else ''}Integrity fixes changed {len(changed)} file(s) "
        f"(cache skipped {skipped}/{len(statted)} unchanged)"
    )
    for rel_path in changed[:15]:
        print(f"  ~ {rel_path}")
    return changed


if __name__ == "__main__":
    run_all(dry_run="--dry-run" in sys.argv, force="--force" in sys.argv)
