#!/usr/bin/env python3
from __future__ import annotations

import csv
import html
import random
import re
import sys
import time
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Iterable
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


ROOT = Path(__file__).resolve().parents[1]
STATUS_PATH = ROOT / "tracking" / "content_status.tsv"
POSTS_DIR = ROOT / "posts"

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/136.0.0.0 Safari/537.36"
    ),
    "Accept": (
        "text/html,application/xhtml+xml,application/xml;"
        "q=0.9,image/avif,image/webp,*/*;q=0.8"
    ),
    "Accept-Language": "en-AU,en;q=0.9",
    "Referer": "https://www.google.com/",
}

CONTENT_RE = re.compile(
    r'<div class="single-entry-content">(.*?)(<div class="wpProQuiz_content"|'
    r'<section id="comments"|<div id="comments"|</article>)',
    re.S,
)
TITLE_RE = re.compile(r'<h1 class="entry-title">(.*?)</h1>', re.S)
DATE_RE = re.compile(r'<span class="entry-date">(.*?)</span>', re.S)
AUDIO_RE = re.compile(r'<source[^>]+src="([^"]+)"', re.S)


@dataclass
class ExtractedPost:
    title: str
    date: str
    audio_url: str
    body: str


def now_utc() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()


def fetch_html(url: str, retries: int = 3) -> str:
    last_error: Exception | None = None
    for attempt in range(1, retries + 1):
        try:
            req = Request(url, headers=HEADERS)
            with urlopen(req, timeout=25) as response:
                return response.read().decode("utf-8", "ignore")
        except (HTTPError, URLError, TimeoutError) as exc:
            last_error = exc
            if attempt == retries:
                break
            time.sleep(1.5 * attempt)
    raise RuntimeError(f"fetch failed: {last_error}")


def strip_tags(text: str) -> str:
    text = re.sub(r"<script\b.*?</script>", "", text, flags=re.S | re.I)
    text = re.sub(r"<style\b.*?</style>", "", text, flags=re.S | re.I)
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    text = re.sub(r"<iframe\b.*?</iframe>", "", text, flags=re.S | re.I)
    text = re.sub(
        r'<div[^>]*class="[^"]*pdfprnt-buttons[^"]*"[^>]*>.*?</div>',
        "",
        text,
        flags=re.S | re.I,
    )
    text = re.sub(r"<audio\b.*?</audio>", "", text, flags=re.S | re.I)
    text = re.sub(
        r'<div[^>]*class="[^"]*wp-caption[^"]*"[^>]*>.*?</div>',
        "",
        text,
        flags=re.S | re.I,
    )
    text = re.sub(r"</li>", "\n", text, flags=re.I)
    text = re.sub(r"<li[^>]*>", "- ", text, flags=re.I)
    text = re.sub(r"</p>", "\n\n", text, flags=re.I)
    text = re.sub(r"<br\s*/?>", "\n", text, flags=re.I)
    text = re.sub(r"</ol>|</ul>", "\n", text, flags=re.I)
    text = re.sub(r"<[^>]+>", "", text)
    text = html.unescape(text)
    text = text.replace("\xa0", " ")
    lines = [line.rstrip() for line in text.splitlines()]
    text = "\n".join(lines)
    text = re.sub(r"\n{3,}", "\n\n", text)
    text = re.sub(r"[ \t]{2,}", " ", text)
    return text.strip()


def extract_post(html_text: str) -> ExtractedPost:
    title_match = TITLE_RE.search(html_text)
    if not title_match:
        raise RuntimeError("entry title not found")
    title = strip_tags(title_match.group(1))

    date_match = DATE_RE.search(html_text)
    date = strip_tags(date_match.group(1)) if date_match else ""

    audio_match = AUDIO_RE.search(html_text)
    audio_url = html.unescape(audio_match.group(1)) if audio_match else ""

    content_match = CONTENT_RE.search(html_text)
    if not content_match:
        raise RuntimeError("content block not found")

    body = strip_tags(content_match.group(1))
    hi_index = body.find("Hi,")
    if hi_index != -1:
        body = body[hi_index:].strip()

    if not body:
        raise RuntimeError("empty body after cleaning")

    return ExtractedPost(title=title, date=date, audio_url=audio_url, body=body)


def render_post(row: dict[str, str], post: ExtractedPost, fetched_at: str) -> str:
    parts = [
        f"# {post.title}",
        "",
        f"- ID: {row['id']}",
        f"- Source URL: {row['source_url']}",
    ]
    if post.date:
        parts.append(f"- Published Date: {post.date}")
    if post.audio_url:
        parts.append(f"- Audio URL: {post.audio_url}")
    parts.extend(
        [
            f"- Fetched At: {fetched_at}",
            "",
            "## Body",
            "",
            post.body,
            "",
        ]
    )
    return "\n".join(parts)


def load_rows(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def save_rows(path: Path, rows: Iterable[dict[str, str]]) -> None:
    rows = list(rows)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=rows[0].keys(), delimiter="\t")
        writer.writeheader()
        writer.writerows(rows)


def main() -> int:
    POSTS_DIR.mkdir(parents=True, exist_ok=True)
    rows = load_rows(STATUS_PATH)

    completed = 0
    failed = 0
    skipped = 0

    for row in rows:
        status = row.get("status", "").strip()
        output_rel = row.get("output_file", "").strip()
        output_path = ROOT / output_rel if output_rel else None

        if status == "completed" and output_path and output_path.exists():
            skipped += 1
            continue

        timestamp = now_utc()
        row["last_attempt_at"] = timestamp

        url = row.get("source_url", "").strip()
        if not url:
            row["status"] = "failed"
            row["stage"] = "missing_url"
            row["updated_at"] = timestamp
            row["notes"] = "Missing source_url"
            failed += 1
            continue

        try:
            html_text = fetch_html(url)
            post = extract_post(html_text)
            if not output_path:
                output_rel = f"posts/{row['id']}.md"
                row["output_file"] = output_rel
                output_path = ROOT / output_rel

            output_path.parent.mkdir(parents=True, exist_ok=True)
            output_path.write_text(
                render_post(row, post, fetched_at=timestamp),
                encoding="utf-8",
            )

            row["status"] = "completed"
            row["stage"] = "stored"
            row["updated_at"] = timestamp
            row["notes"] = ""
            completed += 1

            # Gentle pacing to reduce load on the source site.
            time.sleep(0.4 + random.random() * 0.4)
        except Exception as exc:  # noqa: BLE001
            row["status"] = "failed"
            row["stage"] = "fetch_or_parse_error"
            row["updated_at"] = timestamp
            row["notes"] = str(exc).replace("\t", " ")[:240]
            failed += 1

    save_rows(STATUS_PATH, rows)
    print(
        f"completed={completed} failed={failed} skipped={skipped} total={len(rows)}",
        file=sys.stdout,
    )
    return 0 if failed == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
