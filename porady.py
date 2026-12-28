"""«Поради» — one page per question at /porady/<slug>/ plus the list at /porady/ (Ukrainian only).

Content: src/porady/articles.json (title, short answer, video, sources) and src/porady/<slug>.html
(the text). To add an article: add both, then run python3 build.py.
"""
import html
import json
import pathlib
import urllib.parse

CHANNEL = "https://t.me/+fgL3wTyvV3piZTE6"  # invite link «Сайт»: its joins show up in the channel's statistics
MONTHS = "січня лютого березня квітня травня червня липня серпня вересня жовтня листопада грудня".split()

CSS = """*{box-sizing:border-box}body{margin:0;font-family:Inter,'Segoe UI',Roboto,Arial,sans-serif;color:#3f3532;background:#fffaf8}
.w{max-width:820px;margin:0 auto;padding:20px 16px 40px}.w p,.w li{font-size:17px;line-height:1.65}.w a{color:#b04a35}
.crumbs{font-size:14px;color:#7a5a52;margin:0 0 12px}.w h1{color:#c1563f;font-size:32px;line-height:1.2;margin:0 0 12px}
.w h2{color:#c1563f;font-size:23px;line-height:1.3;margin:32px 0 10px}.w ul,.w ol{margin:0 0 14px;padding-left:24px}.w li{margin:6px 0}
.by{display:flex;align-items:center;gap:12px;margin:0 0 18px;font-size:15px;line-height:1.4;color:#6b5f5b}.by img{width:48px;height:48px;border-radius:50%;object-fit:cover;object-position:50% 20%}.by b{color:#3f3532}
.short{background:linear-gradient(135deg,#fff1ec,#ffe4dc);border-radius:18px;padding:18px 20px;margin:0 0 20px}.short b{color:#c1563f}.short p{margin:4px 0 0}
.vid{float:right;width:250px;margin:4px 0 16px 24px}.vid video{width:100%;aspect-ratio:9/16;border-radius:16px;background:#2b2523;display:block}.vid small{display:block;margin-top:6px;color:#7a5a52;font-size:13px;line-height:1.4}
.w table{border-collapse:collapse;width:100%;margin:0 0 16px;font-size:16px;line-height:1.5}.w th,.w td{text-align:left;padding:10px 12px;border-bottom:1px solid #f3d9d1;vertical-align:top}.w th{color:#c1563f;font-size:14px}
.tw{overflow-x:auto}.alert{background:#fff0ee;border:2px solid #f19c8a;border-radius:18px;padding:16px 20px;margin:22px 0;overflow:hidden}.alert h2{margin:0 0 8px;font-size:20px;color:#b33e2b}.alert p,.alert ul{margin-bottom:0}
.share{clear:both;margin:30px 0 0;padding:18px 20px;border-radius:18px;background:#fff;border:1px solid #f3d9d1}.share b{display:block;margin:0 0 10px;font-size:17px}
.share a,.share button,.ch a.go,.cb a{display:inline-flex;align-items:center;min-height:44px;margin:4px 6px 4px 0;padding:10px 16px;border:0;border-radius:12px;color:#fff!important;text-decoration:none;font:700 15px Inter,'Segoe UI',Roboto,Arial,sans-serif;cursor:pointer}
.ch{margin:16px 0 0;padding:20px;border-radius:18px;background:#eaf5fc}.ch b{font-size:19px;color:#1f5f80}.ch p{margin:6px 0 12px}.ch a.go{background:#25749b}
.cb{margin:16px 0 0;padding:20px;border-radius:18px;background:#fff1ec;text-align:center}.cb p{margin:0 0 10px;color:#c1563f;font-weight:700}
.src{margin-top:26px;font-size:14px;color:#6b5f5b}.src li{font-size:14px;line-height:1.5}.src p{font-size:14px}
.gr{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:14px;margin:14px 0}.gr a{display:block;background:#fff;border-radius:18px;overflow:hidden;text-decoration:none;color:#3f3532;box-shadow:0 3px 14px rgba(232,128,106,.14)}
.gr img{display:block;width:100%;height:auto;aspect-ratio:1200/630;object-fit:cover}.gr span{display:block;padding:12px 16px 16px;font-size:15px;line-height:1.5}.gr b{display:block;color:#c1563f;font-size:17px;line-height:1.3;margin:0 0 4px}
.w a:focus-visible,.w button:focus-visible{outline:3px solid #1d8a85;outline-offset:2px}
@media(max-width:640px){.w h1{font-size:26px}.vid{float:none;width:min(260px,100%);margin:0 auto 20px}.w{padding-bottom:120px}}"""


def load(root: pathlib.Path) -> list[dict]:
    return json.loads((root / "src/porady/articles.json").read_text("utf-8"))


def date_uk(iso: str) -> str:
    y, m, d = map(int, iso.split("-"))
    return f"{d} {MONTHS[m - 1]} {y}"


def channel_box() -> str:
    return (
        '<div class="ch"><b>📢 Telegram-канал «Вагітність з доктором Петренком»</b>'
        "<p>Коротка доказова порада щодня. Підпишіться, щоб не шукати відповіді вночі в інтернеті.</p>"
        f'<a class="go" href="{CHANNEL}" target="_blank" rel="noopener">Підписатися в Telegram</a></div>'
    )


def share_box(url: str, title: str) -> str:
    q = urllib.parse.quote
    text = q(f"{title} {url}")
    return (
        '<div class="share"><b>💛 Знаєте, кому це зараз потрібно? Надішліть</b>'
        f'<a style="background:#25749b" href="https://t.me/share/url?url={q(url, safe="")}&amp;text={q(title)}" target="_blank" rel="noopener">Telegram</a>'
        f'<a style="background:#6d4fc2" href="viber://forward?text={text}">Viber</a>'
        f'<a style="background:#1b7d46" href="https://wa.me/?text={text}" target="_blank" rel="noopener">WhatsApp</a>'
        '<button type="button" style="background:#6b5f5b" onclick="var b=this;navigator.clipboard.writeText('
        "location.href).then(function(){b.textContent='Скопійовано'})\">Копіювати посилання</button></div>"
    )


BOOK = (
    '<div class="cb"><p>Потрібна консультація особисто?</p>'
    '<a style="background:#b04a35" href="tel:+380667772772" onclick="return !(window.drBook&amp;&amp;drBook())">📅 Записатися онлайн</a>'
    '<a style="background:#c1563f" href="tel:+380667772772">📞 +380 66 777 27 72</a>'
    '<a style="background:#25749b" href="https://t.me/+380667772772" target="_blank" rel="noopener">Telegram</a>'
    '<a style="background:#1b7d46" href="https://wa.me/380667772772" target="_blank" rel="noopener">WhatsApp</a></div>'
)


def cards(items: list[dict]) -> str:
    return '<div class="gr">' + "".join(
        f'<a href="/porady/{a["slug"]}/"><img src="/images/porady/{a["slug"]}.jpg" alt="" loading="lazy" width="1200" height="630">'
        f'<span><b>{html.escape(a["h1"])}</b>{html.escape(a["card"])}</span></a>'
        for a in items
    ) + "</div>"


def article_body(a: dict, text: str, everything: list[dict], site: str) -> str:
    url = f"{site}/porady/{a['slug']}/"
    video = ""
    if a["video"]:
        video = (
            f'<figure class="vid"><video controls playsinline preload="none" poster="/images/porady/{a["slug"]}-video.jpg" '
            f'src="/images/tg/shorts/{a["video"]}" aria-label="Відео: {html.escape(a["h1"])}"></video>'
            '<small>Фрагмент інтерв\'ю каналу «Баланс Білого». <a href="https://www.youtube.com/watch?v=i4dM8tcsWOo" target="_blank" rel="noopener">Дивитися повністю</a></small></figure>'
        )
    i = everything.index(a)
    more = [everything[(i + k) % len(everything)] for k in (1, 2, 3)]
    sources = "".join(f'<li><a href="{html.escape(u)}" target="_blank" rel="noopener">{html.escape(n)}</a></li>' for n, u in a["sources"])
    text = text.replace("<table>", '<div class="tw"><table>').replace("</table>", "</table></div>")
    return (
        f'<style>{CSS}</style><div class="w"><p class="crumbs"><a href="/">Головна</a> › <a href="/porady/">Поради</a></p>'
        f"<h1>{html.escape(a['h1'])}</h1>"
        '<div class="by"><img src="/images/728a5c98c9ed.jpg" alt="" width="48" height="48"><span><b>Євген Петренко</b>, акушер-гінеколог, PhD, '
        f"25 років в акушерстві<br>Оновлено {date_uk(a['updated'])}</span></div>"
        f'<div class="short"><b>Коротко</b><p>{html.escape(a["short"])}</p></div>{video}{text}'
        f"{share_box(url, a['h1'])}{channel_box()}{BOOK}"
        f'<div class="src"><b>Джерела</b><ul>{sources}</ul><p>Ця інформація загальна і не замінює консультацію лікаря.</p></div>'
        f"<h2>Читайте також</h2>{cards(more)}</div>"
    )


def hub_body(everything: list[dict]) -> str:
    return (
        f'<style>{CSS}.w{{max-width:1000px}}</style><div class="w"><p class="crumbs"><a href="/">Головна</a></p><h1>Поради лікаря</h1>'
        "<p>Відповіді на запитання, які я чую на консультаціях найчастіше: коротко, з цифрами і джерелами.</p>"
        f"{cards(everything)}{channel_box()}"
        '<div class="ch" style="background:#fff1ec"><b style="color:#c1563f">Не знайшли своєї теми?</b>'
        '<p>Поставте запитання анонімно. Найчастіші стануть новими порадами.</p>'
        '<a class="go" style="background:#b04a35" href="/питання-і-відповіді/">Поставити запитання</a></div></div>'
    )


def promo(everything: list[dict]) -> str:
    """Block for the patient pages: links to the articles, then the channel."""
    links = "".join(
        f'<a href="/porady/{a["slug"]}/" style="display:block;padding:11px 14px;border-radius:12px;background:#fff;color:#b04a35;'
        f'text-decoration:none;font-weight:700;font-size:15.5px;line-height:1.35">{a["icon"]} {html.escape(a["h1"])}</a>'
        for a in everything
    )
    return (
        '<div style="margin:26px 0 0;padding:20px;border-radius:18px;background:#fff1ec">'
        '<b style="display:block;margin:0 0 12px;font-size:20px;color:#c1563f">💡 Поради лікаря: докладно про головне</b>'
        f'<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:8px">{links}</div></div>'
    )


def channel_strip() -> str:
    return (
        '<div style="margin:16px 0;padding:20px;border-radius:18px;background:#eaf5fc">'
        '<b style="display:block;font-size:19px;color:#1f5f80">📢 Telegram-канал «Вагітність з доктором Петренком»</b>'
        '<p style="margin:6px 0 12px">Коротка доказова порада щодня. Підпишіться, щоб нічого не пропустити.</p>'
        f'<a href="{CHANNEL}" target="_blank" rel="noopener" style="display:inline-block;background:#25749b;color:#fff;'
        'text-decoration:none;font-weight:700;padding:12px 20px;border-radius:12px">Підписатися в Telegram</a></div>'
    )


def json_ld(a: dict, site: str) -> list[dict]:
    url = f"{site}/porady/{a['slug']}/"
    who = {"@id": site + "/#doctor"}
    out = [
        {"@type": "Article", "@id": url + "#article", "headline": a["h1"], "description": a["desc"], "inLanguage": "uk",
         "image": f"{site}/images/porady/{a['slug']}.jpg", "datePublished": a["published"], "dateModified": a["updated"],
         "author": who, "publisher": who, "mainEntityOfPage": url, "citation": [u for _, u in a["sources"]]},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Поради", "item": site + "/porady/"},
            {"@type": "ListItem", "position": 2, "name": a["h1"], "item": url}]},
    ]
    if a["video"]:
        out.append({"@type": "VideoObject", "name": a["h1"], "description": a["short"], "inLanguage": "uk",
                    "thumbnailUrl": f"{site}/images/porady/{a['slug']}-video.jpg", "uploadDate": a["published"] + "T12:00:00+02:00",
                    "duration": a["dur"], "contentUrl": f"{site}/images/tg/shorts/{a['video']}"})
    return out
