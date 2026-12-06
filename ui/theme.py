"""Theme: page names, status labels, the "Dusk" stylesheet and the brand mark.

The idea: every key decision is a stop on the project's route. A stop is safe once two lines (two people who can explain
it) run through it. Colours come from ui/palettes.py as CSS variables.
"""
from ui import palettes

TAGLINE = "One explainer is a dead end. Two make a route."
HERO_TITLE = "Every decision needs<br><em>a second explainer.</em>"
HERO_TEXT = "BusFactor shows which decisions only one teammate can explain, and helps you fix that."
PAGES = ["Overview", "1. Project Setup", "2. Private Check", "3. Team Coverage", "4. Teach Each Other",
         "5. Defense Retest", "6. Evidence & Limits"]
PAGE_HINTS = ["Where your team stands", "Key decisions and sources", "Your own questions", "Who can explain what",
              "Peer-teaching missions", "New question, no hints", "Sources, log, limits"]

COVERAGE_PILL = {
    "covered": ("2+ can explain it", "green"),
    "single_point_of_failure": ("Only 1 can explain it", "red"),
    "no_explainer": ("Nobody can explain it yet", "ink"),
    "not_assessed": ("Not assessed", "gray"),
}
CARD_PILL = {"verified": ("Verified", "green"), "proposed": ("Needs review", "amber"),
             "unsupported": ("No source", "red")}
MISSION_PILL = {"proposed": ("Waiting for consent", "amber"), "accepted": ("Accepted", "blue"),
                "completed": ("Retest: try again", "gray"), "verified": ("Confirmed: can explain it", "green"),
                "fallback": ("Ask the TA", "ink")}
EVIDENCE_PILL = {"demonstrated": ("Demonstrated", "green"), "needs_practice": ("Needs practice", "amber"),
                 "insufficient_evidence": ("Not scored: needs human review", "gray")}


_CSS = """
<style>
@import url('__FONTS__');
/* Overpass draws the middle dot (U+00B7) with zero width, so "D01 · Title" ran together: borrow that one glyph from a system font */
@font-face { font-family: "BF Dot"; src: local("Helvetica Neue"), local("Helvetica"), local("Arial"), local("DejaVu Sans"); unicode-range: U+00B7; }
__VARS__
:root {
  --bf-display: "BF Dot", "Overpass", system-ui, -apple-system, "Segoe UI", sans-serif;
  --bf-body: "BF Dot", "Overpass", system-ui, -apple-system, "Segoe UI", sans-serif;
  --bf-mono: "Overpass Mono", ui-monospace, "SF Mono", Menlo, monospace;
  --bf-r: 14px;
}

/* ---------- base ---------- */
.stApp { background: var(--bf-bg); color: var(--bf-ink); }
.stApp, .stApp p, .stApp li, .stApp label, .stApp input, .stApp textarea, .stApp button, .stApp td, .stApp th {
  font-family: var(--bf-body);
}
.block-container { padding-top: 1.6rem; padding-bottom: 4rem; max-width: 980px; }
.stApp h1, .stApp h2, .stApp h3 { font-family: var(--bf-display); color: var(--bf-ink); letter-spacing: -0.015em; }
.stApp h1 { font-size: 2.4rem !important; font-weight: 800; line-height: 1.06; padding-bottom: .2rem; }
.stApp h2 { font-size: 1.4rem !important; font-weight: 800; margin-top: .8rem; }
.stApp h3 { font-size: 1.12rem !important; font-weight: 800; }
.stApp [data-testid="stCaptionContainer"], .stApp [data-testid="stCaptionContainer"] p { color: var(--bf-muted) !important; opacity: 1 !important; }
hr { border-color: var(--bf-line) !important; }

/* quiet Streamlit chrome */
header[data-testid="stHeader"] { background: transparent; }
[data-testid="stSidebarHeader"] { min-height: 0; height: 2.2rem; padding: .3rem .6rem 0; margin: 0; }
[data-testid="stSidebarUserContent"] { padding-top: .2rem; }
.stAppDeployButton, [data-testid="stToolbarActions"], #MainMenu, footer { display: none !important; }

/* ---------- sidebar: the sea, with the pages drawn as stops on a line ---------- */
[data-testid="stSidebar"] { background: var(--bf-side); border-right: 1px solid var(--bf-line); }
[data-testid="stSidebar"] p, [data-testid="stSidebar"] label { color: var(--bf-ink); }
[data-testid="stSidebar"] [data-baseweb="select"] > div { background: var(--bf-surface); border-color: var(--bf-line); }
[data-testid="stSidebar"] hr { border-color: color-mix(in srgb, var(--bf-ink) 14%, transparent) !important; }
.bf-brand { display: flex; align-items: center; gap: 10px; font: 800 1.3rem/1 var(--bf-display); letter-spacing: -0.01em;
            color: var(--bf-ink); margin: .2rem 0 .5rem; }
.bf-brand svg { width: 40px; height: 24px; flex: none; }
[data-testid="stSidebar"] [role="radiogroup"] { position: relative; gap: 2px; padding: 2px 0 2px 2px; }
[data-testid="stSidebar"] [role="radiogroup"]::before { content: ""; position: absolute; left: 9px; top: 14px; bottom: 14px;
  width: 4px; border-radius: 2px; background: var(--bf-line); }
[data-testid="stSidebar"] [role="radiogroup"] label { position: relative; padding: 4px 6px 4px 0; border-radius: 10px; }
[data-testid="stSidebar"] [role="radiogroup"] label > div > div:first-child:not([data-testid]) { background: var(--bf-surface) !important;
  border: 3px solid var(--bf-second) !important; width: 18px !important; height: 18px !important; z-index: 1; }
[data-testid="stSidebar"] [role="radiogroup"] label > div > div:first-child:not([data-testid]) > div { display: none; }
[data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) > div > div:first-child:not([data-testid]) {
  background: var(--bf-route) !important; border-color: var(--bf-surface) !important;
  box-shadow: 0 0 0 3px var(--bf-route); }
[data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) { background: var(--bf-side2); }
[data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) [data-testid="stMarkdownContainer"]:not([data-testid="stCaptionContainer"] *) p {
  font-weight: 800; }
[data-testid="stSidebar"] [role="radiogroup"] label p { font-weight: 600; }
[data-testid="stSidebar"] .bf-me { background: var(--bf-surface); }

/* ---------- surfaces ---------- */
[data-testid="stVerticalBlockBorderWrapper"], [data-testid="stLayoutWrapper"] > [data-testid="stVerticalBlock"][height] {
  background: var(--bf-surface) !important; border-color: var(--bf-line) !important; border-radius: var(--bf-r) !important;
}
[data-testid="stLayoutWrapper"] > [data-testid="stVerticalBlock"][height] { animation: bf-rise .4s ease both; }
[data-testid="stMetric"] { background: var(--bf-surface); border: 1px solid var(--bf-line); border-radius: var(--bf-r); padding: 14px 16px; }
[data-testid="stMetricLabel"] p { font: 600 .82rem/1.3 var(--bf-body) !important; color: var(--bf-muted); }
[data-testid="stMetricValue"] { font-family: var(--bf-display); font-weight: 800; font-variant-numeric: tabular-nums; }
[data-testid="stExpander"] details { border-radius: var(--bf-r); border-color: var(--bf-line); background: var(--bf-surface); }
[data-testid="stDataFrame"] { border: 1px solid var(--bf-line); border-radius: var(--bf-r); overflow: hidden; }
[data-testid="stAlert"] { border-radius: var(--bf-r); }
/* Streamlit's info/success/warning/error boxes take the theme's colours instead of its default blue and green */
[data-testid="stAlertContainer"] { border: 1px solid transparent; color: var(--bf-ink); }
[data-testid="stAlertContainer"] p, [data-testid="stAlertContainer"] li { color: var(--bf-ink); }
[data-testid="stAlertContainer"]:has([data-testid="stAlertContentInfo"]) { background: color-mix(in srgb, var(--bf-second) 10%, var(--bf-surface)); border-color: color-mix(in srgb, var(--bf-second) 40%, transparent); }
[data-testid="stAlertContainer"]:has([data-testid="stAlertContentSuccess"]) { background: var(--bf-ok-bg); border-color: color-mix(in srgb, var(--bf-ok) 45%, transparent); }
[data-testid="stAlertContainer"]:has([data-testid="stAlertContentWarning"]) { background: var(--bf-warn-bg); border-color: color-mix(in srgb, var(--bf-warn) 45%, transparent); }
[data-testid="stAlertContainer"]:has([data-testid="stAlertContentError"]) { background: var(--bf-risk-bg); border-color: color-mix(in srgb, var(--bf-risk) 45%, transparent); }
button[data-baseweb="tab"] p { font-weight: 600; }
/* sidebar groups are plain: no card, border or hover lift */
[data-testid="stSidebar"] [data-testid="stLayoutWrapper"] > [data-testid="stVerticalBlock"],
[data-testid="stSidebar"] [data-testid="stLayoutWrapper"] > [data-testid="stVerticalBlock"][height] {
  background: transparent !important; border: 0 !important; box-shadow: none !important; transform: none !important; animation: none; }

/* ---------- controls: pill-shaped like route signs ---------- */
.stButton button, .stFormSubmitButton button, .stDownloadButton button { border-radius: 999px; font-weight: 600;
  border: 1.5px solid var(--bf-line-strong); background: var(--bf-surface); color: var(--bf-ink); }
.stButton button:hover, .stDownloadButton button:hover { border-color: var(--bf-route); color: var(--bf-route-text); }
.stButton button[kind="primary"], .stFormSubmitButton button[kind="primaryFormSubmit"], [data-testid="stBaseButton-primary"],
[data-testid="stBaseButton-primaryFormSubmit"] { background: var(--bf-route); border: none; color: var(--bf-on-route); }
.stButton button[kind="primary"] p, [data-testid="stBaseButton-primary"] p,
[data-testid="stBaseButton-primaryFormSubmit"] p { color: var(--bf-on-route) !important; font-weight: 800; }
.stButton button[kind="primary"]:hover, [data-testid="stBaseButton-primary"]:hover,
[data-testid="stBaseButton-primaryFormSubmit"]:hover { filter: brightness(1.08); color: var(--bf-on-route); }
.stTextArea textarea, .stTextInput input { border-radius: 10px; }
:focus-visible { outline: 3px solid var(--bf-second) !important; outline-offset: 2px; }

/* ---------- small pieces ---------- */
div.bf-muted { padding-bottom: .35rem; }
.bf-muted { color: var(--bf-muted); font-size: .9rem !important; }
.bf-title { font-weight: 700; font-size: 1.04rem; }
.bf-pill { display: inline-block; padding: 3px 11px; border-radius: 999px; font: 700 .76rem/1.4 var(--bf-body); white-space: nowrap; }
.bf-pill .ic { font-style: normal; margin-right: 5px; font-size: .72rem; }
.bf-pill .ic.pulse { animation: bf-pulse 1.8s ease-out infinite; border-radius: 50%; }
.bf-green { background: var(--bf-ok-bg); color: var(--bf-ok); }
.bf-red   { background: var(--bf-risk-bg); color: var(--bf-risk); }
.bf-amber { background: var(--bf-warn-bg); color: var(--bf-warn); }
.bf-blue  { background: color-mix(in srgb, var(--bf-second) 18%, var(--bf-surface)); color: var(--bf-second-text); }
.bf-gray  { background: var(--bf-idle-bg); color: var(--bf-idle); }
.bf-ink   { background: var(--bf-ink); color: var(--bf-bg); }
.bf-quote { border-left: 4px solid var(--bf-second); background: var(--bf-surface2); padding: .65rem .95rem;
            border-radius: 0 10px 10px 0; font-size: .94rem; margin: .4rem 0; }
.bf-question { background: var(--bf-surface); border: 1.5px solid var(--bf-ink); border-radius: var(--bf-r); padding: 1rem 1.2rem;
               font: 600 1.06rem/1.5 var(--bf-body); margin: .5rem 0 .9rem; color: var(--bf-ink); }
.bf-lock { display: inline-flex; gap: 6px; align-items: center; font: 700 .78rem/1 var(--bf-body); color: var(--bf-idle);
           background: var(--bf-idle-bg); border-radius: 999px; padding: 5px 11px; margin-right: 6px; }
.bf-lock svg { width: 13px; height: 13px; }

/* ---------- motion ---------- */
@keyframes bf-rise  { from { opacity: 0; transform: translateY(6px); } to { opacity: 1; transform: none; } }
@keyframes bf-pulse { 0% { box-shadow: 0 0 0 0 color-mix(in srgb, var(--bf-risk) 50%, transparent); }
                      70% { box-shadow: 0 0 0 7px transparent; } 100% { box-shadow: 0 0 0 0 transparent; } }
@keyframes bf-ride  { to { background-position: 28px 0; } }
@keyframes bf-draw  { to { stroke-dashoffset: 0; } }
@keyframes bf-pop   { 0% { transform: scale(.6); opacity: 0; } 60% { transform: scale(1.12); opacity: 1; } 100% { transform: scale(1); } }
@keyframes bf-grow  { from { transform: scaleX(0); } to { transform: scaleX(1); } }

/* ---------- page header: the six steps as stations on one line ---------- */
.bf-hero { padding: 6px 0 18px; margin: 0 0 1.2rem; border-bottom: 1px solid var(--bf-line); animation: bf-rise .35s ease both; }
.bf-hero h1 { margin: 1.1rem 0 .3rem !important; padding: 0 !important; }
.bf-hero h1 em { font-style: normal; color: inherit; }
.bf-hero p { color: var(--bf-muted); margin: 0; max-width: 46rem; font-size: 1.05rem; }
.bf-stepper { display: flex; align-items: center; flex-wrap: wrap; row-gap: 8px; cursor: default; }
.bf-st { display: inline-flex; align-items: center; gap: 7px; font: 600 .8rem/1 var(--bf-body); color: var(--bf-muted); white-space: nowrap; }
.bf-st span { width: 24px; height: 24px; border-radius: 50%; display: grid; place-items: center; font: 800 .72rem/1 var(--bf-body);
              border: 3px solid var(--bf-line-strong); background: var(--bf-surface); color: var(--bf-muted); }
.bf-st.done { color: var(--bf-ink); }
.bf-st.done span { background: var(--bf-ink); border-color: var(--bf-ink); color: var(--bf-bg); }
.bf-st.now { color: var(--bf-ink); font-weight: 800; }
.bf-st.now span { background: var(--bf-surface); border: 4px solid var(--bf-route); color: var(--bf-route-text);
                  box-shadow: 0 0 0 4px color-mix(in srgb, var(--bf-route) 18%, transparent); }
.bf-stepper i { flex: 1 1 16px; max-width: 54px; height: 4px; margin: 0 6px; border-radius: 2px; background: var(--bf-line); }
.bf-stepper i.done { background: var(--bf-ink); }

/* ---------- overview: the map panel ---------- */
.bf-dark { position: relative; overflow: hidden; border-radius: 20px; padding: 28px 30px 22px; margin-bottom: 1rem;
           background: linear-gradient(160deg, var(--bf-surface), color-mix(in srgb, var(--bf-surface) 65%, var(--bf-bg))); border: 1px solid var(--bf-line); color: var(--bf-ink); animation: bf-rise .45s ease both; }
.bf-dark .kicker { font: 700 .9rem/1.4 var(--bf-body); color: var(--bf-route-text); }
.bf-dark h1 { color: var(--bf-ink) !important; font-size: clamp(2rem, 4.2vw, 3.1rem) !important; line-height: 1.04 !important;
              margin: .5rem 0 .7rem !important; padding: 0 !important; max-width: 46rem; }
.bf-dark h1 em { font-style: normal; color: inherit; }
.bf-dark p { color: var(--bf-muted); max-width: 40rem; margin: 0 0 .4rem; font-size: 1.08rem; }
.bf-dark .bf-route { margin: 0 0 1.2rem; }
.bf-kpis { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 0; margin-top: 1.4rem; border-top: 1px solid var(--bf-line); }
.bf-kpi { padding: 14px 16px 2px 0; animation: bf-rise .45s ease both; }
.bf-kpi + .bf-kpi { border-left: 1px solid var(--bf-line); padding-left: 18px; }
.bf-kpi:nth-child(2) { animation-delay: .06s; } .bf-kpi:nth-child(3) { animation-delay: .12s; } .bf-kpi:nth-child(4) { animation-delay: .18s; }
.bf-kpi .k, .bf-pstats .k { font: 600 .82rem/1.3 var(--bf-body); color: var(--bf-muted); }
.bf-kpi .v, .bf-pstats .v { font: 800 1.8rem/1.1 var(--bf-display); color: var(--bf-ink); margin-top: 4px; font-variant-numeric: tabular-nums; }
.bf-kpi .s, .bf-pstats .s { font-size: .82rem; color: var(--bf-muted); margin-top: 2px; }
.bf-kpi .s b, .bf-pstats .s b { color: var(--bf-ok); font-weight: 800; }
.bf-kpi .s b.bad { color: var(--bf-risk); }

/* the route: one stop per decision */
.bf-route ol { list-style: none; margin: 0; padding: 0; display: grid; grid-template-columns: repeat(var(--n, 5), minmax(0, 1fr));
               position: relative; }
.bf-route ol::before { content: ""; position: absolute; top: 15px; left: calc(50% / var(--n, 5)); right: calc(50% / var(--n, 5));
                       height: 6px; border-radius: 3px; background: var(--bf-line-strong); transform-origin: left;
                       animation: bf-grow .8s cubic-bezier(.2,.7,.2,1) both; }
.bf-route ol { margin: 0 !important; padding: 0 !important; }
.bf-route li { position: relative; text-align: center; padding: 0 4px; margin: 0 !important; min-width: 0; }
:is(.bf-route, .bf-vlist) .stop { position: relative; width: 36px; height: 36px; margin: 0 auto 6px; border-radius: 50%; display: grid;
                  place-items: center; font: 800 .82rem/1 var(--bf-body); background: var(--bf-surface);
                  border: 5px solid var(--bf-idle); color: var(--bf-idle); animation: bf-pop .45s ease both; }
.bf-route li:nth-child(2) .stop { animation-delay: .08s; } .bf-route li:nth-child(3) .stop { animation-delay: .16s; }
.bf-route li:nth-child(4) .stop { animation-delay: .24s; } .bf-route li:nth-child(5) .stop { animation-delay: .32s; }
:is(.bf-route, .bf-vlist) .covered .stop { background: var(--bf-ok); border-color: var(--bf-surface); color: var(--bf-on-status); box-shadow: 0 0 0 3px var(--bf-ok); }
:is(.bf-route, .bf-vlist) .single_point_of_failure .stop { border-color: var(--bf-risk); color: var(--bf-risk); }
:is(.bf-route, .bf-vlist) .no_explainer .stop { border-style: dashed; }
:is(.bf-route, .bf-vlist) .not_assessed .stop { border-style: dotted; border-color: var(--bf-line-strong); color: var(--bf-muted); }
:is(.bf-route, .bf-vlist) .new .stop { animation: bf-pop .6s ease both, bf-glow 2s ease-in-out .6s 3; }
@keyframes bf-glow { 50% { box-shadow: 0 0 0 3px var(--bf-ok), 0 0 0 10px color-mix(in srgb, var(--bf-ok) 25%, transparent); } }
.bf-route b { display: block; font: 800 .9rem/1.2 var(--bf-body); color: var(--bf-ink); }
.bf-route .lines { display: flex; justify-content: center; gap: 3px; height: 14px; margin: 4px 0 3px; }
.bf-route .lines i { width: 18px; height: 5px; border-radius: 3px; background: var(--bf-ink); align-self: center; }
.bf-route .lines i + i { background: var(--bf-second); }
.bf-route .lines i.none { background: transparent; border: 1.5px dashed var(--bf-line-strong); height: 6px; }
.bf-route small { display: -webkit-box; -webkit-line-clamp: 3; -webkit-box-orient: vertical; overflow: hidden;
                  font-size: .8rem; line-height: 1.3; color: var(--bf-muted); }
.bf-route .cnt { display: block; font: 700 .78rem/1.3 var(--bf-body); color: var(--bf-ink); margin-top: 3px; }
.bf-route .single_point_of_failure .cnt { color: var(--bf-risk); }
.bf-route .covered .cnt { color: var(--bf-ok); }

/* demo story: five stations */
.bf-story { display: grid; grid-template-columns: repeat(5, minmax(0, 1fr)); gap: 12px; margin: .4rem 0 1rem; }
.bf-sc { background: var(--bf-surface); border: 1px solid var(--bf-line); border-radius: var(--bf-r); padding: 14px 14px 16px;
         animation: bf-rise .45s ease both; min-width: 0; }
.bf-sc .n { width: 28px; height: 28px; border-radius: 50%; display: grid; place-items: center; font: 800 .76rem/1 var(--bf-body);
            border: 3px solid var(--bf-line-strong); color: var(--bf-muted); background: var(--bf-surface); }
.bf-sc.done .n { background: var(--bf-route); border-color: var(--bf-route); color: var(--bf-on-route); }
.bf-sc.next { border: 2px solid var(--bf-route); }
.bf-sc.next .n { border-color: var(--bf-route); color: var(--bf-route-text); }
.bf-sc h4 { font: 800 .98rem/1.3 var(--bf-body) !important; margin: .7rem 0 .25rem !important; padding: 0 !important; color: var(--bf-ink); }
.bf-sc p { font-size: .84rem; color: var(--bf-muted); margin: 0 0 .6rem; }
.bf-sc .st { font: 700 .78rem/1 var(--bf-body); color: var(--bf-muted); }
.bf-sc.done .st { color: var(--bf-ok); } .bf-sc.next .st { color: var(--bf-route-text); }

/* ---------- coverage page ---------- */
.bf-verdict { display: flex; gap: 12px; align-items: center; border-radius: var(--bf-r); padding: 12px 16px; margin: 0 0 .9rem;
              border: 1.5px solid var(--bf-line); background: var(--bf-surface); font-size: 1.04rem; }
.bf-verdict b { font-weight: 800; }
.bf-verdict .vi { flex: none; width: 32px; height: 32px; border-radius: 50%; display: grid; place-items: center; font: 800 1rem/1 var(--bf-body); }
.bf-verdict.warn { border-color: var(--bf-risk); background: var(--bf-risk-bg); } .bf-verdict.warn .vi { background: var(--bf-risk); color: var(--bf-on-status); }
.bf-verdict.good { border-color: var(--bf-ok); background: var(--bf-ok-bg); } .bf-verdict.good .vi { background: var(--bf-ok); color: var(--bf-on-status); }
.bf-verdict.idle .vi { background: var(--bf-idle-bg); color: var(--bf-idle); }
.bf-verdict .next { display: block; color: var(--bf-muted); font-size: .88rem; margin-top: 2px; }
.bf-panel { display: grid; grid-template-columns: minmax(0, 1fr); gap: 16px; border-radius: 20px; padding: 24px 24px 18px;
            margin: 0 0 1.2rem; background: var(--bf-surface); border: 1px solid var(--bf-line); animation: bf-rise .45s ease both; }
.bf-pstats { display: grid; grid-template-columns: minmax(0, 1fr); gap: 0; border-top: 1px solid var(--bf-line); padding-top: 12px; }
.bf-pstats .v { font-size: 1.4rem; }
.bf-pstats .v.small { font-size: 1.3rem; line-height: 1.3; }
.bf-panel .note { font-size: .84rem; color: var(--bf-muted); margin-top: -4px; }
.bf-dots2 { display: flex; gap: 4px; margin-bottom: 4px; align-items: center; }
.bf-dots2 i { width: 20px; height: 6px; border-radius: 3px; background: var(--bf-line); }
.bf-dots2.covered i.on { background: var(--bf-ok); }
.bf-dots2.single_point_of_failure i.on { background: var(--bf-risk); }

/* ---------- teaching: mentor to learner along a line ---------- */
.bf-av { display: inline-grid; place-items: center; border-radius: 50%; background: var(--c); color: #fff !important; flex: none; line-height: 1;
         font-family: var(--bf-display); font-weight: 800; box-shadow: 0 0 0 3px var(--bf-surface), 0 0 0 5px var(--c); }
.bf-me { display: flex; gap: 10px; align-items: center; background: var(--bf-surface); border: 1px solid var(--bf-line);
         border-radius: 12px; padding: 9px 11px; margin: -.2rem 0 .9rem; }
.bf-me b { display: block; font-size: .9rem; line-height: 1.3; color: var(--bf-ink); }
.bf-me div > span { display: block; font-size: .76rem; line-height: 1.35; color: var(--bf-muted); }
.bf-flow { display: flex; align-items: center; gap: 16px; margin: .5rem 0 .9rem; }
.bf-flow .who { display: flex; align-items: center; gap: 11px; position: relative; }
.bf-flow .who b { display: block; font-size: .96rem; }
.bf-flow .who span { font: 600 .78rem/1.3 var(--bf-body); color: var(--bf-muted); }
.bf-flow .ck { position: absolute; left: 27px; top: -6px; width: 19px; height: 19px; border-radius: 50%; background: var(--bf-ok);
               color: var(--bf-on-status); font: 800 .64rem/1 var(--bf-body); font-style: normal; display: grid; place-items: center;
               border: 2px solid var(--bf-surface); animation: bf-pop .4s ease both; }
.bf-flow .arrow { flex: 1 1 60px; min-width: 50px; display: flex; align-items: center; }
.bf-flow .arrow i { flex: 1; height: 6px; border-radius: 3px;
                    background: repeating-linear-gradient(90deg, var(--bf-second) 0 16px, transparent 16px 28px);
                    background-size: 28px 6px; animation: bf-ride .9s linear infinite; }
.bf-flow .arrow::after { content: ""; width: 14px; height: 14px; border-radius: 50%; background: var(--bf-surface);
                         border: 4px solid var(--bf-second); margin-left: -2px; }
.bf-flow .arrow.ok i { background: var(--bf-ok); animation: none; }
.bf-flow .arrow.ok::after { border-color: var(--bf-ok); }
.bf-win { display: flex; gap: 14px; align-items: center; background: var(--bf-ok-bg); border: 1.5px solid var(--bf-ok);
          border-radius: var(--bf-r); padding: 14px 16px; margin: .4rem 0 .6rem; animation: bf-pop .5s ease both; }
.bf-win svg { width: 44px; height: 44px; flex: none; }
.bf-win circle { fill: var(--bf-ok); }
.bf-win path { fill: none; stroke: var(--bf-on-status); stroke-width: 4; stroke-linecap: round; stroke-linejoin: round;
               stroke-dasharray: 40; stroke-dashoffset: 40; animation: bf-draw .6s .35s ease forwards; }
.bf-win b { display: block; font-size: 1.02rem; } .bf-win span { color: var(--bf-muted); font-size: .9rem; }

/* ---------- guidance: next step, privacy table, decision list ---------- */
.bf-next { display: flex; gap: 12px; align-items: center; border: 2px solid var(--bf-route); border-radius: var(--bf-r);
           padding: 12px 16px; margin: 0 0 .5rem; background: var(--bf-surface); }
.bf-next .nx { flex: none; width: 32px; height: 32px; border-radius: 50%; display: grid; place-items: center;
               background: var(--bf-route); color: var(--bf-on-route); font: 800 1rem/1 var(--bf-body); }
.bf-next b { display: block; font: 700 .84rem/1.3 var(--bf-body); color: var(--bf-route-text); }
.bf-next span { font-size: 1.04rem; color: var(--bf-ink); }
.bf-who { width: 100%; border-collapse: collapse; font-size: .93rem; }
.bf-who th, .bf-who td { text-align: left; padding: 8px 10px; border-bottom: 1px solid var(--bf-line); vertical-align: top; }
.bf-who th { width: 32%; font-weight: 700; }
.bf-list { list-style: none; margin: .2rem 0 1rem; padding: 0; display: grid; gap: 0; border-top: 1px solid var(--bf-line); }
.bf-list li { display: flex; gap: 12px; align-items: center; padding: 11px 4px; border-bottom: 1px solid var(--bf-line); }
.bf-list li .t { flex: 1; min-width: 0; font-weight: 600; } .bf-list li .c { color: var(--bf-muted); font-size: .86rem; white-space: nowrap; }
.bf-vlist { position: relative; background: linear-gradient(160deg, var(--bf-surface), color-mix(in srgb, var(--bf-surface) 65%, var(--bf-bg))); border: 1px solid var(--bf-line); border-radius: var(--bf-r); padding: 6px 18px; margin: .2rem 0 1rem; }
.bf-vlist .bf-list li::before { content: ""; position: absolute; left: 15px; top: 0; bottom: 0; width: 4px; background: var(--bf-line-strong); }
.bf-vlist .bf-list li:first-child::before { top: var(--c, 50%); }
.bf-vlist .bf-list li:last-child::before { bottom: calc(100% - var(--c, 50%)); }
.bf-vlist .bf-list li:only-child::before { display: none; }
.bf-vlist ul.bf-list { border-top: 0; margin: 0 !important; padding: 0 !important; }
.bf-vlist .bf-list li { border-bottom: 0; padding: 9px 0; margin: 0 !important; gap: 14px; position: relative; }
.bf-vlist .stop { margin: 0; flex: none; width: 34px; height: 34px; font-size: .78rem; }

/* empty states */
.bf-empty { display: flex; flex-direction: column; align-items: center; text-align: center; gap: 4px; padding: 22px 16px;
            border: 2px dashed var(--bf-line-strong); border-radius: var(--bf-r); background: var(--bf-surface); margin: .4rem 0; }
.bf-empty svg { width: 34px; height: 34px; color: var(--bf-route); margin-bottom: 4px; }
.bf-empty b { font-size: 1.04rem; } .bf-empty span { color: var(--bf-muted); font-size: .9rem; max-width: 30rem; }

[data-testid="stHtml"]:has(#bf-tour-loader) { display: none; }   /* the tour's loader takes no room */

/* ---------- narrow screens ---------- */
@media (max-width: 900px) {
  .bf-kpis { grid-template-columns: repeat(2, minmax(0, 1fr)); } .bf-story { grid-template-columns: minmax(0, 1fr); }
  .bf-kpi:nth-child(3) { border-left: 0; padding-left: 0; }
}
@media (max-width: 700px) {
  .block-container { padding-left: 1rem; padding-right: 1rem; padding-top: 1.4rem; }
  [data-testid="stHorizontalBlock"] { flex-wrap: wrap !important; gap: .6rem !important; }
  [data-testid="stHorizontalBlock"] > [data-testid="stColumn"] { min-width: 100% !important; flex: 1 1 100% !important; }
  .bf-stepper i { max-width: 18px; margin: 0 3px; } .bf-st { font-size: 0; gap: 0; } .bf-st.now { font-size: .78rem; gap: 6px; }
  .bf-dark, .bf-panel { padding: 18px 16px; border-radius: 16px; }
  .bf-pstats { grid-template-columns: minmax(0, 1fr); }
  .bf-flow { flex-wrap: wrap; } .bf-flow .arrow { min-width: 30px; }
  .bf-list li { flex-wrap: wrap; } .bf-who th { width: 40%; }
  /* the decision list on a phone: stop on the left, title, then its status underneath */
  .bf-vlist { padding: 4px 14px; }
  .bf-vlist .bf-list li { display: grid; grid-template-columns: 34px minmax(0, 1fr); column-gap: 14px; row-gap: 6px; align-items: start; --c: 26px; }
  .bf-vlist .bf-list li .stop { grid-row: 1 / span 2; }
  .bf-vlist .bf-list li .t { grid-column: 2; }
  .bf-vlist .bf-list li .bf-pill { grid-column: 2; justify-self: start; }
  .bf-vlist .bf-list li .c { display: none; }
  /* the route turns vertical: the line runs down the left */
  .bf-route ol { grid-template-columns: minmax(0, 1fr); gap: 10px; }
  .bf-route ol::before { left: 15px; right: auto; top: 18px; bottom: 18px; width: 6px; height: auto; transform-origin: top;
                         animation: none; }
  .bf-route li { display: grid; grid-template-columns: 36px minmax(0, 1fr) auto; column-gap: 12px; align-items: center;
                 text-align: left; padding: 0; }
  .bf-route .stop { margin: 0; grid-row: span 2; }
  .bf-route .lines { grid-column: 3; grid-row: 1 / span 2; margin: 0; }
  .bf-route small { -webkit-line-clamp: 1; }
  .bf-route .cnt { display: none; }
}
@media (prefers-reduced-motion: reduce) {
  .stApp *, .stApp *::before, .stApp *::after { animation: none !important; transition: none !important; }
  .bf-win path { stroke-dashoffset: 0; }
}
</style>
"""

# The brand mark: two stops on one line, one filled (an explainer) and one open (the second, still to come).
_BRAND = """<div class="bf-brand"><svg viewBox="0 0 40 24" aria-hidden="true">
<rect x="0" y="9" width="40" height="6" rx="3" fill="var(--bf-route)"/>
<circle cx="12" cy="12" r="6.5" fill="var(--bf-ink)"/>
<circle cx="28" cy="12" r="5.4" fill="var(--bf-surface)" stroke="var(--bf-ink)" stroke-width="2.2"/>
</svg>BusFactor</div>"""

CSS = _CSS.replace("__FONTS__", palettes.FONT_URL).replace("__VARS__", palettes.css_vars())
BRAND = _BRAND
