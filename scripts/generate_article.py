import re
import anthropic
import os
import sys
import json
import random
from datetime import datetime

sys.path.insert(0, os.path.join(os.path.dirname(__file__)))
import seo_utils as su
import topic_picker
import article_guard

DOMAIN = "neetgov.com"
SITE_NAME = "NEETGov"

AUTHORS = ["Ananya Sharma", "Rohan Verma", "Priya Nair", "Arjun Mehta", "Sneha Iyer", "Karan Malhotra", "Divya Reddy", "Aditya Joshi"]

client = anthropic.Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])

topics = [
    "NEET 2027 exam date and official notification schedule",
    "How to crack NEET in 6 months: a government aspirant's study plan",
    "NEET eligibility criteria 2027: age limit, attempts, and qualifications",
    "Top government medical colleges in India with NEET cutoff ranks",
    "NEET Physics preparation: most important chapters from NCERT",
    "NEET Chemistry strategies: organic vs inorganic weightage analysis",
    "NEET Biology: how to cover all 38 chapters systematically",
    "AIIMS vs NEET: understanding the unified exam system",
    "Best coaching for NEET 2027: Padhle AIM720 vs competitors reviewed",
    "NEET mark vs rank analysis: how many marks needed for government seat",
    "NEET reservation policy explained: OBC, SC, ST, EWS seats",
    "State quota vs all India quota NEET seats: what you must know",
    "NEET correction window 2027: how to fix form errors",
    "NEET admit card download procedure and exam day rules",
    "How Padhle AIM720 batch helps government-seat aspirants succeed",
    "NEET PG vs NEET UG: key differences for aspiring doctors",
    "Mock test strategy for NEET: when and how many tests to attempt",
    "NEET 2025 answer key analysis and what it means for 2027 prep",
    "Government medical college fee structure vs private: the financial case",
    "NEET dropper strategy: how to improve 100+ marks in second attempt",
]

today = datetime.now().strftime("%Y-%m-%d")
topic = topic_picker.pick_topic(topics, SITE_NAME, DOMAIN)
author = random.choice(AUTHORS)

prompt = f"""Write a detailed, helpful article for a website called NEETGov.com which helps students prepare for NEET and get into government medical colleges. The article is about: {topic}

Requirements:
- Facts to keep right: NEET UG is a multiple-choice paper of 180 questions (4 marks for a right answer, minus 1 for a wrong one, 720 total); it has no long-answer or 'X-mark' questions. Subject split: Biology 90 questions (Botany 45, Zoology 45), Physics 45, Chemistry 45. The paper is 180 minutes long, so one minute per question on average, and calculators are not allowed. That is one minute for every subject (never write 4 minutes for a Chemistry question). Use only real NCERT chapter names (for example: enzymes are in Biomolecules, plant tissues are in Anatomy of Flowering Plants, seeds are in Morphology of Flowering Plants). Before you write a worked numerical example, solve it fully in private and pick numbers that come out clean; print only the finished solution, never your own checking or corrections. Right facts: uniform circular motion is in Motion in a Plane and banking of roads is in Laws of Motion; on a banked road friction acts along the slope, so with friction N cos A = mg + f sin A at the maximum speed; in a metal ion concentration cell Q = [dilute, anode] / [concentrated, cathode]; when the volume of a gas equilibrium is halved, every concentration ends up higher than before even though the equilibrium shifts; 2.3 g of ethanol burns to 4.4 g CO2 and 2.7 g H2O. Never state how many questions, marks or what percentage a chapter carries in NEET, and never write that toppers say something. Counselling facts (MCC 2026 bulletin): list choices in true order of preference, a dream college first costs nothing, and there is no limit on choices; unlocked choices are locked automatically; Freeze means keep the seat, Float means ask for an upgrade in the next round; Round 1 has free exit; PwD seats are a 5 percent horizontal reservation, not supernumerary; the All India Rank comes from marks, not from percentile; private college seats are filled by state authorities and deemed university seats by MCC. Name NCERT chapters, never number them (the numbers changed). Every question has one correct option only (no multi-select). NRI seats (MCC 2026 bulletin): deemed universities keep 15 percent NRI seats, filled by MCC from Round 1; state authorities fill NRI seats in private colleges; colleges never admit directly or by interview; never estimate course fees; a student who chooses Float keeps the earlier seat if no upgrade comes. Botany and Zoology together have 90 questions (45 each), never 90 for one of them, and every wrong answer costs 1 mark. Ethers with HI or HBr: with primary or secondary groups the smaller group becomes the halide (SN2), a tertiary group becomes the tertiary halide (SN1), and an alkyl aryl ether gives a phenol plus the alkyl halide; Markovnikov is not used here; CH3-O-CH2CH3 is methoxyethane. Phenol is a weaker acid than carbonic acid, so it gives no CO2 with NaHCO3; dilute HNO3 at 298 K gives o- and p-nitrophenol, concentrated HNO3 gives picric acid, bromine water gives 2,4,6-tribromophenol, bromine in CS2 gives monobromophenols. A chiral carbon needs four different groups: check each example (2-bromobutane is chiral, 2-bromopropane and 2-bromo-2-chloropropane are not). A dielectric slab is pulled into a capacitor whether the battery is connected or not. The A-band also contains the overlap with thin filaments. Hormones are in Chemical Coordination and Integration, oogenesis is in Human Reproduction. A state rank lists only candidates eligible and registered in that state, and being a smaller number than the All India Rank does not make a seat easier; an upgrade cancels the earlier seat; MCC Round 1 has free exit, Round 2 exit loses the security deposit, a joined Round 3 seat cannot be resigned; states set their own rules. In 2H2S + SO2, sulfur goes from -2 to 0 and hydrogen stays +1; a species that gains electrons is reduced. A change such as Fe2+ to Fe3+ is redox. A dominant trait is the one seen in the F1 of a pure-breeding cross; never say that the more common trait is dominant. RQ: carbohydrate 1, tripalmitin 0.7, protein about 0.9, malic acid 1.33, oxalic acid 4; an RQ of 0.85 is halfway between fat and carbohydrate. AUG is the start codon; never call UUG a start codon. In ethene each carbon forms three sigma bonds and one pi bond. Never write today's date as the exam date. Compton scattering, Davisson-Germer, radioactive decay and nuclear half-life are not in the NEET UG syllabus: do not teach them. In Chemical Kinetics, NCERT derives only zero-order and first-order integrated equations. The strand complementary to 5'-ATGC-3' is 3'-TACG-5', which is the same as 5'-GCAT-3' (never write 3'-GCAT-5'): when you reverse the order of the bases, swap the 5' and 3' labels too. Ecological succession is not in the NEET UG syllabus. Hydration of an alkyne gives a ketone, except ethyne, which gives ethanal. HBr adds to 3,3-dimethylbut-1-ene with a methyl shift to give 2-bromo-2,3-dimethylbutane. Exam day rules (NTA 2026 bulletin): entry 11:00 AM to 1:30 PM, exam 2:00 PM to 5:00 PM; pens, water bottles, snacks and watches are not allowed; the exact centre is printed on the admit card and is never changed; say that the 2027 rules may differ. Basicity in water (NCERT): methyl amines 2 deg > 1 deg > 3 deg > NH3, ethyl amines 2 deg > 3 deg > 1 deg > NH3; never write that primary amines are the most basic. Thiols and thioethers are not a unit in the syllabus. In a buffer the volume cancels in [A-]/[HA], so the mole ratio works directly. From rest with uniform acceleration, displacements in successive seconds are in the ratio 1:3:5:7. In oogenesis, meiosis I completes before ovulation and meiosis II only when a sperm enters. Meiosis stages are in the NCERT chapter Cell Cycle and Cell Division; immunity is in Human Health and Disease (four innate barriers: physical, physiological, cellular, cytokine). Never write that something appears in '1 in 4 questions' or 'almost every paper'. Describe Padhle AIM720 only as: two-way live classes, weekly mentor call, daily doubt support, weekly tests. Seat facts (NMC seat matrix, 18 Sept 2026, without AIIMS and JIPMER): 1,40,664 MBBS seats in 839 colleges, of which 64,121 are in 447 government colleges; government colleges have 50 to 250 seats each. The 15 percent AIQ applies to state government colleges; MCC also fills AIIMS, JIPMER and central university seats. Where NCERT gives a figure, use it (e.g. net 38 ATP per glucose) and mention newer estimates only as extra. Equal marks are separated by the NTA tie-break: Biology, then Chemistry, then Physics, then a lower proportion of wrong answers, and finally a random process (2026 bulletin). Do not claim experience or analysis you do not have (no 'after analysing years of papers', 'hundreds of students', 'tested every year'). NEET UG currently has no upper age limit and no cap on attempts; do not state an age limit. Do not invent dates, seat numbers, cutoffs, target scores or student counts, never promise guaranteed marks, guaranteed success or a 720/720 score, do not say what share of questions comes from a topic, and never claim that students cracked ranks or got results through Padhle or any coaching: if a number changes every year, say so and point students to the official NTA, MCC or NMC notices. Do not give a fixed number of questions per chapter or topic (no '8 to 12 questions from X'); say it usually carries a few questions and that it varies each year. More facts to keep right (29 Dec 2026): a cyanohydrin has both OH and C≡N on the same carbon; an enamine has C=C-N, not C=N; an imine from a primary amine is C=N-R with no H on N; aldehydes react faster than ketones for steric AND electronic reasons. A negative ΔH alone does not make a reaction spontaneous (ΔG does); for gases ΔH = ΔU + ΔngRT is in NCERT and can be asked. Compare solubility from Ksp directly only for salts of the same type; the power in Ksp is the number of ions, not the charge. The PCT reabsorbs 70 to 80 per cent of electrolytes and water (NCERT), and urea is partly reabsorbed. Fat never solidifies inside blood vessels. For unlike charges the zero-force point lies outside the pair, near the smaller charge; check that distances in a numerical fit the geometry. Write less-than and greater-than signs as &lt; and &gt; in HTML. Never say a method will answer 80 or 90 per cent of questions. The NEET UG 2027 bulletin, date and mode are not announced as of 29 Dec 2026: call any pattern the 2026 pattern. Statement-based, assertion-reason and match questions do appear, each with one correct option. More facts to keep right (30 Dec 2026): E2 is fastest for tertiary halides (3 deg > 2 deg > 1 deg) and a strong base with a tertiary halide gives mainly the alkene; a methyl carbon is not a primary carbon. [Fe(CN)6]4- is pale yellow, not colorless; d0 and d10 ions have no d-d color. Coordination isomers swap ligands between a complex cation and a complex anion ([Co(NH3)6][Cr(CN)6]); ionisation isomers are [Co(NH3)5(SO4)]Br and [Co(NH3)5Br]SO4. Chelates are more stable because replacing monodentate ligands by a chelating one raises the number of free particles. Pt2+ and Pd2+ are square planar even with Cl-. A nucleoside is base + sugar only; a nucleotide also has phosphate; replication is in Molecular Basis of Inheritance. In a concentration cell the net change is ion (concentrated) to ion (dilute), and it is a type of galvanic cell. Check every theoretical yield from moles (5.6 g Fe gives 16.25 g FeCl3). The Doppler effect is not in the NEET UG 2026 syllabus: do not teach it. A wrong answer is 1 mark below a blank and 5 marks below a right answer. Objections to the answer key are settled before the result. Never give example ranks for a mark (such as '600 marks = rank 5,000'). More facts to keep right (1 Jan 2027): variable oxidation states come from ns and (n-1)d electrons of similar energy; oxygen and fluorine stabilise high oxidation states, CO stabilises low ones; [Fe(CN)6]3- is not colorless. For a salt of a weak acid and a weak base, the solution is acidic if Ka > Kb and basic if Kb > Ka. Crystal structures (NaCl, CsCl, CaF2) are not in the syllabus. Ca3(PO4)2 is an A3B2 salt (Ksp = 108 s^5). Denaturation destroys secondary and tertiary structure and keeps the primary structure; it is often not reversible (boiled egg white). The Krebs cycle is in the matrix and the electron transport chain is on the inner mitochondrial membrane; a centriole is nine triplets with nothing in the centre (9+0); cellulose is not made in the Golgi; the nucleus has no working ribosomes; never write that lysosomes are absent from plants. One myosin cycle uses one ATP. NCERT breathing values: alveolar pO2 104, arterial 95, tissues 40 mmHg; vital capacity = TV + IRV + ERV, about 4000 to 4600 mL. Secondary amines give enamines directly; a base turns a cyanohydrin back into the ketone. Nitration of phenol is never at the meta position. HBr and 3,3-dimethylbut-1-ene: a secondary carbocation forms first, then a methyl shift. Gravitation is its own chapter; Earth loses hydrogen and helium but keeps nitrogen and oxygen. Freeze means keep the seat and is never a way to leave it; to leave a Round 1 seat a student simply does not join or resigns in time. MCC 2026 exit rules: Round 1 free exit; Round 2 the deposit is lost; Round 3 no resignation after joining. Never use words like 'stalling tactics' or 'game the system'. Reservation facts: MCC All India Quota counselling has one All India Rank list with category ranks (SC, ST, OBC-NCL, EWS, PwD); there is no national women's quota and no separate merit list for women. Any state-only rule must be named as state-specific and checked in that state's brochure. MCC is run by the DGHS (Ministry of Health), not by the NMC. Do not say a joined seat locks you in: exit and upgrade rules differ by round and by state, so tell students to check the current brochure.
- Write in a natural, conversational tone like a knowledgeable senior student or mentor
- 700 to 900 words of actual content
- No excessive hyphens or dashes in text
- No AI-sounding phrases like "delve into", "it is worth noting", "in conclusion", "furthermore"
- Include practical advice students can use today
- Mention the Padhle AIM720 batch (two-way live classes, weekly mentor call) once. Padhle runs this website, so call it 'our own course'. Never call it #1, best, top or recommended, never call the site independent, and do not state a fee, a refund promise or student results
- If you mention fees or living costs, call them rough estimates, make every total equal the sum of its parts, and tell students to check the official fee notice. The degree is MBBS.
- Do NOT compare coaching institutes or name other coaching brands. Comparison articles are written by hand from each provider's own page
- Write from the perspective that government medical seats are achievable with right preparation
- Before the coaching-highlight div, end the article body with an H2 'Frequently Asked Questions' section: 4-5 real student questions as H3 headings ending in '?', each followed by one <p> answer of 2-3 sentences
- Include exactly one summary table in the body (an HTML <table> with a <thead> header row and 3-6 rows), e.g. key terms vs meaning, formula vs use, or common mistake vs fix; style it inline: border-collapse:collapse; width:100%; cells with padding:8px and border:1px solid #ddd. Only facts you are sure of. If you add any <img>, give it a descriptive alt text
- Output ONLY the HTML starting from an <article> tag with this structure:

<article>
<h1>[Article Title]</h1>
[article body paragraphs using <p>, <h2>, <h3>, <ul>, <ol> tags as appropriate]
<div class="coaching-highlight">
<h3>Our Own Course: Padhle AIM720</h3>
<p>Padhle AIM720 is our own live online NEET course, with a weekly mentor call, daily doubt support and weekly tests. The current fee and refund terms are on the course page.</p>
<a href="https://neet.padhle.in" class="cta-btn">Book Free Demo Class</a>
</div>
</article>"""

message = article_guard.create(client, 
    model="claude-haiku-4-5-20251001",
    max_tokens=1500,
    messages=[{"role": "user", "content": prompt}]
)

article_html = message.content[0].text.strip()
# Remove markdown code fences (```html ... ```) the model sometimes wraps around its answer  # _strip_fences
article_html = re.sub(r"(?m)^[ \t]*```[a-zA-Z]*[ \t]*$\n?", "", article_html).strip()

# Build full page
slug = re.sub(r"[^a-z0-9]+", "-", topic.lower()).strip("-")[:60].strip("-")
filename = f"articles/{today}-{slug}.html"

page_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{topic} | NEETGov</title>
<meta name="description" content="Expert guidance on {topic} for NEET aspirants targeting government medical colleges.">
<link rel="canonical" href="https://neetgov.com/{filename}">
<style>
  body {{ margin: 0; font-family: -apple-system, "Segoe UI", Arial, sans-serif; color: #1a2233; background: #fff; line-height: 1.7; }}
  .container {{ max-width: 760px; margin: 0 auto; padding: 0 20px; }}
  .site-header {{ background: #0C1B33; padding: 18px 0; }}
  .site-header .container {{ display: flex; justify-content: space-between; align-items: center; }}
  .site-header .logo {{ color: #fff; font-weight: 700; font-size: 1.2rem; text-decoration: none; }}
  .site-header .logo span {{ color: #E8A020; }}
  .site-header nav a {{ color: rgba(255,255,255,0.8); text-decoration: none; margin-left: 18px; font-size: 0.92rem; }}
  .article-page {{ padding: 40px 20px 56px; }}
  .article-page h1 {{ color: #0C1B33; font-size: 1.8rem; margin-bottom: 6px; }}
  .article-meta {{ color: #6b7280; font-size: 0.85rem; margin-bottom: 24px; }}
  .article-page h2 {{ color: #0C1B33; font-size: 1.3rem; margin-top: 32px; }}
  .article-page h3 {{ color: #1A2F52; font-size: 1.05rem; }}
  .article-page p, .article-page li {{ color: #333d4f; font-size: 1.02rem; }}
  .coaching-highlight {{ background: #FFF6E0; border-left: 4px solid #E8A020; padding: 20px 24px; border-radius: 0 10px 10px 0; margin: 32px 0; }}
  .coaching-highlight h3 {{ margin-top: 0; color: #0C1B33; }}
  .cta-btn {{ display: inline-block; background: #E8A020; color: #0C1B33; padding: 10px 22px; border-radius: 8px; font-weight: 700; text-decoration: none; margin-top: 10px; }}
  .site-footer {{ background: #0C1B33; color: rgba(255,255,255,0.75); padding: 24px 0; margin-top: 40px; font-size: 0.88rem; }}
  .site-footer a {{ color: #E8A020; }}
</style>
</head>
<body>
<header class="site-header">
  <div class="container">
    <a href="/" class="logo">NEET<span>Gov</span></a>
    <nav><a href="/">Home</a> <a href="/articles/">Articles</a></nav>
  </div>
</header>
<main class="container article-page">
<p class="article-meta">By <a href="https://neet.padhle.in" style="color:#E8A020;text-decoration:none;font-weight:600;">{author}</a> &middot; Published on {today}</p>
{article_html}
</main>
<footer class="site-footer">
  <div class="container">
    <p>&copy; 2026 NEETGov.com | For NEET aspirants targeting government seats</p>
    <p><a href="https://neet.padhle.in">Padhle AIM720 Batch</a></p>
    <p>NEETGov.com is run by Padhle, an online coaching company. It is not an official NTA or government website.</p>
  </div>
</footer>
</body>
</html>"""

os.makedirs("articles", exist_ok=True)

url = f"https://{DOMAIN}/{filename}"
description = su.extract_description(page_html, topic)
category = su.guess_category(topic)

tagged_html = su.publish_article(
    article_html=page_html, site_name=SITE_NAME, domain=DOMAIN,
    canonical_url=url, title=topic, description=description,
    date_iso=today, category=category,
)

with open(filename, "w") as f:
    f.write(tagged_html)

print(f"Generated: {filename}")
print("SEO tags injected, manifest/sitemap/homepage/archive rebuilt")
