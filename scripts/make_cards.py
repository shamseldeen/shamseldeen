"""Generates the SVG cards for the GitHub profile README (brand: Shams Insights)."""
import os, html
OUT = os.environ.get("OUT", "cards")
os.makedirs(OUT, exist_ok=True)
INK, EM, MINT, SUN, PAPER, LINE, MUTED = "#102a43", "#176b52", "#dff3e9", "#f5ae36", "#fffdf7", "#d7ddd7", "#60706a"
FONT = "'Segoe UI', -apple-system, Helvetica, Arial, sans-serif"
SERIF = "Georgia, 'Times New Roman', serif"
MONO = "'SFMono-Regular', Consolas, 'Liberation Mono', monospace"
MARK = '''<g fill="#F5AE36"><path d="M12.28 114.50 A76 76 0 0 1 4.57 89.26 L32.36 85.85 A48 48 0 0 0 37.23 101.79 Z"/><path d="M4.10 76.02 A76 76 0 0 1 10.04 50.30 L35.82 61.24 A48 48 0 0 0 32.07 77.49 Z"/><path d="M16.26 38.61 A76 76 0 0 1 36.41 17.74 L52.47 40.68 A48 48 0 0 0 39.74 53.86 Z"/><path d="M47.88 11.12 A76 76 0 0 1 73.38 4.29 L75.82 32.18 A48 48 0 0 0 59.71 36.50 Z"/><path d="M86.62 4.29 A76 76 0 0 1 112.12 11.12 L100.29 36.50 A48 48 0 0 0 84.18 32.18 Z"/><path d="M123.59 17.74 A76 76 0 0 1 142.26 36.41 L119.32 52.47 A48 48 0 0 0 107.53 40.68 Z"/><path d="M40 91 A40 40 0 0 1 104 51 Q68 64 40 91Z"/></g><g fill="#176B52"><path d="M25 131 Q40 114 62 103 V154 Q39 148 25 131Z"/><path d="M74 94 Q90 84 106 78 V150 Q91 156 74 156Z"/><path d="M118 66 Q134 56 152 50 V89 Q150 124 118 144Z"/></g>'''
e = html.escape

def svg(name, w, h, body, title):
    s = f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{e(title)}"><title>{e(title)}</title>{body}</svg>\n'
    open(os.path.join(OUT, name), "w", encoding="utf-8").write(s)

def hero():
    w, h = 1200, 330
    b = f'''<rect width="{w}" height="{h}" rx="22" fill="{INK}"/>
<rect x="0" y="{h-10}" width="{w}" height="10" fill="{EM}"/>
<g transform="translate(930 60) scale(1.35)" opacity="0.95">{MARK}</g>
<text x="60" y="78" font-family="{MONO}" font-size="17" letter-spacing="3" fill="{SUN}">SHAMS INSIGHTS</text>
<text x="60" y="148" font-family="{SERIF}" font-size="58" font-weight="700" fill="{PAPER}">Shamseldeen Ismaiil</text>
<text x="60" y="198" font-family="{FONT}" font-size="27" fill="{MINT}">Pharmacist turned Data Engineer &amp; Analyst</text>
<text x="60" y="252" font-family="{FONT}" font-size="22" fill="#b9c7d3">I find where pharmacy chains lose money.</text>
<text x="60" y="290" font-family="{MONO}" font-size="15" fill="#8fa3b5">11+ yrs retail pharmacy · Microsoft Fabric · PySpark · T-SQL · Power BI</text>'''
    svg("hero.svg", w, h, b, "Shamseldeen Ismaiil. Pharmacist turned Data Engineer and Analyst. I find where pharmacy chains lose money.")

def specialty(name, kicker, title, lines, tags, accent, alt):
    w, h = 390, 250
    t = "".join(f'<text x="28" y="{122+i*26}" font-family="{FONT}" font-size="17" fill="{MUTED}">{e(l)}</text>' for i, l in enumerate(lines))
    x, chips = 28, ""
    for tag in tags:
        tw = 9 * len(tag) + 22
        chips += f'<rect x="{x}" y="196" width="{tw}" height="28" rx="14" fill="{MINT}"/><text x="{x+11}" y="215" font-family="{MONO}" font-size="13" fill="{EM}">{e(tag)}</text>'
        x += tw + 8
    b = f'''<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="18" fill="{PAPER}" stroke="{LINE}" stroke-width="2"/>
<rect x="28" y="30" width="44" height="6" rx="3" fill="{accent}"/>
<text x="28" y="64" font-family="{MONO}" font-size="13" letter-spacing="2" fill="{MUTED}">{e(kicker)}</text>
<text x="28" y="94" font-family="{SERIF}" font-size="27" font-weight="700" fill="{INK}">{e(title)}</text>{t}{chips}'''
    svg(name, w, h, b, alt)

def project(name, tag, title, question, stat, stat_label, stat2, stat2_label, stack, cta, alt):
    w, h = 1200, 250
    b = f'''<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="20" fill="{PAPER}" stroke="{LINE}" stroke-width="2"/>
<rect x="1" y="1" width="12" height="{h-2}" rx="6" fill="{EM}"/>
<text x="50" y="62" font-family="{MONO}" font-size="14" letter-spacing="2" fill="{EM}">{e(tag)}</text>
<text x="50" y="106" font-family="{SERIF}" font-size="36" font-weight="700" fill="{INK}">{e(title)}</text>
<text x="50" y="148" font-family="{FONT}" font-size="20" fill="{MUTED}">{e(question)}</text>
<text x="50" y="200" font-family="{MONO}" font-size="15" fill="{MUTED}">{e(stack)}</text>
<text x="50" y="228" font-family="{FONT}" font-size="16" font-weight="600" fill="{EM}">{e(cta)} →</text>
<line x1="790" y1="40" x2="790" y2="{h-40}" stroke="{LINE}" stroke-width="2"/>
<text x="830" y="100" font-family="{SERIF}" font-size="52" font-weight="700" fill="{EM}">{e(stat)}</text>
<text x="830" y="128" font-family="{FONT}" font-size="16" fill="{MUTED}">{e(stat_label)}</text>
<text x="830" y="186" font-family="{SERIF}" font-size="34" font-weight="700" fill="{INK}">{e(stat2)}</text>
<text x="830" y="212" font-family="{FONT}" font-size="16" fill="{MUTED}">{e(stat2_label)}</text>'''
    svg(name, w, h, b, alt)

def contact(name, label, value, icon, alt):
    w, h = 590, 110
    b = f'''<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="18" fill="{INK}"/>
<circle cx="62" cy="55" r="30" fill="{EM}"/>{icon}
<text x="112" y="48" font-family="{MONO}" font-size="13" letter-spacing="2" fill="{SUN}">{e(label)}</text>
<text x="112" y="78" font-family="{FONT}" font-size="22" fill="{PAPER}">{e(value)}</text>'''
    svg(name, w, h, b, alt)

hero()
specialty("spec-data-engineering.svg", "DATA ENGINEERING", "Pipelines that reconcile", ["Raw files to a star schema,", "checked to the riyal."], ["Fabric", "PySpark", "T-SQL"], EM, "Data engineering: Microsoft Fabric, PySpark, T-SQL")
specialty("spec-bi.svg", "BI & STORYTELLING", "One question per page", ["Dashboards that answer what", "a manager actually asks."], ["Power BI", "DAX", "Tableau"], SUN, "BI and storytelling: Power BI, DAX, Tableau")
specialty("spec-pharmacy.svg", "PHARMACY DOMAIN", "11+ years on the floor", ["Stock-outs, insurance, branch", "ops: I know the business."], ["Retail", "Insurance", "KSA"], INK, "Pharmacy domain: 11+ years in Saudi retail pharmacy")
project("project-dw.svg", "FLAGSHIP · DATA ENGINEERING", "Pharmacy Enterprise Data Warehouse", "Why is a growing 1,000-branch chain losing money?", "SAR 114M", "hidden below-cost loss found", "2.6% → 99.8%", "of products cause almost all of it", "Fabric · PySpark · T-SQL · Direct Lake · Power BI · 60M rows", "View the repository", "Pharmacy Enterprise Data Warehouse: SAR 114M hidden loss traced to 2.6% of products. Fabric, PySpark, T-SQL, Power BI, 60M rows.")
project("project-saudi-pharma.svg", "LIVE REPORT · BI", "Saudi Pharma Commercial Intelligence", "Why did a drug distributor miss its target?", "97.2%", "of target · SAR 7.0M short", "SAR 14.1M", "in discounts: the real cause", "Power BI · Power Query · DAX · 70 documented measures", "Open the case study", "Saudi Pharma Commercial Intelligence: distributor at 97.2% of target; SAR 14.1M in discounts was the real cause. Power BI, DAX.")
project("project-portfolio.svg", "PORTFOLIO · EN + AR", "shamsinsights.com", "Every case study: the question, what I built, the result.", "EN + AR", "bilingual case studies", "Live", "dashboards you can open", "HTML · CSS · JavaScript · GitHub Pages", "Visit the portfolio", "shamsinsights.com: bilingual portfolio with case studies and live dashboards.")
MAIL = f'<rect x="46" y="43" width="32" height="24" rx="3" fill="none" stroke="{PAPER}" stroke-width="2.5"/><path d="M47 45 L62 57 L77 45" fill="none" stroke="{PAPER}" stroke-width="2.5"/>'
IN = f'<text x="62" y="65" text-anchor="middle" font-family="{FONT}" font-size="28" font-weight="700" fill="{PAPER}">in</text>'
contact("contact-email.svg", "EMAIL", "shams@shamsinsights.com", MAIL, "Email Shamseldeen: shams@shamsinsights.com")
contact("contact-linkedin.svg", "LINKEDIN", "Shamseldeen Ismaiil", IN, "Connect with Shamseldeen on LinkedIn")
print(sorted(os.listdir(OUT)))
