"""Höflicher Scraper für wiki.ubuntuusers.de (CC-BY-NC-SA-3.0 DE).

Verhaltensregeln (alle aktiv, nicht optional):
  * robots.txt wird beim Start gelesen und respektiert.
  * Rate-Limit: mindestens `request_delay_s` Sekunden zwischen Requests.
  * Eindeutiger User-Agent inkl. Kontakt-Adresse.
  * Beschränkung auf konfigurierte URL-Präfixe (Einstieg / Software /
    Hardware).
  * Resume-fähig: bereits geladene URLs (und Fehlversuche) liegen in
    `cache/state.json`; ein zweiter Lauf holt nur neue Seiten.
  * Pro Artikel eine Markdown-Datei: Titel als erste H1 (damit der
    MarkdownHeaderTextSplitter aus ingest.py die Sektion erfasst) und
    die Original-URL als sichtbare Fußnote am Ende — kein YAML-
    Frontmatter, damit ingest.py nicht angepasst werden muss.

Aufruf:
    python scrape.py                 # voller Lauf gemäß seeds.yaml
    python scrape.py --limit 20      # nur die ersten 20 Seiten (Test)
    python scrape.py --force         # bereits gespeicherte Seiten erneut laden
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import time
import urllib.robotparser
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urldefrag, urljoin, urlparse

import requests
import yaml
from bs4 import BeautifulSoup
from markdownify import markdownify as html_to_md


HERE = Path(__file__).resolve().parent
SEEDS_FILE = HERE / "seeds.yaml"
PAGES_DIR = HERE / "pages"
CACHE_DIR = HERE / "cache"
STATE_FILE = CACHE_DIR / "state.json"


@dataclass
class Config:
    base_url: str
    allowed_prefixes: list[str]
    seeds: list[str]
    max_depth: int
    max_pages: int
    request_delay_s: float
    user_agent: str
    skip_patterns: list[str]

    @classmethod
    def load(cls, path: Path) -> "Config":
        with open(path, "r", encoding="utf-8") as fh:
            raw = yaml.safe_load(fh) or {}
        return cls(
            base_url=str(raw["base_url"]).rstrip("/"),
            allowed_prefixes=list(raw.get("allowed_prefixes", [])),
            seeds=list(raw.get("seeds", [])),
            max_depth=int(raw.get("max_depth", 3)),
            max_pages=int(raw.get("max_pages", 500)),
            request_delay_s=float(raw.get("request_delay_s", 2.0)),
            user_agent=str(raw["user_agent"]),
            skip_patterns=list(raw.get("skip_patterns", [])),
        )


@dataclass
class State:
    fetched: dict[str, str] = field(default_factory=dict)
    failed: dict[str, str] = field(default_factory=dict)

    @classmethod
    def load(cls) -> "State":
        if not STATE_FILE.exists():
            return cls()
        data = json.loads(STATE_FILE.read_text(encoding="utf-8"))
        return cls(fetched=dict(data.get("fetched", {})), failed=dict(data.get("failed", {})))

    def save(self) -> None:
        CACHE_DIR.mkdir(parents=True, exist_ok=True)
        STATE_FILE.write_text(
            json.dumps({"fetched": self.fetched, "failed": self.failed}, indent=2, ensure_ascii=False),
            encoding="utf-8",
        )


def normalize_url(base_url: str, link: str) -> str | None:
    """Macht aus einem (relativen) Link eine absolute URL ohne Fragment."""
    if not link:
        return None
    abs_url = urljoin(base_url + "/", link)
    abs_url, _ = urldefrag(abs_url)
    parsed = urlparse(abs_url)
    if parsed.scheme not in {"http", "https"}:
        return None
    if parsed.netloc != urlparse(base_url).netloc:
        return None
    return abs_url


def in_scope(url: str, cfg: Config) -> bool:
    path = urlparse(url).path
    if any(pat in url for pat in cfg.skip_patterns):
        return False
    return any(path.startswith(pref) or path == pref.rstrip("/") for pref in cfg.allowed_prefixes)


def url_to_filename(url: str) -> str:
    """Stabiler, dateisystem-sicherer Pfad für eine URL — bleibt menschenlesbar."""
    path = urlparse(url).path.strip("/")
    if not path:
        path = "index"
    safe = re.sub(r"[^A-Za-z0-9._/-]", "_", path)
    if not safe.endswith(".md"):
        safe = safe.rstrip("/") + ".md"
    return safe


def extract_article(html: str) -> tuple[str, str] | None:
    """Holt Titel + bereinigten Artikel-HTML aus einer Wiki-Seite."""
    soup = BeautifulSoup(html, "html.parser")
    title_el = soup.find("h1")
    title = title_el.get_text(strip=True) if title_el else ""

    # Inyoka kapselt den Artikel typischerweise in <div class="article">.
    # Fallback: <main> oder das gesamte Body — jeweils ohne Navi.
    article = soup.find("div", class_="article") or soup.find("main") or soup.body
    if article is None:
        return None

    for sel in [
        "div.navigation", "div.toc", "div.tabbar", "div.metadata",
        "ul.breadcrumbs", "div.editsection", "span.editsection",
        "footer", "nav", "script", "style",
    ]:
        for el in article.select(sel):
            el.decompose()

    return title, str(article)


def discover_links(html: str, cfg: Config) -> list[str]:
    soup = BeautifulSoup(html, "html.parser")
    out: list[str] = []
    seen: set[str] = set()
    for a in soup.find_all("a", href=True):
        norm = normalize_url(cfg.base_url, a["href"])
        if not norm or norm in seen or not in_scope(norm, cfg):
            continue
        seen.add(norm)
        out.append(norm)
    return out


def write_page(url: str, title: str, body_md: str) -> Path:
    PAGES_DIR.mkdir(parents=True, exist_ok=True)
    rel = url_to_filename(url)
    dest = PAGES_DIR / rel
    dest.parent.mkdir(parents=True, exist_ok=True)
    today = datetime.now(timezone.utc).date().isoformat()

    body = body_md.strip()
    # Wenn markdownify schon eine H1 geliefert hat, diese behalten.
    if title and not body.startswith("# "):
        body = f"# {title}\n\n{body}"

    footer = f"\n\n---\nOriginalartikel: {url} (abgerufen am {today})\n"
    dest.write_text(body + footer, encoding="utf-8")
    return dest


def build_robots(cfg: Config) -> urllib.robotparser.RobotFileParser:
    rp = urllib.robotparser.RobotFileParser()
    rp.set_url(cfg.base_url + "/robots.txt")
    try:
        rp.read()
    except Exception as exc:  # noqa: BLE001
        print(f"[ABBRUCH] robots.txt konnte nicht geladen werden ({exc}).")
        sys.exit(2)
    return rp


def crawl(cfg: Config, state: State, *, limit: int | None, force: bool) -> int:
    # Höfliche Bots nennen eine echte Kontaktadresse — Platzhalter nicht durchlassen.
    if "DEINE-KONTAKTADRESSE" in cfg.user_agent:
        print("[ABBRUCH] Bitte in seeds.yaml `user_agent` mit eigener Kontaktadresse setzen.")
        sys.exit(2)
    robots = build_robots(cfg)
    session = requests.Session()
    session.headers.update({"User-Agent": cfg.user_agent, "Accept-Language": "de"})

    queue: list[tuple[str, int]] = []
    queued: set[str] = set()
    for seed in cfg.seeds:
        url = normalize_url(cfg.base_url, seed)
        if url and url not in queued:
            queue.append((url, 0))
            queued.add(url)

    fetched_now = 0
    last_request = 0.0
    interrupted = False

    try:
        while queue:
            if limit is not None and fetched_now >= limit:
                print(f"[STOP] --limit {limit} erreicht.")
                break
            if len(state.fetched) >= cfg.max_pages:
                print(f"[STOP] max_pages={cfg.max_pages} erreicht.")
                break

            url, depth = queue.pop(0)

            if not in_scope(url, cfg):
                continue
            if url in state.fetched and not force:
                continue
            if not robots.can_fetch(cfg.user_agent, url):
                state.failed[url] = "robots.txt: disallow"
                continue

            wait = (last_request + cfg.request_delay_s) - time.monotonic()
            if wait > 0:
                time.sleep(wait)

            try:
                resp = session.get(url, timeout=20)
            except requests.RequestException as exc:
                state.failed[url] = f"network: {exc}"
                print(f"[ERR ] {url}  ({exc})")
                last_request = time.monotonic()
                continue
            last_request = time.monotonic()

            if resp.status_code in (429, 503):
                # Höflich zurücktreten — lieber später erneut starten.
                print(f"[STOP] HTTP {resp.status_code} auf {url}. Bitte später erneut versuchen.")
                break
            if resp.status_code != 200:
                state.failed[url] = f"http {resp.status_code}"
                print(f"[SKIP] HTTP {resp.status_code}: {url}")
                continue

            extracted = extract_article(resp.text)
            if not extracted:
                state.failed[url] = "kein Artikel-Container gefunden"
                print(f"[SKIP] kein Artikel: {url}")
                continue
            title, article_html = extracted
            body_md = html_to_md(article_html, heading_style="ATX", strip=["a"]).strip()
            if len(body_md) < 200:
                state.failed[url] = "Artikel zu kurz"
                print(f"[SKIP] zu kurz: {url}")
                continue

            dest = write_page(url, title, body_md)
            state.fetched[url] = str(dest.relative_to(HERE))
            fetched_now += 1
            print(f"[OK  ] {url}  -> {dest.relative_to(HERE)}  ({len(body_md):,} Zeichen)")

            if depth < cfg.max_depth:
                for link in discover_links(resp.text, cfg):
                    if link not in queued and link not in state.fetched:
                        queue.append((link, depth + 1))
                        queued.add(link)

    except KeyboardInterrupt:
        interrupted = True
        print("\n[INT] Lauf abgebrochen — Zwischenstand wird gespeichert.")

    state.save()
    print()
    print("=== Scrape-Lauf beendet ===")
    print(f"  diese Session geladen: {fetched_now}")
    print(f"  insgesamt im Cache:    {len(state.fetched)}")
    print(f"  Fehlversuche:          {len(state.failed)}")
    print(f"  noch in der Queue:     {len(queue)}")
    print(f"  Ausgabe-Verzeichnis:   {PAGES_DIR}")
    return 1 if interrupted else 0


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description="Scraper für wiki.ubuntuusers.de")
    parser.add_argument("--limit", type=int, default=None, help="Nur N Seiten in diesem Lauf holen.")
    parser.add_argument("--force", action="store_true", help="Bereits geladene Seiten erneut holen.")
    args = parser.parse_args(argv[1:])

    if not SEEDS_FILE.exists():
        print(f"Fehlt: {SEEDS_FILE}")
        return 1
    cfg = Config.load(SEEDS_FILE)
    state = State.load()
    return crawl(cfg, state, limit=args.limit, force=args.force)


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
