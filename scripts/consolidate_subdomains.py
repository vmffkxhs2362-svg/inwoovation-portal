import os
import shutil
import glob
import re
from datetime import datetime

HQ_DIR = r"g:\Meine Ablage\Antigravity\Headquater"
PORTAL_DIR = os.path.join(HQ_DIR, r"Career\Inwoovation_Portal")
SMARTFARM_DIR = os.path.join(HQ_DIR, r"Career\Passive_Income_Hub")
WIKI_DIR = os.path.join(HQ_DIR, r"Career\AgTech_Wiki")
AGRIMASTER_DIR = os.path.join(HQ_DIR, r"Career\AgriMaster_Portal")

TODAY_ISO = datetime.now().strftime("%Y-%m-%d")

def make_redirect_html(dest_url):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="robots" content="noindex, follow">
  <meta name="google-site-verification" content="Y7d3dVoTQHBbG1GoKc4E_LUZb6YBmv491pv7G01mOk8">
  <meta name="google-site-verification" content="xHzmAhcxMgyf-hP2TujQwCGF3-7GrLBkLU9PoHShaps">
  <title>Redirecting to Inwoovation Lab...</title>
  <link rel="canonical" href="{dest_url}">
  <!-- Google tag (gtag.js) with Antigravity Bot & Self-Traffic Guard -->
  <script>
    (function() {{
      var ua = navigator.userAgent || '';
      var isBot = navigator.webdriver === true || /HeadlessChrome|PhantomJS|Lighthouse|PTST|bot|crawler|spider|slurp|ScrapingBee|AhrefsBot|SemrushBot|MJ12bot|DotBot|Bytespider|GPTBot|ClaudeBot|PerplexityBot|PetalBot|YandexBot|Baiduspider/i.test(ua);
      var isLocal = location.hostname === 'localhost' || location.hostname === '127.0.0.1' || location.protocol === 'file:';
      var isBotRes = (window.screen && ((screen.width === 1366 && screen.height === 1366) || (screen.width === 800 && screen.height === 600) || (screen.width === 1024 && screen.height === 1024) || screen.height >= 5000));
      if (isBot || isLocal || isBotRes) {{
        window['ga-disable-G-V4RYJBMEDE'] = true;
      }}
    }})();
  </script>
  <script async src="https://www.googletagmanager.com/gtag/js?id=G-V4RYJBMEDE"></script>
  <script>
    window.dataLayer = window.dataLayer || [];
    function gtag(){{dataLayer.push(arguments);}}
    gtag('js', new Date());
    gtag('config', 'G-V4RYJBMEDE', {{ 'send_page_view': true, 'anonymize_ip': true }});
  </script>
  <meta http-equiv="refresh" content="0; url={dest_url}">
  <script>window.location.replace("{dest_url}" + window.location.search + window.location.hash);</script>
</head>
<body style="background:#0b0f19;color:#f8fafc;font-family:sans-serif;display:flex;justify-content:center;align-items:center;height:100vh;margin:0;">
  <p>Redirecting to <a href="{dest_url}" style="color:#38bdf8;">{dest_url}</a>...</p>
</body>
</html>"""

def _write_if_changed(path, text):
    old = None
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8", errors="ignore") as fh:
            old = fh.read()
    if old != text:
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)
        return True
    return False

def ensure_legacy_301_redirectors():
    print("\n🔀 Verifying and enforcing 301 Meta-Refresh & Canonical Redirectors in legacy repos...")
    
    # 1. Smart Farm legacy redirects (never overwrite _template.html!)
    sf_html_files = [f for f in glob.glob(os.path.join(SMARTFARM_DIR, "*.html")) 
                     if not os.path.basename(f).startswith(("_", "old_", "naverbce", "google"))]
    sf_writes = 0
    for f in sf_html_files:
        filename = os.path.basename(f)
        if filename == "index.html":
            dest_url = "https://inwoovation.com/smartfarm/"
        elif filename == "privacy.html":
            dest_url = "https://inwoovation.com/privacy-policy.html"
        elif filename == "terms.html":
            dest_url = "https://inwoovation.com/terms-of-service.html"
        else:
            dest_url = f"https://inwoovation.com/smartfarm/{filename}"
        if _write_if_changed(f, make_redirect_html(dest_url)):
            sf_writes += 1
    print(f"  ✅ Verified {len(sf_html_files)} 301 redirects in Passive_Income_Hub ({sf_writes} updated)")

    sf_sitemap = os.path.join(SMARTFARM_DIR, "sitemap.xml")
    if os.path.exists(SMARTFARM_DIR):
        clean_redirect_sitemap = (
            '<?xml version="1.0" encoding="UTF-8"?>\n'
            f'<!-- Legacy smartfarm.inwoovation.com routes consolidated via 301/canonical redirect to https://inwoovation.com/sitemap.xml | Last verified: {TODAY_ISO} -->\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
            '</urlset>\n'
        )
        if _write_if_changed(sf_sitemap, clean_redirect_sitemap):
            print(f"  ✅ Synced clean redirect-free Passive_Income_Hub/sitemap.xml ({TODAY_ISO})")

    # 2. Wiki legacy redirects
    wiki_html_files = [f for f in glob.glob(os.path.join(WIKI_DIR, "*.html")) 
                       if not os.path.basename(f).startswith("_")]
    wiki_writes = 0
    for f in wiki_html_files:
        filename = os.path.basename(f)
        dest_url = "https://inwoovation.com/wiki/" if filename == "index.html" else f"https://inwoovation.com/wiki/{filename}"
        if _write_if_changed(f, make_redirect_html(dest_url)):
            wiki_writes += 1
    print(f"  ✅ Verified {len(wiki_html_files)} 301 redirects in AgTech_Wiki ({wiki_writes} updated)")

    if os.path.exists(WIKI_DIR):
        wiki_sitemap = os.path.join(WIKI_DIR, "sitemap.xml")
        clean_wiki_sitemap = (
            '<?xml version="1.0" encoding="UTF-8"?>\n'
            f'<!-- Legacy wiki.inwoovation.com routes consolidated via 301/canonical redirect to https://inwoovation.com/sitemap.xml | Last verified: {TODAY_ISO} -->\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
            '</urlset>\n'
        )
        if _write_if_changed(wiki_sitemap, clean_wiki_sitemap):
            print(f"  ✅ Synced clean empty AgTech_Wiki/sitemap.xml ({TODAY_ISO})")

    # 3. AgriMaster legacy redirects & Passive_Income_Hub sub-directory redirects
    am_writes = 0
    agrimaster_dests = {
        "index.html": "https://inwoovation.com/parts/",
        "report.html": "https://inwoovation.com/parts/",
        "privacy.html": "https://inwoovation.com/privacy-policy.html",
        "terms.html": "https://inwoovation.com/terms-of-service.html",
    }
    for item, dest_url in agrimaster_dests.items():
        f = os.path.join(AGRIMASTER_DIR, item)
        if os.path.exists(f):
            if _write_if_changed(f, make_redirect_html(dest_url)):
                am_writes += 1
    if os.path.exists(AGRIMASTER_DIR):
        am_sitemap = os.path.join(AGRIMASTER_DIR, "sitemap.xml")
        clean_am_sitemap = (
            '<?xml version="1.0" encoding="UTF-8"?>\n'
            f'<!-- Legacy agrimaster routes consolidated via 301/canonical redirect to https://inwoovation.com/sitemap.xml | Last verified: {TODAY_ISO} -->\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
            '</urlset>\n'
        )
        if _write_if_changed(am_sitemap, clean_am_sitemap):
            print(f"  ✅ Synced clean empty AgriMaster_Portal/sitemap.xml ({TODAY_ISO})")

    if os.path.exists(SMARTFARM_DIR):
        pih_subdir_dests = [
            (os.path.join(SMARTFARM_DIR, "Pollinator_Safety_Project", "index.html"), "https://inwoovation.com/smartfarm/"),
            (os.path.join(SMARTFARM_DIR, "Vertical_Farming_Project", "index.html"), "https://inwoovation.com/smartfarm/vertical_dli.html"),
            (os.path.join(SMARTFARM_DIR, "suite", "index.html"), "https://inwoovation.com/suite/"),
        ]
        src_pages_dir = os.path.join(SMARTFARM_DIR, "src_pages")
        if os.path.isdir(src_pages_dir):
            for fn in os.listdir(src_pages_dir):
                if fn.endswith(".html"):
                    dest = "https://inwoovation.com/smartfarm/" if fn == "index.html" else (
                        "https://inwoovation.com/terms-of-service.html" if fn == "terms.html" else f"https://inwoovation.com/smartfarm/{fn}"
                    )
                    pih_subdir_dests.append((os.path.join(src_pages_dir, fn), dest))
        for fp, dest_url in pih_subdir_dests:
            if os.path.exists(fp):
                if _write_if_changed(fp, make_redirect_html(dest_url)):
                    am_writes += 1

    # 4. Inwoovation_Portal duplicate legal pages -> canonical policy URLs (noindex redirect stubs)
    dup_policy_dests = {
        os.path.join(PORTAL_DIR, "privacy.html"): "https://inwoovation.com/privacy-policy.html",
        os.path.join(PORTAL_DIR, "terms.html"): "https://inwoovation.com/terms-of-service.html",
        os.path.join(PORTAL_DIR, "smartfarm", "privacy.html"): "https://inwoovation.com/privacy-policy.html",
        os.path.join(PORTAL_DIR, "smartfarm", "terms.html"): "https://inwoovation.com/terms-of-service.html",
        os.path.join(PORTAL_DIR, "smartfarm", "privacy-policy.html"): "https://inwoovation.com/privacy-policy.html",
        os.path.join(PORTAL_DIR, "smartfarm", "terms-of-service.html"): "https://inwoovation.com/terms-of-service.html",
        os.path.join(PORTAL_DIR, "smartfarm", "suite", "index.html"): "https://inwoovation.com/suite/",
        os.path.join(PORTAL_DIR, "parts", "privacy.html"): "https://inwoovation.com/privacy-policy.html",
        os.path.join(PORTAL_DIR, "parts", "terms.html"): "https://inwoovation.com/terms-of-service.html",
    }
    for fp, dest_url in dup_policy_dests.items():
        if os.path.exists(fp):
            if _write_if_changed(fp, make_redirect_html(dest_url)):
                am_writes += 1
    print(f"  ✅ Verified 301 redirects in AgriMaster_Portal & legacy sub-paths ({am_writes} updated)")

SITEMAP_SKIP_DIRS = {".git", "__pycache__", "node_modules", "scripts", "data",
                     "digital_assets", "css", "js"}
DATE_MODIFIED_RE = re.compile(r'"dateModified"\s*:\s*"(\d{4}-\d{2}-\d{2})')


def _is_publishable(rel_path, html):
    """A page belongs in the sitemap if it is real content, not a template/verification/redirect/raw-embed/noindex/404 stub."""
    rel_norm = rel_path.replace("\\", "/")
    name = os.path.basename(rel_norm)
    if name.startswith(("_", "old_", "naver", "google")) or name == "404.html":
        return False
    if rel_norm.startswith("embed/") and name != "index.html":
        return False
    if re.search(r'<meta[^>]+name=["\']robots["\'][^>]+noindex', html, re.I) or re.search(
        r'<meta[^>]+content=["\'][^"\']*noindex[^"\']*["\'][^>]+name=["\']robots["\']', html, re.I
    ):
        return False
    return not re.search(r'http-equiv=["\']refresh', html, re.I)


def collect_sitemap_entries(portal_dir=PORTAL_DIR):
    """Walk the portal and return sorted [(url, lastmod)] derived purely from files on disk."""
    from concurrent.futures import ThreadPoolExecutor
    candidates = []
    for root, dirs, files in os.walk(portal_dir):
        dirs[:] = [d for d in dirs if d not in SITEMAP_SKIP_DIRS]
        for name in files:
            if not name.endswith(".html"):
                continue
            path = os.path.join(root, name)
            rel_path = os.path.relpath(path, portal_dir).replace("\\", "/")
            candidates.append((path, rel_path, name))

    def _inspect(item):
        path, rel_path, name = item
        with open(path, "r", encoding="utf-8", errors="ignore") as fh:
            html = fh.read()
        if not _is_publishable(rel_path, html):
            return None
        url_path = rel_path[:-len("index.html")] if name == "index.html" else rel_path
        match = DATE_MODIFIED_RE.search(html)
        return (f"https://inwoovation.com/{url_path}", match.group(1) if match else TODAY_ISO)

    with ThreadPoolExecutor(max_workers=16) as pool:
        entries = [res for res in pool.map(_inspect, candidates) if res is not None]
    return sorted(entries)


def _priority_for(url):
    if url in ("https://inwoovation.com/", "https://inwoovation.com/grants/",
               "https://inwoovation.com/tools/venlocad-3d.html",
               "https://inwoovation.com/tools/global-agri-subsidy-grant-navigator.html"):
        return "1.0"
    if "/tools/" in url or "/grants/" in url:
        return "0.9"
    if any(k in url for k in ("/crops/", "/climate/", "/benchmarks/", "/articles/")):
        return "0.8"
    return "0.7"


def update_unified_sitemap():
    print("\n🗺️ Generating Unified Sitemap for inwoovation.com (filesystem-derived)...")
    sitemap_path = os.path.join(PORTAL_DIR, "sitemap.xml")
    entries = collect_sitemap_entries()
    xml = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for url, lastmod in entries:
        xml += ["  <url>", f"    <loc>{url}</loc>", f"    <lastmod>{lastmod}</lastmod>",
                "    <changefreq>weekly</changefreq>", f"    <priority>{_priority_for(url)}</priority>",
                "  </url>"]
    xml.append('</urlset>')
    wrote = _write_if_changed(sitemap_path, "\n".join(xml))
    status = "updated" if wrote else "unchanged"
    print(f"  ✅ Unified sitemap verified ({status}) with {len(entries)} URLs at {sitemap_path}")

if __name__ == "__main__":
    print("=" * 60)
    print("🌐 INWOOVATION SUBDOMAIN CONSOLIDATION ENGINE (SSOT: inwoovation.com)")
    print("=" * 60)
    
    update_unified_sitemap()
    
    ensure_legacy_301_redirectors()
    print("\n🎉 ALL SUBDOMAINS SECURE & SSOT MAINTAINED UNDER inwoovation.com!")
