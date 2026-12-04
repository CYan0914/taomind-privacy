import json, html, re
from pathlib import Path

chapters = {n: (v, i) for n, v, i in json.loads(Path("library/tao-te-ching/_chapters.json").read_text(encoding="utf-8"))}
titles = {}
for line in Path("tools/chapter-titles.txt").read_text(encoding="utf-8").splitlines():
    p = line.split(" ", 2)
    if p and p[0].isdigit():
        titles[int(p[0])] = (p[1], p[2] if len(p) > 2 else "")

# 七日读经手册：按处境选章，每天一章
PLAN = [
    (1,  "道理都懂，做不到"),
    (16, "焦虑停不下来"),
    (48, "越努力越累"),
    (8,  "总想争个对错"),
    (44, "想辞职又不敢"),
    (64, "一直拖延"),
    (81, "说了没人信"),
]

esc = lambda s: html.escape(s, quote=False)
rows = []
for day, (ch, pain) in enumerate(PLAN, 1):
    verse, intro = chapters[ch]
    zh, en = titles[ch]
    intro_clean = re.sub(r"<[^>]+>", "", intro).strip()
    rows.append(
        '<section class="day">'
        '<div class="dhead"><span class="dayno">第 %d 天</span><span class="pain">%s</span></div>'
        '<h2>道德经第%d章 · %s</h2>'
        '<p class="verse">%s</p>'
        '<p class="intro">%s</p>'
        '<div class="line"><span>今日一句</span>%s</div>'
        '</section>'
        % (day, esc(pain), ch, esc(zh), esc(verse), esc(intro_clean), esc(en))
    )

page = """<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="utf-8">
<title>TaoMind 七日读经手册</title>
<style>
@page { size: A4; margin: 20mm 18mm; }
body { font-family: -apple-system, "PingFang SC", "Microsoft YaHei", sans-serif; color:#2b2b26; line-height:1.85; }
.cover { text-align:center; padding: 60mm 0 0; page-break-after: always; }
.cover .yin { font-size:64px; }
.cover h1 { font-size:34px; margin:16px 0 8px; letter-spacing:.06em; }
.cover .sub { color:#6b6a63; font-size:15px; }
.cover .rule { width:60px; height:2px; background:#4a6b4a; margin:26px auto; }
.cover .meta { margin-top:40mm; color:#8a8175; font-size:12px; line-height:2; }
.day { page-break-inside: avoid; page-break-after: always; padding-top: 6mm; }
.dhead { display:flex; justify-content:space-between; align-items:baseline; border-bottom:1px solid #e2ded2; padding-bottom:6px; }
.dayno { font-size:12px; letter-spacing:.18em; color:#4a6b4a; }
.pain { font-size:12px; color:#8a8175; }
.day h2 { font-size:19px; margin:14px 0 10px; color:#2b2b26; }
.verse { font-family: Georgia, "Kaiti SC", serif; font-size:15px; line-height:2.1; background:#f5f2e9; border-left:3px solid #4a6b4a; padding:14px 16px; margin:0 0 14px; }
.intro { font-size:13.5px; color:#44403a; margin:0 0 14px; }
.line { font-size:12px; color:#6b6a63; border-top:1px dashed #e2ded2; padding-top:10px; }
.line span { display:inline-block; background:#4a6b4a; color:#fff; font-size:11px; padding:1px 8px; border-radius:3px; margin-right:8px; }
.end { page-break-before: always; padding-top:50mm; text-align:center; color:#6b6a63; font-size:13px; line-height:2.2; }
.end b { color:#2b2b26; font-size:16px; }
</style></head><body>
<div class="cover">
  <div class="yin">☯</div>
  <h1>七日读经手册</h1>
  <p class="sub">七天，七章，七个具体处境</p>
  <div class="rule"></div>
  <p class="sub">每天一章《道德经》原文 + 一句导读</p>
  <p class="meta">TaoMind 道心<br>www.taomindapp.com/library/tao-te-ching/</p>
</div>
__DAYS__
<div class="end">
  <p><b>七天到这里。</b></p>
  <p>读经不是为了读完，是为了下次卡住的时候，<br>脑子里能浮出那一句。</p>
  <p>完整精讲与每日修习在 TaoMind App。</p>
</div>
</body></html>
"""
page = page.replace("__DAYS__", "\n".join(rows))
out_html = Path("tools/_build/week7.html")
out_html.parent.mkdir(parents=True, exist_ok=True)
out_html.write_text(page, encoding="utf-8")
print("then render:")
print('  chrome --headless=new --print-to-pdf=library/tao-te-ching/assets/seven-day-guide.pdf --no-pdf-header-footer file:///' + str(out_html.resolve()))
print("html written", len(page))
