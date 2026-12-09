import os
import shutil
import glob
import re
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from email.utils import format_datetime
from xml.sax.saxutils import escape as xml_escape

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

def _sync_redirect_pairs(pairs):
    """Write 301 redirect HTML files in parallel across DriveFS only when content differs."""
    if not pairs:
        return 0
    with ThreadPoolExecutor(max_workers=16) as pool:
        results = list(pool.map(lambda item: _write_if_changed(item[0], make_redirect_html(item[1])), pairs))
    return sum(1 for changed in results if changed)


def ensure_legacy_301_redirectors():
    print("\n🔀 Verifying and enforcing 301 Meta-Refresh & Canonical Redirectors in legacy repos...")
    
    # 1. Smart Farm legacy redirects (never overwrite _template.html!)
    sf_html_files = [f for f in glob.glob(os.path.join(SMARTFARM_DIR, "*.html")) 
                     if not os.path.basename(f).startswith(("_", "old_", "naverbce", "google"))]
    sf_pairs = []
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
        sf_pairs.append((f, dest_url))
    sf_writes = _sync_redirect_pairs(sf_pairs)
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
    wiki_pairs = [
        (f, "https://inwoovation.com/wiki/" if os.path.basename(f) == "index.html" else f"https://inwoovation.com/wiki/{os.path.basename(f)}")
        for f in wiki_html_files
    ]
    wiki_writes = _sync_redirect_pairs(wiki_pairs)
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
    am_pairs = []
    agrimaster_dests = {
        "index.html": "https://inwoovation.com/parts/",
        "report.html": "https://inwoovation.com/parts/",
        "privacy.html": "https://inwoovation.com/privacy-policy.html",
        "terms.html": "https://inwoovation.com/terms-of-service.html",
    }
    for item, dest_url in agrimaster_dests.items():
        f = os.path.join(AGRIMASTER_DIR, item)
        if os.path.exists(f):
            am_pairs.append((f, dest_url))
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
                am_pairs.append((fp, dest_url))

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
            am_pairs.append((fp, dest_url))
    am_writes = _sync_redirect_pairs(am_pairs)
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


def collect_sitemap_entries_with_meta(portal_dir=PORTAL_DIR):
    """Walk the portal ONCE in parallel and return sorted [(url, lastmod, rel_path, title, desc)]."""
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
        lastmod = match.group(1) if match else TODAY_ISO
        t_m = TITLE_RE.search(html)
        d_m = META_DESC_RE.search(html)
        title = re.sub(r"\s+", " ", t_m.group(1)).strip() if t_m else rel_path
        desc = re.sub(r"\s+", " ", (d_m.group(1) or d_m.group(2))).strip() if d_m else title
        return (f"https://inwoovation.com/{url_path}", lastmod, rel_path, title, desc)

    with ThreadPoolExecutor(max_workers=16) as pool:
        entries = [res for res in pool.map(_inspect, candidates) if res is not None]
    return sorted(entries)


def collect_sitemap_entries(portal_dir=PORTAL_DIR):
    """Walk the portal and return sorted [(url, lastmod)] derived purely from files on disk."""
    return [(url, lastmod) for url, lastmod, _, _, _ in collect_sitemap_entries_with_meta(portal_dir)]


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


TITLE_RE = re.compile(r"<title[^>]*>(.*?)</title>", re.I | re.S)
META_DESC_RE = re.compile(
    r'<meta[^>]+name=["\']description["\'][^>]+content=["\']([^"\']+)["\']|'
    r'<meta[^>]+content=["\']([^"\']+)["\'][^>]+name=["\']description["\']',
    re.I | re.S,
)
HANGUL_RE = re.compile(r"[가-힣]")


def _classify_sitemap_bucket(url):
    if "/grants/" in url:
        return "sitemap-grants.xml"
    if "/articles/" in url or "/handbooks/" in url:
        return "sitemap-articles.xml"
    if any(seg in url for seg in ("/climate/", "/crops/", "/benchmarks/", "/wiki/", "/smartfarm/", "/parts/", "/podcasts/")):
        return "sitemap-climate-crops.xml"
    return "sitemap-tools.xml"


def _render_urlset_xml(entries):
    xml = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
    ]
    for url, lastmod in entries:
        xml += [
            "  <url>",
            f"    <loc>{url}</loc>",
            f"    <lastmod>{lastmod}</lastmod>",
            "    <changefreq>weekly</changefreq>",
            f"    <priority>{_priority_for(url)}</priority>",
            "  </url>",
        ]
    xml.append("</urlset>")
    return "\n".join(xml) + "\n"


def update_section_sitemaps_and_rss(entries, portal_dir=PORTAL_DIR, meta_entries=None):
    """Emit section-sharded sitemaps, sitemap-index.xml, and a valid RSS 2.0 feed."""
    buckets = {
        "sitemap-tools.xml": [],
        "sitemap-grants.xml": [],
        "sitemap-articles.xml": [],
        "sitemap-climate-crops.xml": [],
    }
    for url, lastmod in entries:
        buckets[_classify_sitemap_bucket(url)].append((url, lastmod))

    index_lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
    ]
    shard_updates = 0
    for fname, shard_entries in buckets.items():
        if _write_if_changed(os.path.join(portal_dir, fname), _render_urlset_xml(shard_entries)):
            shard_updates += 1
        max_lastmod = max((lm for _, lm in shard_entries), default=TODAY_ISO)
        index_lines += [
            "  <sitemap>",
            f"    <loc>https://inwoovation.com/{fname}</loc>",
            f"    <lastmod>{max_lastmod}</lastmod>",
            "  </sitemap>",
        ]
    index_lines.append("</sitemapindex>")
    idx_wrote = _write_if_changed(
        os.path.join(portal_dir, "sitemap-index.xml"), "\n".join(index_lines) + "\n"
    )

    # Build RSS 2.0 feed of the 50 freshest English/multilingual guides, grants, and simulators
    rss_items = []
    if meta_entries is not None:
        rss_candidates = [
            (lastmod, url, rel_path, title, desc)
            for url, lastmod, rel_path, title, desc in meta_entries
            if any(rel_path.startswith(p) for p in ("grants/", "tools/", "articles/"))
            and not rel_path.endswith("/index.html")
        ]
        rss_candidates.sort(key=lambda item: (item[0], item[1]), reverse=True)
        for lastmod, url, rel_file, title, desc in rss_candidates:
            if len(rss_items) >= 50:
                break
            if HANGUL_RE.search(title) or HANGUL_RE.search(desc):
                continue
            try:
                dt = datetime.strptime(lastmod, "%Y-%m-%d").replace(hour=9, tzinfo=timezone.utc)
            except ValueError:
                dt = datetime.now(timezone.utc)
            cat = "Agricultural Subsidies" if rel_file.startswith("grants/") else (
                "CEA Calculators & Simulators" if rel_file.startswith("tools/") else "CEA Engineering Monographs"
            )
            rss_items.append(
                "    <item>\n"
                f"      <title>{xml_escape(title)}</title>\n"
                f"      <link>{xml_escape(url)}</link>\n"
                f"      <guid isPermaLink=\"true\">{xml_escape(url)}</guid>\n"
                f"      <category>{xml_escape(cat)}</category>\n"
                f"      <pubDate>{format_datetime(dt)}</pubDate>\n"
                f"      <description>{xml_escape(desc)}</description>\n"
                "    </item>"
            )
    else:
        rss_candidates = []
        for url, lastmod in entries:
            rel = url.replace("https://inwoovation.com/", "")
            rel_file = rel + "index.html" if (not rel or rel.endswith("/")) else rel
            if not any(rel_file.startswith(p) for p in ("grants/", "tools/", "articles/")):
                continue
            if rel_file.endswith("/index.html"):
                continue
            abs_path = os.path.join(portal_dir, rel_file.replace("/", os.sep))
            if not os.path.isfile(abs_path):
                continue
            rss_candidates.append((lastmod, url, abs_path, rel_file))

        rss_candidates.sort(key=lambda item: (item[0], item[1]), reverse=True)
        for lastmod, url, abs_path, rel_file in rss_candidates:
            if len(rss_items) >= 50:
                break
            with open(abs_path, "r", encoding="utf-8", errors="ignore") as fh:
                html = fh.read()
            t_m = TITLE_RE.search(html)
            d_m = META_DESC_RE.search(html)
            title = re.sub(r"\s+", " ", t_m.group(1)).strip() if t_m else rel_file
            desc = re.sub(r"\s+", " ", (d_m.group(1) or d_m.group(2))).strip() if d_m else title
            if HANGUL_RE.search(title) or HANGUL_RE.search(desc):
                continue
            try:
                dt = datetime.strptime(lastmod, "%Y-%m-%d").replace(hour=9, tzinfo=timezone.utc)
            except ValueError:
                dt = datetime.now(timezone.utc)
            cat = "Agricultural Subsidies" if rel_file.startswith("grants/") else (
                "CEA Calculators & Simulators" if rel_file.startswith("tools/") else "CEA Engineering Monographs"
            )
            rss_items.append(
                "    <item>\n"
                f"      <title>{xml_escape(title)}</title>\n"
                f"      <link>{xml_escape(url)}</link>\n"
                f"      <guid isPermaLink=\"true\">{xml_escape(url)}</guid>\n"
                f"      <category>{xml_escape(cat)}</category>\n"
                f"      <pubDate>{format_datetime(dt)}</pubDate>\n"
                f"      <description>{xml_escape(desc)}</description>\n"
                "    </item>"
            )

    latest_date = max((lm for _, lm in entries), default=TODAY_ISO)
    try:
        build_dt = datetime.strptime(latest_date, "%Y-%m-%d").replace(hour=12, tzinfo=timezone.utc)
    except ValueError:
        build_dt = datetime.now(timezone.utc)

    rss_xml = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">\n'
        "  <channel>\n"
        "    <title>Inwoovation Lab — CEA Biophysics, Greenhouse CAD &amp; Global Agri-Grants</title>\n"
        "    <link>https://inwoovation.com/</link>\n"
        '    <atom:link href="https://inwoovation.com/rss.xml" rel="self" type="application/rss+xml" />\n'
        "    <description>Latest open-access controlled environment agriculture calculators, 20-country agricultural grant walkthroughs, and engineering monographs from Inwoovation Lab.</description>\n"
        "    <language>en-us</language>\n"
        f"    <lastBuildDate>{format_datetime(build_dt)}</lastBuildDate>\n"
        + "\n".join(rss_items)
        + "\n  </channel>\n</rss>\n"
    )
    rss_wrote = _write_if_changed(os.path.join(portal_dir, "rss.xml"), rss_xml)
    print(
        f"  ✅ Section sitemaps ({len(buckets)} shards, {shard_updates} updated) + "
        f"sitemap-index.xml ({'updated' if idx_wrote else 'unchanged'}) + "
        f"rss.xml ({len(rss_items)} items, {'updated' if rss_wrote else 'unchanged'}) verified."
    )


def update_unified_sitemap():
    print("\n🗺️ Generating Unified Sitemap, Section Shards & RSS 2.0 Feed for inwoovation.com...")
    sitemap_path = os.path.join(PORTAL_DIR, "sitemap.xml")
    meta_entries = collect_sitemap_entries_with_meta()
    entries = [(url, lastmod) for url, lastmod, _, _, _ in meta_entries]
    wrote = _write_if_changed(sitemap_path, _render_urlset_xml(entries))
    status = "updated" if wrote else "unchanged"
    print(f"  ✅ Unified sitemap verified ({status}) with {len(entries)} URLs at {sitemap_path}")
    update_section_sitemaps_and_rss(entries, PORTAL_DIR, meta_entries=meta_entries)

if __name__ == "__main__":
    print("=" * 60)
    print("🌐 INWOOVATION SUBDOMAIN CONSOLIDATION ENGINE (SSOT: inwoovation.com)")
    print("=" * 60)
    
    update_unified_sitemap()
    
    ensure_legacy_301_redirectors()
    print("\n🎉 ALL SUBDOMAINS SECURE & SSOT MAINTAINED UNDER inwoovation.com!")
