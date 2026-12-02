"""Render the project's three matching teaching cards (standalone HTML + A4 PNG)."""
from pathlib import Path
from html import escape
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "png"
HTML = ROOT / "html"
W, H = 1240, 1754
S = 2
P = {
    "paper": "#FFF9F1", "ink": "#403B4B", "muted": "#6F6876",
    "coral": "#E58B83", "peach": "#F8E3DC", "blue": "#DFEAF4",
    "lilac": "#EEE7F3", "mint": "#E1EFE8", "yellow": "#F4E6A9",
    "line": "#C9C1CE", "white": "#FFFEFB", "hair": "#63514D",
}
FONT = Path(r"C:\Windows\Fonts\msjh.ttc")
FONT_B = Path(r"C:\Windows\Fonts\msjhbd.ttc")

CARDS = [
    {
        "stem": "生成式AI為什麼會一本正經地答錯",
        "topic": "AI 素養｜一個概念", "title": "生成式 AI 為什麼會一本正經地答錯？",
        "lead": "它會生成聽起來合理的文字，卻不會自動逐句查證。",
        "core": "語句流暢，不代表內容已經核實。",
        "flow_title": "回答如何生成？",
        "flow": [("01 學習", "從文字中學模式"), ("02 預測", "接出可能的文字"), ("03 生成", "流暢但仍可能有誤")],
        "points_title": "三個容易忽略的地方",
        "points": [("生成 ≠ 查證", "模型依文字模式接續內容，不會自動逐句核對事實。"),
                   ("不確定時會猜", "資訊不足或問題含糊時，可能補出看似完整的答案。"),
                   ("語氣不是證據", "肯定、詳盡的說法，也可能混有錯誤細節。")],
        "takeaway": "重要資訊，回到來源核對。", "checks": ["查看原始資料與關鍵事實", "打開引用，核對來源是否支持內容", "請 AI 說明不確定處，再自行查證"],
        "source_short": "NIST AI 600-1（2024）；Kalai 等，Why Language Models Hallucinate（2025）",
        "source_urls": [("NIST AI 600-1", "https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf"), ("Why Language Models Hallucinate", "https://openai.com/index/why-language-models-hallucinate/")],
        "motif": "ai",
    },
    {
        "stem": "QR Code破損後為什麼還能讀取",
        "topic": "數位生活｜一個概念", "title": "QR Code 破損後，為什麼還能讀取？",
        "lead": "圖案缺了一小角，有時仍能掃描，靠的是內建的錯誤更正資料。",
        "core": "部分資訊受損時，QR Code 可用備援資料嘗試還原內容。",
        "flow_title": "錯誤更正怎麼幫忙？",
        "flow": [("01 編碼", "原始資料＋更正碼"), ("02 掃描", "讀取可辨識圖案"), ("03 還原", "修正部分錯誤")],
        "points_title": "三個重要觀念",
        "points": [("內含備援資料", "Reed–Solomon 錯誤更正碼，能協助修正部分資料錯誤。"),
                   ("復原能力有限", "污損太多、圖案模糊或變形時，仍可能讀取失敗。"),
                   ("百分比不是面積", "復原率指整體碼字，不代表能遮住同等比例的圖案。")],
        "takeaway": "保留清晰圖案與周圍留白。", "checks": ["破損有限時，掃描器可能修正資料", "錯誤更正等級越高，備援資料也越多", "別遮住定位圖案，避免模糊或變形"],
        "source_short": "DENSO WAVE：Error Correction Feature；Reading Troubles",
        "source_urls": [("Error Correction Feature", "https://www.qrcode.com/en/about/error_correction.html"), ("Reading Troubles", "https://www.qrcode.com/en/howto/trouble.html")],
        "motif": "qr",
    },
    {
        "stem": "肥皂如何帶走油污",
        "topic": "生活科學｜一個概念", "title": "肥皂如何把油污帶走？",
        "lead": "肥皂分子一端親水、一端親油，讓油污能分散在水中。",
        "core": "親油端抓住油污，親水端朝向水，幫忙把油滴帶走。",
        "flow_title": "油污怎麼被帶走？",
        "flow": [("01 接觸", "親油端靠近油污"), ("02 包圍", "親水端朝向水"), ("03 沖洗", "油滴分散後帶走")],
        "points_title": "分子兩端各有任務",
        "points": [("親油端", "疏水的一端容易和油脂互動，嵌入油污。"),
                   ("親水端", "容易和水互動，朝向周圍的水。"),
                   ("形成微胞", "肥皂分子聚在油滴周圍，讓油污分散在水中。")],
        "takeaway": "搓洗幫助分散，沖水帶走污垢。", "checks": ["油污沒有變成水，而是被分散", "肥皂分子同時與油和水互動", "清潔後仍要用清水沖洗"],
        "source_short": "OpenStax Organic Chemistry 27.2；Chemistry 2e 11.5",
        "source_urls": [("OpenStax 27.2 Soap", "https://openstax.org/books/organic-chemistry/pages/27-2-soap"), ("OpenStax 11.5 Colloids", "https://openstax.org/books/chemistry-2e/pages/11-5-colloids")],
        "motif": "soap",
    },
]

def make_html(c):
    flow = "".join(f'<li><b>{escape(k)}</b><span>{escape(v)}</span></li>' for k,v in c["flow"])
    points = "".join(f'<article><b>0{i+1}</b><h3>{escape(a)}</h3><p>{escape(b)}</p></article>' for i,(a,b) in enumerate(c["points"]))
    checks = "".join(f'<li>{escape(v)}</li>' for v in c["checks"])
    links = " · ".join(f'<a href="{url}">{escape(label)}</a>' for label,url in c["source_urls"])
    return f'''<!doctype html>
<html lang="zh-Hant"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="description" content="{escape(c['title'])}｜單頁教學圖卡"><title>{escape(c['title'])}</title>
<style>
:root{{--paper:#f7f5ee;--ink:#181818;--muted:#514e48;--accent:#ea572e;--soft:#ffe0d3;--yellow:#f7cb50;--panel:#fffefa;font-family:"Microsoft JhengHei",sans-serif;color:var(--ink);background:#e8e5dc}}*{{box-sizing:border-box}}body{{margin:0;padding:24px 12px}}.card{{width:min(100%,210mm);min-height:297mm;margin:auto;padding:13mm 14mm;background:var(--paper);border:2px solid var(--ink);box-shadow:8px 8px 0 #1818181f}}header{{display:flex;justify-content:space-between;border-bottom:2px solid var(--ink);padding-bottom:12px;font-size:12px;font-weight:900;letter-spacing:.1em}}header span:first-child:before{{content:"●";color:var(--accent);margin-right:8px}}h1{{font-size:clamp(38px,6vw,64px);line-height:1.1;letter-spacing:-.04em;margin:26px 0 12px;max-width:750px}}.lead{{font-size:19px;line-height:1.6;color:var(--muted);max-width:700px}}.core{{margin:23px 0;padding:20px 22px;background:var(--ink);color:white;border-left:8px solid var(--accent);font-size:21px;font-weight:850;line-height:1.5}}.core small{{display:block;color:var(--yellow);font-size:11px;letter-spacing:.15em;margin-bottom:7px}}h2{{font-size:17px;margin:22px 0 10px;letter-spacing:.04em}}.flow{{padding:0;margin:0;list-style:none;display:grid;grid-template-columns:repeat(3,1fr);border:2px solid var(--ink)}}.flow li{{padding:15px;background:var(--panel);min-height:100px;border-right:1px solid var(--ink);display:grid;align-content:center;gap:8px;text-align:center}}.flow li:last-child{{border:0}}.flow b{{color:var(--accent);font-size:13px}}.flow span{{font-weight:800;font-size:15px}}.grid{{display:grid;grid-template-columns:repeat(3,1fr);border:2px solid var(--ink)}}.grid article{{padding:15px;border-right:1px solid var(--ink)}}.grid article:last-child{{border:0}}.grid article>b{{font-size:25px;color:var(--accent)}}h3{{font-size:15px;margin:8px 0}}.grid p{{font-size:13px;line-height:1.6;color:var(--muted);margin:0}}.takeaway{{margin-top:23px;padding:18px 20px;background:var(--accent);color:white;display:grid;grid-template-columns:1fr 1fr;gap:18px;align-items:center}}.takeaway strong{{font-size:20px;line-height:1.4}}.takeaway ul{{padding:0;margin:0;list-style:none;font-size:12px;line-height:1.8}}.takeaway li:before{{content:"✓";color:var(--yellow);font-weight:900;margin-right:8px}}footer{{margin-top:16px;padding-top:10px;border-top:1px solid #aaa;font-size:10px;line-height:1.6;color:var(--muted)}}footer a{{color:inherit}}@media(max-width:620px){{body{{padding:0}}.card{{min-height:100vh;padding:25px 20px;border:0;box-shadow:none}}h1{{font-size:clamp(34px,10vw,48px)}}.flow,.grid{{grid-template-columns:1fr}}.flow li,.grid article{{border-right:0;border-bottom:1px solid var(--ink)}}.flow li:last-child,.grid article:last-child{{border-bottom:0}}.takeaway{{grid-template-columns:1fr}}}}@media print{{@page{{size:A4 portrait;margin:0}}body{{padding:0;background:white}}.card{{width:210mm;height:297mm;min-height:0;margin:0;border:0;box-shadow:none;overflow:hidden;-webkit-print-color-adjust:exact;print-color-adjust:exact}}}}
</style></head><body><main class="card"><header><span>{escape(c['topic'])}</span><span>單頁教學圖卡</span></header>
<h1>{escape(c['title'])}</h1><p class="lead">{escape(c['lead'])}</p><section class="core"><small>核心概念</small>{escape(c['core'])}</section>
<h2>{escape(c['flow_title'])}</h2><ol class="flow">{flow}</ol><h2>{escape(c['points_title'])}</h2><section class="grid">{points}</section>
<section class="takeaway"><strong>{escape(c['takeaway'])}</strong><ul>{checks}</ul></section><footer><b>資料來源｜</b>{links}<br>依來源整理；圖卡以概念說明為主。</footer></main></body></html>'''

def font(size, bold=False):
    path = FONT_B if bold and FONT_B.exists() else FONT
    return ImageFont.truetype(str(path), size)

def text_wrap(draw, text, f, maxw):
    lines=[]; cur=""
    for ch in text:
        if ch == "\n": lines.append(cur); cur=""; continue
        if draw.textbbox((0,0),cur+ch,font=f)[2] <= maxw: cur += ch
        else: lines.append(cur); cur=ch
    if cur: lines.append(cur)
    return lines

def block(draw, text, xy, f, fill, maxw, gap=8):
    x,y=xy
    for line in text_wrap(draw,text,f,maxw):
        draw.text((x,y),line,font=f,fill=fill)
        y += draw.textbbox((0,0),line,font=f)[3] + gap
    return y

def rr(d, box, r, fill, outline=None, width=1): d.rounded_rectangle(box,radius=r,fill=fill,outline=outline,width=width)

def star(d,cx,cy,r,color):
    pts=[]
    for i in range(10):
        import math
        a=-math.pi/2+i*math.pi/5; rad=r if i%2==0 else r*.43
        pts.append((cx+rad*math.cos(a),cy+rad*math.sin(a)))
    d.polygon(pts,fill=color)

def character(d, x, y, motif):
    # Repeating chibi learner plus one topic prop, drawn as flat vector shapes.
    d.ellipse((x-105,y+250,x+115,y+292),fill=P["peach"])
    # body and legs
    rr(d,(x-55,y+160,x+55,y+260),25,P["blue"],P["ink"],4)
    d.rectangle((x-30,y+235,x-7,y+277),fill="#E8BCA9"); d.rectangle((x+8,y+235,x+31,y+277),fill="#E8BCA9")
    d.ellipse((x-48,y+264,x-4,y+288),fill=P["ink"]); d.ellipse((x+3,y+264,x+48,y+288),fill=P["ink"])
    # ears and head
    d.ellipse((x-89,y+40,x-54,y+95),fill="#F4CEB8",outline=P["ink"],width=4); d.ellipse((x+54,y+40,x+89,y+95),fill="#F4CEB8",outline=P["ink"],width=4)
    d.ellipse((x-78,y,x+78,y+165),fill="#F4CEB8",outline=P["ink"],width=4)
    d.pieslice((x-81,y-9,x+81,y+108),180,360,fill=P["hair"],outline=P["ink"],width=4)
    d.polygon([(x-77,y+65),(x-39,y+45),(x-13,y+78),(x+9,y+48),(x+37,y+77),(x+75,y+55),(x+69,y+105),(x+30,y+90),(x+6,y+111),(x-24,y+89),(x-59,y+106)],fill=P["hair"])
    d.ellipse((x-43,y+76,x-29,y+94),fill=P["ink"]); d.ellipse((x+28,y+76,x+42,y+94),fill=P["ink"])
    d.ellipse((x-56,y+99,x-34,y+111),fill=P["coral"]); d.ellipse((x+34,y+99,x+56,y+111),fill=P["coral"])
    d.arc((x-18,y+96,x+18,y+128),5,170,fill=P["ink"],width=4)
    # prop at character's side
    if motif == "qr":
        rr(d,(x+58,y+122,x+151,y+215),12,P["white"],P["ink"],4)
        for gx,gy in [(x+68,y+132),(x+117,y+132),(x+68,y+181)]:
            d.rectangle((gx,gy,gx+25,gy+25),outline=P["ink"],width=5); d.rectangle((gx+7,gy+7,gx+18,gy+18),fill=P["coral"])
        d.line((x+103,y+166,x+121,y+183),fill=P["coral"],width=7)
    elif motif == "soap":
        d.ellipse((x+74,y+137,x+143,y+207),fill=P["mint"],outline=P["ink"],width=4)
        d.ellipse((x+91,y+113,x+120,y+142),fill=P["blue"],outline=P["ink"],width=3)
        d.ellipse((x+130,y+101,x+157,y+128),fill=P["lilac"],outline=P["ink"],width=3)
        d.ellipse((x+117,y+187,x+131,y+201),fill=P["white"])
    else:
        rr(d,(x+65,y+125,x+152,y+202),12,P["yellow"],P["ink"],4)
        d.line((x+82,y+165,x+99,y+180,x+133,y+144),fill=P["coral"],width=7)
        d.ellipse((x-151,y+87,x-118,y+120),outline=P["coral"],width=5)
        d.line((x-144,y+116,x-160,y+143),fill=P["coral"],width=5)

def render_png(c):
    im=Image.new("RGB",(W,H),P["paper"]); d=ImageDraw.Draw(im)
    d.rounded_rectangle((22,22,W-22,H-22),radius=27,outline=P["line"],width=5)
    star(d,1120,95,20,P["coral"]); star(d,1060,135,12,P["yellow"])
    rr(d,(80,62,448,109),22,P["white"],P["coral"],2)
    d.ellipse((98,77,116,95),fill=P["coral"]); d.text((130,69),c["topic"],font=font(23,True),fill=P["ink"])
    title_y=142
    title_end=block(d,c["title"],(80,title_y),font(64,True),P["ink"],770,7)
    lead_end=block(d,c["lead"],(82,title_end+15),font(26),P["muted"],760,8)
    character(d,1010,188,c["motif"])
    # core statement module
    y1=max(lead_end+35,430); y2=y1+142
    rr(d,(80,y1,W-80,y2),20,P["ink"])
    d.text((110,y1+22),"核心概念",font=font(24,True),fill=P["yellow"])
    block(d,c["core"],(110,y1+61),font(32,True),P["white"],W-240,4)
    d.text((80,y2+36),c["flow_title"],font=font(29,True),fill=P["ink"])
    # flow boxes
    fy=y2+91; gap=20; fw=(W-160-2*gap)//3; colors=[P["peach"],P["blue"],P["lilac"]]
    for i,(k,v) in enumerate(c["flow"]):
        x=80+i*(fw+gap); rr(d,(x,fy,x+fw,fy+145),18,colors[i],P["line"],2)
        d.text((x+17,fy+18),k,font=font(21,True),fill=P["coral"])
        block(d,v,(x+17,fy+57),font(24,True),P["ink"],fw-34,5)
        if i < 2: d.text((x+fw+3,fy+50),"›",font=font(48,True),fill=P["coral"])
    py=fy+184; d.text((80,py),c["points_title"],font=font(29,True),fill=P["ink"])
    card_y=py+50; card_h=260
    for i,(head,body) in enumerate(c["points"]):
        x=80+i*(fw+gap); rr(d,(x,card_y,x+fw,card_y+card_h),18,colors[i],P["line"],2)
        d.ellipse((x+18,card_y+18,x+62,card_y+62),fill=P["white"],outline=P["line"],width=2)
        d.text((x+29,card_y+20),str(i+1),font=font(23,True),fill=P["coral"])
        block(d,head,(x+18,card_y+80),font(25,True),P["ink"],fw-36,4)
        block(d,body,(x+18,card_y+126),font(20),P["muted"],fw-36,6)
    ty=card_y+card_h+28
    rr(d,(80,ty,W-80,ty+210),20,P["blue"])
    block(d,c["takeaway"],(108,ty+24),font(29,True),P["ink"],W-216,4)
    for i,item in enumerate(c["checks"]):
        yy=ty+85+i*34
        d.ellipse((110,yy+6,127,yy+23),outline=P["coral"],width=3)
        d.line((114,yy+14,119,yy+19,125,yy+10),fill=P["coral"],width=3)
        d.text((140,yy),item,font=font(18),fill=P["ink"])
    sy=ty+231; d.line((80,sy,W-80,sy),fill=P["line"],width=2)
    d.text((80,sy+17),"參考來源",font=font(17,True),fill=P["coral"])
    block(d,c["source_short"],(190,sy+15),font(16),P["muted"],W-280,5)
    d.text((80,H-65),"活潑糖果研究室  ·  A4 直式教學圖卡",font=font(15),fill=P["muted"])
    im=im.resize((W*S,H*S),Image.Resampling.LANCZOS)
    im.save(OUT/f"{c['stem']}.png",dpi=(300,300),optimize=True)

def main():
    HTML.mkdir(exist_ok=True); OUT.mkdir(exist_ok=True)
    for c in CARDS:
        (HTML/f"{c['stem']}.html").write_text(make_html(c),encoding="utf-8")
        render_png(c)
        print(c["stem"])

if __name__ == "__main__": main()
