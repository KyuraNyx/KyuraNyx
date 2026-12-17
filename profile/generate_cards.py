"""Generate animated contribution-square SVG profile cards (dark & light) and README.md for KyuraNyx."""

from __future__ import annotations

import html
import json
import os
import urllib.request
from pathlib import Path
from typing import Any, Dict, List, Tuple

from PIL import Image

ROOT_DIR = Path(__file__).resolve().parent.parent
PROFILE_DIR = ROOT_DIR / "profile"
CARDS_DIR = PROFILE_DIR / "cards"
ICONS_PATH = PROFILE_DIR / "icons.json"
AVATAR_PATH = PROFILE_DIR / "avatar.png"

THEMES = {
    "dark": {
        "bg": "#0B1120",
        "surface": "#111827",
        "border": "#1E293B",
        "text": "#F1F5F9",
        "muted": "#94A3B8",
        "accent": "#38BDF8",
        "accent_soft": "#0EA5E9",
        "squares": ["#132038", "#0C4A6E", "#0369A1", "#0EA5E9", "#38BDF8", "#7DD3FC"],
        "tag_bg": "#17253B",
        "tag_border": "#1E3A5F",
    },
    "light": {
        "bg": "#F8FAFC",
        "surface": "#FFFFFF",
        "border": "#CBD5E1",
        "text": "#0F172A",
        "muted": "#475569",
        "accent": "#0284C7",
        "accent_soft": "#0369A1",
        "squares": ["#E2E8F0", "#BAE6FD", "#7DD3FC", "#38BDF8", "#0284C7", "#0369A1"],
        "tag_bg": "#E0F2FE",
        "tag_border": "#BAE6FD",
    },
}

# 5x7 pixel font for HAYQAL
PIXEL_FONT: Dict[str, List[str]] = {
    "H": ["10001", "10001", "10001", "11111", "10001", "10001", "10001"],
    "A": ["01110", "10001", "10001", "11111", "10001", "10001", "10001"],
    "Y": ["10001", "10001", "01010", "00100", "00100", "00100", "00100"],
    "Q": ["01110", "10001", "10001", "10001", "10101", "10010", "01101"],
    "L": ["10000", "10000", "10000", "10000", "10000", "10000", "11111"],
}

FONT_FAMILY = "'JetBrains Mono', 'Fira Code', ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"
SANS_FAMILY = "'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"

COMMON_ANIM_STYLE = """
  .reveal { opacity: 1; }
  .sq { animation: sqWave 7s ease-in-out infinite; }
  @keyframes sqWave {
    0%, 100% { opacity: 1; }
    45% { opacity: 0.42; }
  }
  @media (prefers-reduced-motion: reduce) {
    .reveal, .sq { animation: none !important; opacity: 1 !important; }
  }
"""


def esc(val: Any) -> str:
    return html.escape(str(val), quote=True)


def fetch_github_stats() -> Dict[str, Any]:
    """Fetch public repo/language stats (and GraphQL stats when GITHUB_TOKEN is set)."""
    username = "KyuraNyx"
    token = os.getenv("GITHUB_TOKEN", "").strip()
    headers = {"User-Agent": "kyuranyx-profile-cards", "Accept": "application/vnd.github+json"}
    if token:
        headers["Authorization"] = f"Bearer {token}"

    user_data = {"public_repos": 19, "followers": 2}
    repos_data: List[Dict[str, Any]] = []
    try:
        req = urllib.request.Request(f"https://api.github.com/users/{username}", headers=headers)
        with urllib.request.urlopen(req, timeout=15) as r:
            user_data = json.loads(r.read().decode("utf-8"))
        req_r = urllib.request.Request(f"https://api.github.com/users/{username}/repos?per_page=100", headers=headers)
        with urllib.request.urlopen(req_r, timeout=15) as r:
            repos_data = json.loads(r.read().decode("utf-8"))
    except Exception:
        pass

    non_fork = [r for r in repos_data if not r.get("fork")] if repos_data else []
    lang_counts: Dict[str, int] = {}
    stars = 0
    for rp in non_fork:
        stars += int(rp.get("stargazers_count", 0))
        lang = rp.get("language") or "Docs/Config"
        lang_counts[lang] = lang_counts.get(lang, 0) + 1

    # Fallback/baseline counts if API failed
    if not non_fork:
        lang_counts = {"Python": 8, "Jupyter Notebook": 5, "C++": 2, "Shell": 1, "VHDL": 1, "HCL": 1, "Docs/Config": 1}

    total_repos = int(user_data.get("public_repos", len(non_fork) or 19))
    followers = int(user_data.get("followers", 2))

    # Optional GraphQL query when running in GitHub Actions with GITHUB_TOKEN
    commits_year = 73
    prs_total = 0
    issues_total = 0
    if token:
        gql_query = {
            "query": """
            query($login: String!) {
              user(login: $login) {
                contributionsCollection {
                  totalCommitContributions
                  totalPullRequestContributions
                  totalIssueContributions
                  restrictedContributionsCount
                }
                pullRequests { totalCount }
                issues { totalCount }
              }
            }
            """,
            "variables": {"login": username},
        }
        try:
            g_req = urllib.request.Request(
                "https://api.github.com/graphql",
                data=json.dumps(gql_query).encode("utf-8"),
                headers={
                    "User-Agent": "kyuranyx-profile-cards",
                    "Authorization": f"Bearer {token}",
                    "Content-Type": "application/json",
                },
            )
            with urllib.request.urlopen(g_req, timeout=15) as r:
                g_res = json.loads(r.read().decode("utf-8")).get("data", {}).get("user", {})
            cc = g_res.get("contributionsCollection", {})
            commits_year = int(cc.get("totalCommitContributions", 0)) + int(cc.get("restrictedContributionsCount", 0))
            prs_total = int(g_res.get("pullRequests", {}).get("totalCount", 0))
            issues_total = int(g_res.get("issues", {}).get("totalCount", 0))
        except Exception:
            pass

    ai_data_devops_repos = sum(
        1
        for r in non_fork
        if any(
            k in (r.get("name", "") + " " + (r.get("description") or "")).lower()
            for k in ["agent", "rag", "llm", "prompt", "meeting", "compliance", "eval", "datacenter", "k3s", "ids", "yolo", "cuda", "pid"]
        )
    ) or 12

    return {
        "public_repos": total_repos,
        "commits_year": commits_year,
        "ai_devops_repos": ai_data_devops_repos,
        "stars": stars,
        "followers": followers,
        "prs_total": prs_total,
        "issues_total": issues_total,
        "lang_counts": lang_counts,
    }


def _svg_wrap(w: int, h: int, body: str, extra_style: str = "") -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">\n'
        f"<style>{COMMON_ANIM_STYLE}{extra_style}</style>\n"
        f"{body}\n</svg>\n"
    )


def render_header(theme: Dict[str, Any]) -> str:
    w, h = 1280, 360
    parts: List[str] = [
        f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="18" fill="{theme["bg"]}" stroke="{theme["border"]}" stroke-width="2"/>'
    ]

    # Left: 34x34 pixel-square mosaic of avatar.png
    grid_n = 34
    cell = 8.4
    gap = 1.4
    step = cell
    ox, oy = 34, 38

    if AVATAR_PATH.exists():
        img = Image.open(AVATAR_PATH).convert("L").resize((grid_n, grid_n), Image.Resampling.BILINEAR)
        pixels = img.load()
        for r in range(grid_n):
            for c in range(grid_n):
                lum = pixels[c, r]
                # High-contrast B&W manga: bright areas glow in dark mode or invert cleanly in light mode
                norm = lum / 255.0
                if theme["bg"].startswith("#0"):
                    # Dark mode: bright ink -> brightest cyan, dark shadow -> empty/deep navy
                    idx = min(5, int(norm * 5.99))
                else:
                    # Light mode: dark lines -> deepest cobalt, paper -> soft slate
                    idx = min(5, int((1.0 - norm) * 5.99))
                fill = theme["squares"][idx]
                delay = round(((r + c) / (2 * grid_n)) * 1.4, 2)
                x = ox + c * step
                y = oy + r * step
                parts.append(
                    f'<rect class="sq" x="{x:.1f}" y="{y:.1f}" width="{cell - gap:.1f}" height="{cell - gap:.1f}" '
                    f'rx="1.8" fill="{fill}" style="animation-delay:{delay}s"/>'
                )

    # Right: 5x7 pixel font for HAYQAL inside a 39x9 decorative contribution backdrop
    word = "HAYQAL"
    px_x0, px_y0 = 376, 58
    sq_sz = 19
    sq_gap = 4
    sq_step = sq_sz + sq_gap
    cols_total = 38
    rows_total = 9

    # Build active pixel mask centered vertically (rows 1..7)
    active = set()
    cursor = 2
    for ch in word:
        glyph = PIXEL_FONT[ch]
        for gr in range(7):
            for gc in range(5):
                if glyph[gr][gc] == "1":
                    active.add((gr + 1, cursor + gc))
        cursor += 6

    for r in range(rows_total):
        for c in range(cols_total):
            x = px_x0 + c * sq_step
            y = px_y0 + r * sq_step
            if (r, c) in active:
                delay = round(0.15 + (c / cols_total) * 1.1, 2)
                parts.append(
                    f'<rect class="sq" x="{x}" y="{y}" width="{sq_sz}" height="{sq_sz}" rx="4" '
                    f'fill="{theme["accent"]}" style="animation-delay:{delay}s"/>'
                )
            else:
                parts.append(
                    f'<rect x="{x}" y="{y}" width="{sq_sz}" height="{sq_sz}" rx="4" fill="{theme["squares"][0]}"/>'
                )

    # Role subtitle & location
    parts.append(
        f'<text class="reveal" x="378" y="294" font-family="{SANS_FAMILY}" font-size="22" font-weight="600" '
        f'fill="{theme["text"]}" style="animation-delay:0.8s">'
        f'Computer Engineering @ FILKOM UB  •  AI Agents, DevOps &amp; Data Systems</text>'
    )
    parts.append(f'<circle class="reveal" cx="384" cy="324" r="5" fill="{theme["accent"]}" style="animation-delay:1.0s"/>')
    parts.append(
        f'<text class="reveal" x="398" y="330" font-family="{FONT_FAMILY}" font-size="16" '
        f'fill="{theme["muted"]}" style="animation-delay:1.0s">'
        f'Malang, Indonesia  •  @KyuraNyx  •  KRTI 2026 National 2nd Place  •  GPA 3.79</text>'
    )

    return _svg_wrap(w, h, "\n".join(parts))


def render_about(theme: Dict[str, Any]) -> str:
    w, h = 1280, 304
    commits = [
        ("a7f3e1d", "(HEAD -> main) ", "shipped 5 standalone AI Engineering repos: LangGraph, RAG, HITL, Eval & Prompt CI", "Dec 2026"),
        ("9c4b20e", "", "built 19-service Kafka/PySpark/Airflow Data Platform & 4-node HA K3s cluster on AWS", "Dec 2026"),
        ("5e81d4a", "", "appointed Software Sub-Division Mentor @ Atyabrama ROBOTIIK FILKOM UB", "Dec 2026"),
        ("3b29c7f", "", "guided Operating Systems Practicum @ Information-Centric Network (ICN) Lab, UB", "Aug-Dec 2026"),
        ("8d14f0c", "", "won 2nd Place National @ KRTI 2026 (AkashaNetra 3D LiDAR UAV, Technology Dev)", "Apr-Oct 2026"),
        ("1a07b92", "", "init: B.Eng. Computer Engineering @ Universitas Brawijaya (GPA 3.79 / 4.00)", "Aug 2024"),
    ]
    parts = [
        f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="18" fill="{theme["bg"]}" stroke="{theme["border"]}" stroke-width="2"/>',
        f'<circle cx="34" cy="34" r="6" fill="{theme["accent"]}"/>',
        f'<text x="52" y="40" font-family="{FONT_FAMILY}" font-size="18" font-weight="700" fill="{theme["text"]}">about</text>',
        f'<text x="122" y="40" font-family="{FONT_FAMILY}" font-size="16" fill="{theme["muted"]}">git log --graph --oneline</text>',
        f'<line x1="28" y1="58" x2="{w-28}" y2="58" stroke="{theme["border"]}" stroke-width="1"/>',
        f'<line class="reveal" x1="56" y1="86" x2="56" y2="270" stroke="{theme["accent"]}" stroke-width="2.5" style="animation-delay:0.2s"/>',
    ]

    for idx, (sha, tag, msg, dt) in enumerate(commits):
        y = 92 + idx * 35
        delay = round(0.25 + idx * 0.14, 2)
        parts.append(f'<circle class="reveal" cx="56" cy="{y-5}" r="5.5" fill="{theme["accent"]}" style="animation-delay:{delay}s"/>')
        parts.append(
            f'<text class="reveal" x="78" y="{y}" font-family="{FONT_FAMILY}" font-size="15.5" fill="{theme["muted"]}" style="animation-delay:{delay}s">{esc(sha)}</text>'
        )
        tag_svg = f'<tspan fill="{theme["accent"]}" font-weight="700">{esc(tag)}</tspan>' if tag else ""
        parts.append(
            f'<text class="reveal" x="158" y="{y}" font-family="{FONT_FAMILY}" font-size="15.5" fill="{theme["text"]}" style="animation-delay:{delay}s">'
            f'{tag_svg}{esc(msg)}</text>'
        )
        parts.append(
            f'<text class="reveal" x="{w-36}" y="{y}" text-anchor="end" font-family="{FONT_FAMILY}" font-size="14.5" fill="{theme["muted"]}" style="animation-delay:{delay}s">{esc(dt)}</text>'
        )

    return _svg_wrap(w, h, "\n".join(parts))


def render_stack(theme: Dict[str, Any], icons: Dict[str, Any]) -> str:
    w, h = 1280, 456
    rows = [
        ("AI AGENTS, EVAL & APIS", [
            ("python", "Python"), ("langgraph", "LangGraph"), ("langchain", "LangChain"), ("langsmith", "LangSmith"),
            ("fastapi", "FastAPI"), ("pydantic", "Pydantic"), ("gradio", "Gradio"), ("pytest", "pytest"),
        ]),
        ("ML, DATA & DATABASES", [
            ("pytorch", "PyTorch"), ("yolo", "YOLO"), ("scikitlearn", "scikit-learn"), ("pandas", "Pandas"),
            ("kafka", "Kafka"), ("pyspark", "PySpark"), ("airflow", "Airflow"), ("postgresql", "PostgreSQL"),
        ]),
        ("CLOUD, DEVOPS & EDGE", [
            ("docker", "Docker"), ("kubernetes", "K3s / K8s"), ("terraform", "Terraform"), ("ansible", "Ansible"),
            ("aws", "AWS"), ("linux", "Linux"), ("githubactions", "GH Actions"), ("esp32", "ESP32 / IoT"),
        ]),
    ]

    parts = [
        f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="18" fill="{theme["bg"]}" stroke="{theme["border"]}" stroke-width="2"/>',
        f'<circle cx="34" cy="34" r="6" fill="{theme["accent"]}"/>',
        f'<text x="52" y="40" font-family="{FONT_FAMILY}" font-size="18" font-weight="700" fill="{theme["text"]}">stack</text>',
        f'<text x="122" y="40" font-family="{FONT_FAMILY}" font-size="16" fill="{theme["muted"]}">ls ~/stack | wc -l</text>',
        f'<rect x="{w-74}" y="20" width="44" height="28" rx="7" fill="{theme["tag_bg"]}" stroke="{theme["tag_border"]}"/>',
        f'<text x="{w-52}" y="39" text-anchor="middle" font-family="{FONT_FAMILY}" font-size="15" font-weight="700" fill="{theme["accent"]}">24</text>',
        f'<line x1="28" y1="58" x2="{w-28}" y2="58" stroke="{theme["border"]}" stroke-width="1"/>',
    ]

    tile_w, tile_h = 136, 94
    gap = 18
    start_x = 34
    start_y = 84

    for r_idx, (cat_label, items) in enumerate(rows):
        cat_y = start_y + r_idx * 124
        parts.append(
            f'<text x="{start_x}" y="{cat_y}" font-family="{FONT_FAMILY}" font-size="12.5" font-weight="700" '
            f'letter-spacing="1.1" fill="{theme["accent"]}">{esc(cat_label)}</text>'
        )
        y = cat_y + 14
        for c_idx, (key, label) in enumerate(items):
            x = start_x + c_idx * (tile_w + gap)
            delay = round(0.1 + (r_idx * 8 + c_idx) * 0.045, 2)
            ic = icons[key]
            ic_color = f"#{ic['hex']}"
            if theme["bg"].startswith("#0") and ic["hex"].upper() in {"181717", "231F20", "111F68", "150458"}:
                ic_color = theme["text"]
            elif not theme["bg"].startswith("#0") and ic["hex"].upper() in {"7FC8FF", "FCC624"}:
                ic_color = "#0369A1"

            parts.append(f'<g class="reveal" style="animation-delay:{delay}s">')
            parts.append(
                f'  <rect x="{x}" y="{y}" width="{tile_w}" height="{tile_h}" rx="12" fill="{theme["surface"]}" stroke="{theme["border"]}" stroke-width="1.5"/>'
            )
            parts.append(
                f'  <g transform="translate({x + tile_w/2 - 18:.1f}, {y + 16}) scale(1.5)">'
                f'<path d="{ic["path"]}" fill="{ic_color}"/></g>'
            )
            parts.append(
                f'  <text x="{x + tile_w/2:.1f}" y="{y + 76}" text-anchor="middle" font-family="{FONT_FAMILY}" font-size="13.5" font-weight="600" fill="{theme["text"]}">{esc(label)}</text>'
            )
            parts.append("</g>")

    return _svg_wrap(w, h, "\n".join(parts))


def render_stats(theme: Dict[str, Any], stats: Dict[str, Any]) -> str:
    w, h = 630, 300
    metrics = [
        ("Repos", stats["public_repos"], 5),
        ("Contribs", stats["commits_year"], 6),
        ("AI/DevOps", stats["ai_devops_repos"], 4),
        ("PRs", stats["prs_total"], max(1, min(6, stats["prs_total"]))),
        ("Followers", stats["followers"], max(1, min(6, stats["followers"]))),
    ]
    # Scale block counts (1..7 blocks max) so each tower looks balanced
    max_val = max(v for _, v, _ in metrics) or 1
    parts = [
        f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="18" fill="{theme["bg"]}" stroke="{theme["border"]}" stroke-width="2"/>',
        f'<circle cx="32" cy="32" r="5.5" fill="{theme["accent"]}"/>',
        f'<text x="48" y="38" font-family="{FONT_FAMILY}" font-size="17" font-weight="700" fill="{theme["text"]}">stats</text>',
        f'<text x="114" y="38" font-family="{FONT_FAMILY}" font-size="14.5" fill="{theme["muted"]}">gh api /users/KyuraNyx</text>',
        f'<line x1="24" y1="54" x2="{w-24}" y2="54" stroke="{theme["border"]}" stroke-width="1"/>',
    ]

    start_x = 55
    base_y = 242
    blk_w, blk_h, blk_gap = 46, 17, 4

    import math
    for idx, (label, val, _) in enumerate(metrics):
        cx = start_x + idx * 118
        blocks = 1 if val <= 0 else max(2, min(7, round((math.log1p(val) / math.log1p(max_val)) * 7)))
        for b in range(blocks):
            y = base_y - (b + 1) * (blk_h + blk_gap)
            shade_idx = min(5, 1 + int((b / max(1, blocks - 1)) * 4)) if val > 0 else 0
            delay = round(0.15 + idx * 0.1 + b * 0.06, 2)
            parts.append(
                f'<rect class="sq" x="{cx}" y="{y}" width="{blk_w}" height="{blk_h}" rx="4" '
                f'fill="{theme["squares"][shade_idx]}" style="animation-delay:{delay}s"/>'
            )
        top_y = base_y - blocks * (blk_h + blk_gap) - 10
        parts.append(
            f'<text class="reveal" x="{cx + blk_w/2:.1f}" y="{top_y}" text-anchor="middle" font-family="{FONT_FAMILY}" '
            f'font-size="16" font-weight="700" fill="{theme["accent"]}" style="animation-delay:{0.4 + idx*0.08:.2f}s">{val}</text>'
        )
        parts.append(
            f'<text x="{cx + blk_w/2:.1f}" y="268" text-anchor="middle" font-family="{FONT_FAMILY}" font-size="13.5" fill="{theme["muted"]}">{esc(label)}</text>'
        )

    return _svg_wrap(w, h, "\n".join(parts))


def render_languages(theme: Dict[str, Any], stats: Dict[str, Any]) -> str:
    w, h = 630, 300
    lc: Dict[str, int] = stats["lang_counts"]
    total = sum(lc.values()) or 1

    # Group into clean top 5 slices summing to 100 squares
    py_n = lc.get("Python", 0)
    nb_n = lc.get("Jupyter Notebook", 0)
    cpp_n = lc.get("C++", 0)
    infra_n = lc.get("HCL", 0) + lc.get("Shell", 0) + lc.get("VHDL", 0)
    other_n = max(0, total - (py_n + nb_n + cpp_n + infra_n))

    slices_raw = [
        ("Python", py_n, theme["squares"][5]),
        ("Jupyter Notebook", nb_n, theme["squares"][3]),
        ("C++ / Embedded", cpp_n, theme["squares"][2]),
        ("HCL / Shell / VHDL", infra_n, "#10B981" if theme["bg"].startswith("#0") else "#059669"),
        ("Docs / Config", other_n, theme["squares"][1]),
    ]
    # Allocate exact 100 squares
    counts_100 = [round((v / total) * 100) for _, v, _ in slices_raw]
    diff = 100 - sum(counts_100)
    counts_100[0] += diff

    grid_colors: List[str] = []
    legend_rows: List[Tuple[str, int, str]] = []
    for (name, _, color), sq_cnt in zip(slices_raw, counts_100):
        if sq_cnt > 0:
            grid_colors.extend([color] * sq_cnt)
            legend_rows.append((name, sq_cnt, color))
    grid_colors = (grid_colors + [theme["squares"][0]] * 100)[:100]

    parts = [
        f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="18" fill="{theme["bg"]}" stroke="{theme["border"]}" stroke-width="2"/>',
        f'<circle cx="32" cy="32" r="5.5" fill="{theme["accent"]}"/>',
        f'<text x="48" y="38" font-family="{FONT_FAMILY}" font-size="17" font-weight="700" fill="{theme["text"]}">languages</text>',
        f'<text x="158" y="38" font-family="{FONT_FAMILY}" font-size="14.5" fill="{theme["muted"]}">10x10 across {total} repos</text>',
        f'<line x1="24" y1="54" x2="{w-24}" y2="54" stroke="{theme["border"]}" stroke-width="1"/>',
    ]

    gx0, gy0 = 36, 76
    cell, step = 16, 19.5
    for idx in range(100):
        r, c = divmod(idx, 10)
        x = gx0 + c * step
        y = gy0 + r * step
        delay = round(0.1 + idx * 0.012, 2)
        parts.append(
            f'<rect class="sq" x="{x:.1f}" y="{y:.1f}" width="{cell}" height="{cell}" rx="3.5" '
            f'fill="{grid_colors[idx]}" style="animation-delay:{delay}s"/>'
        )

    lx, ly0 = 268, 98
    for idx, (name, pct, color) in enumerate(legend_rows):
        ly = ly0 + idx * 36
        delay = round(0.3 + idx * 0.12, 2)
        parts.append(f'<rect class="reveal" x="{lx}" y="{ly-13}" width="16" height="16" rx="4" fill="{color}" style="animation-delay:{delay}s"/>')
        parts.append(
            f'<text class="reveal" x="{lx + 26}" y="{ly}" font-family="{FONT_FAMILY}" font-size="15" fill="{theme["text"]}" style="animation-delay:{delay}s">{esc(name)}</text>'
        )
        parts.append(
            f'<text class="reveal" x="{w-34}" y="{ly}" text-anchor="end" font-family="{FONT_FAMILY}" font-size="15" font-weight="700" fill="{theme["accent"]}" style="animation-delay:{delay}s">{pct}%</text>'
        )

    return _svg_wrap(w, h, "\n".join(parts))


def render_section_header(theme: Dict[str, Any], title: str, subtitle: str) -> str:
    w, h = 1280, 62
    parts = [
        f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="14" fill="{theme["bg"]}" stroke="{theme["border"]}" stroke-width="2"/>',
        f'<circle cx="34" cy="31" r="5.5" fill="{theme["accent"]}"/>',
        f'<text x="52" y="37" font-family="{FONT_FAMILY}" font-size="18" font-weight="700" fill="{theme["text"]}">{esc(title)}</text>',
        f'<text x="164" y="37" font-family="{FONT_FAMILY}" font-size="15.5" fill="{theme["muted"]}">{esc(subtitle)}</text>',
    ]
    return _svg_wrap(w, h, "\n".join(parts))


def render_project_card(
    theme: Dict[str, Any],
    name: str,
    desc: str,
    lang: str,
    lang_color: str,
    tags: List[str],
    idx: int,
) -> str:
    w, h = 630, 166
    delay = round(0.15 + idx * 0.1, 2)
    parts = [
        f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="16" fill="{theme["bg"]}" stroke="{theme["border"]}" stroke-width="2"/>',
        f'<rect class="sq" x="24" y="24" width="12" height="12" rx="3" fill="{theme["accent"]}" style="animation-delay:{delay}s"/>',
        f'<text class="reveal" x="46" y="36" font-family="{FONT_FAMILY}" font-size="18.5" font-weight="700" fill="{theme["text"]}" style="animation-delay:{delay}s">{esc(name)}</text>',
        f'<text class="reveal" x="24" y="76" font-family="{SANS_FAMILY}" font-size="15.5" fill="{theme["muted"]}" style="animation-delay:{delay+0.08:.2f}s">{esc(desc)}</text>',
        f'<circle cx="30" cy="130" r="6" fill="{lang_color}"/>',
        f'<text x="44" y="135" font-family="{FONT_FAMILY}" font-size="14" fill="{theme["muted"]}">{esc(lang)}</text>',
    ]
    tx = 220
    for tag in tags[:3]:
        tw = max(72, len(tag) * 10 + 24)
        parts.append(f'<rect x="{tx}" y="114" width="{tw}" height="28" rx="8" fill="{theme["tag_bg"]}" stroke="{theme["tag_border"]}"/>')
        parts.append(
            f'<text x="{tx + tw/2:.1f}" y="133" text-anchor="middle" font-family="{FONT_FAMILY}" font-size="13" font-weight="600" fill="{theme["accent"]}">{esc(tag)}</text>'
        )
        tx += tw + 10

    return _svg_wrap(w, h, "\n".join(parts))


def render_link_card(theme: Dict[str, Any], icons: Dict[str, Any], icon_key: str, label: str, sub: str) -> str:
    w, h = 305, 82
    ic = icons[icon_key]
    ic_color = theme["accent"] if ic["hex"].upper() in {"181717", "38BDF8"} else f"#{ic['hex']}"
    parts = [
        f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="14" fill="{theme["bg"]}" stroke="{theme["border"]}" stroke-width="2"/>',
        f'<rect x="18" y="18" width="46" height="46" rx="10" fill="{theme["surface"]}" stroke="{theme["border"]}"/>',
        f'<g transform="translate(29, 29) scale(1.0)">'
        + (
            f'<path d="{ic["path"]}" fill="none" stroke="{ic_color}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>'
            if icon_key == "drone"
            else f'<path d="{ic["path"]}" fill="{ic_color}"/>'
        )
        + "</g>",
        f'<text x="78" y="38" font-family="{FONT_FAMILY}" font-size="16" font-weight="700" fill="{theme["text"]}">{esc(label)}</text>',
        f'<text x="78" y="59" font-family="{FONT_FAMILY}" font-size="13" fill="{theme["muted"]}">{esc(sub)}</text>',
    ]
    return _svg_wrap(w, h, "\n".join(parts))


def render_footer(theme: Dict[str, Any]) -> str:
    w, h = 1280, 96
    parts = [
        f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="16" fill="{theme["bg"]}" stroke="{theme["border"]}" stroke-width="2"/>',
        f'<text x="32" y="40" font-family="{FONT_FAMILY}" font-size="16" fill="{theme["accent"]}">$</text>',
        f'<text x="50" y="40" font-family="{FONT_FAMILY}" font-size="16" font-weight="700" fill="{theme["text"]}">git push origin main</text>',
        f'<text class="reveal" x="{w-32}" y="40" text-anchor="end" font-family="{FONT_FAMILY}" font-size="15" fill="{theme["muted"]}" style="animation-delay:1.4s">Everything up-to-date  •  Built with squares</text>',
    ]
    sq_n = 48
    sq_w = 21
    gap = 4.4
    sx0 = 32
    sy0 = 56
    for i in range(sq_n):
        x = sx0 + i * (sq_w + gap)
        shade = theme["squares"][min(5, 1 + int((i / sq_n) * 4.9))]
        delay = round((i / sq_n) * 1.5, 2)
        parts.append(f'<rect x="{x:.1f}" y="{sy0}" width="{sq_w}" height="16" rx="3.5" fill="{theme["squares"][0]}"/>')
        parts.append(
            f'<rect class="sq" x="{x:.1f}" y="{sy0}" width="{sq_w}" height="16" rx="3.5" '
            f'fill="{shade}" style="animation-delay:{delay}s"/>'
        )
    return _svg_wrap(w, h, "\n".join(parts))


PROJECTS = [
    (
        "compliance-rag-hitl-agent",
        "Compliance Q&A RAG agent with SQLite HITL audit gate & FastAPI",
        "Python",
        "#3572A5",
        ["LangGraph", "RAG", "FastAPI"],
        "https://github.com/KyuraNyx/compliance-rag-hitl-agent",
    ),
    (
        "ai-agent-eval-benchmark",
        "20-scenario LangGraph agent benchmark & executed RCA notebook",
        "Jupyter Notebook",
        "#DA5B0B",
        ["LangGraph", "Benchmark", "RCA"],
        "https://github.com/KyuraNyx/ai-agent-eval-benchmark",
    ),
    (
        "llm-hitl-annotation-studio",
        "Gradio HITL trace review workbench & Cohen's Kappa report",
        "Python",
        "#3572A5",
        ["Gradio", "Pydantic", "Kappa"],
        "https://github.com/KyuraNyx/llm-hitl-annotation-studio",
    ),
    (
        "meeting-notes-to-crm-agent",
        "Transcript-to-CRM extractor with 429/5xx retries & idempotency",
        "Python",
        "#3572A5",
        ["LangGraph", "Resilience", "pytest"],
        "https://github.com/KyuraNyx/meeting-notes-to-crm-agent",
    ),
    (
        "prompt-regression-diff-runner",
        "Prompt versioning, A/B diff reports & pytest CI regression gate",
        "Python",
        "#3572A5",
        ["Prompt CI", "LangSmith", "Diff"],
        "https://github.com/KyuraNyx/prompt-regression-diff-runner",
    ),
    (
        "realtime-datacenter-data-platform",
        "19-service Kafka, PySpark, Airflow, PostgreSQL & Grafana platform",
        "Python",
        "#3572A5",
        ["Docker", "Kafka", "Airflow"],
        "https://github.com/KyuraNyx/realtime-datacenter-data-platform",
    ),
    (
        "k3s-ha-webserver-aws",
        "Zero-touch 4-node HA K3s cluster on AWS EC2 via Terraform & Ansible",
        "HCL",
        "#844FBA",
        ["Terraform", "K3s", "AWS"],
        "https://github.com/KyuraNyx/k3s-ha-webserver-aws",
    ),
    (
        "plant-pathology-yolo26-dsca",
        "YOLO26 + Dynamic Attention (DSCA), Grad-CAM XAI & Gradio app",
        "Jupyter Notebook",
        "#DA5B0B",
        ["PyTorch", "YOLO", "XAI"],
        "https://github.com/KyuraNyx/plant-pathology-yolo26-dsca",
    ),
]


def picture_tag(rel_name: str, alt: str, width: str) -> str:
    return (
        f'<picture>\n'
        f'  <source media="(prefers-color-scheme: dark)" srcset="./profile/cards/dark/{rel_name}">\n'
        f'  <source media="(prefers-color-scheme: light)" srcset="./profile/cards/light/{rel_name}">\n'
        f'  <img src="./profile/cards/dark/{rel_name}" width="{width}" alt="{esc(alt)}">\n'
        f'</picture>'
    )


def build_readme() -> str:
    lines = [
        '<div align="center">',
        "",
        picture_tag("header.svg", "Hayqal Husein Alhabsyi Header", "100%"),
        "",
        picture_tag("about.svg", "About Git Log", "100%"),
        "",
        picture_tag("stack.svg", "Tech Stack", "100%"),
        "",
        picture_tag("stats.svg", "GitHub Stats", "49%"),
        picture_tag("languages.svg", "Languages Grid", "49%"),
        "",
        picture_tag("projects_header.svg", "Featured Repositories", "100%"),
        "",
    ]

    for i in range(0, len(PROJECTS), 2):
        for p_idx in (i, i + 1):
            name, _, _, _, _, url = PROJECTS[p_idx]
            lines.append(f'<a href="{url}">')
            lines.append(picture_tag(f"proj_{p_idx + 1}.svg", name, "49%"))
            lines.append("</a>")
        lines.append("")

    links = [
        ("link_1.svg", "GitHub", "https://github.com/KyuraNyx"),
        ("link_2.svg", "LinkedIn", "https://www.linkedin.com/in/hayqal-husein-alhabsyi-68995a322/"),
        ("link_3.svg", "Email", "mailto:playfulcloud17@gmail.com"),
        ("link_4.svg", "ROBOTIIK UB", "https://github.com/Robotiik-Quadcopter-Team"),
    ]
    for rel, alt, url in links:
        lines.append(f'<a href="{url}">')
        lines.append(picture_tag(rel, alt, "24%"))
        lines.append("</a>")

    lines.extend(["", picture_tag("footer.svg", "git push origin main", "100%"), "", "</div>", ""])
    return "\n".join(lines)


def main() -> None:
    icons = json.loads(ICONS_PATH.read_text(encoding="utf-8"))
    stats = fetch_github_stats()

    for mode, theme in THEMES.items():
        out_dir = CARDS_DIR / mode
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "header.svg").write_text(render_header(theme), encoding="utf-8")
        (out_dir / "about.svg").write_text(render_about(theme), encoding="utf-8")
        (out_dir / "stack.svg").write_text(render_stack(theme, icons), encoding="utf-8")
        (out_dir / "stats.svg").write_text(render_stats(theme, stats), encoding="utf-8")
        (out_dir / "languages.svg").write_text(render_languages(theme, stats), encoding="utf-8")
        (out_dir / "projects_header.svg").write_text(
            render_section_header(theme, "projects", "featured repositories (8)"), encoding="utf-8"
        )
        for idx, (name, desc, lang, lcolor, tags, _) in enumerate(PROJECTS):
            (out_dir / f"proj_{idx + 1}.svg").write_text(
                render_project_card(theme, name, desc, lang, lcolor, tags, idx), encoding="utf-8"
            )
        (out_dir / "link_1.svg").write_text(render_link_card(theme, icons, "github", "GitHub", "@KyuraNyx"), encoding="utf-8")
        (out_dir / "link_2.svg").write_text(render_link_card(theme, icons, "linkedin", "LinkedIn", "Hayqal Husein A."), encoding="utf-8")
        (out_dir / "link_3.svg").write_text(render_link_card(theme, icons, "gmail", "Email", "playfulcloud17"), encoding="utf-8")
        (out_dir / "link_4.svg").write_text(render_link_card(theme, icons, "drone", "ROBOTIIK UB", "Atyabrama UAV"), encoding="utf-8")
        (out_dir / "footer.svg").write_text(render_footer(theme), encoding="utf-8")

    (ROOT_DIR / "README.md").write_text(build_readme(), encoding="utf-8")
    print("Generated dark + light cards and README.md successfully. Stats:", json.dumps(stats))


if __name__ == "__main__":
    main()
