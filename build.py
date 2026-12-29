import json,html,pathlib
root=pathlib.Path(__file__).parent
# Content-addressed stylesheet prevents stale CSS after each GitHub Pages publish.
import hashlib
_style_bytes=(root/'assets/styles.css').read_bytes()
_style_hash=hashlib.sha1(('blob '+str(len(_style_bytes))).encode()+bytes([0])+_style_bytes).hexdigest()[:12]
style_asset='assets/styles-'+_style_hash+'.css'
(root/style_asset).write_bytes(_style_bytes)
# Unpack user-approved, original dashboard screenshots at build time.
# GitHub web uploads retain ZIP archives rather than extracting them.
import zipfile
archive=root/'almehwar_real_mockups.zip'
if archive.is_file():
 expected={f'assets/previews/almehwar-real/{name}.webp' for name in
           ('overview','monthly-report','content-intelligence','platforms','website-intelligence')}
 with zipfile.ZipFile(archive) as z:
  available={item.filename for item in z.infolist() if not item.is_dir()}
  if not expected.issubset(available):
   raise RuntimeError('Dashboard archive is missing approved screenshot files')
  for name in expected:
   target=root/name
   target.parent.mkdir(parents=True,exist_ok=True)
   target.write_bytes(z.read(name))
# WEDJAT original, user-supplied screenshots (not AI renders).
wedjat_archive=root/'wedjat_real_mockups.zip'
wedjat_ready=False
if wedjat_archive.is_file():
 wedjat_files={f'assets/previews/wedjat-real/{name}.webp' for name in
               ('landing','features','how-it-works','workspace')}
 with zipfile.ZipFile(wedjat_archive) as archive_file:
  available={item.filename for item in archive_file.infolist() if not item.is_dir()}
  if not wedjat_files.issubset(available):
   raise RuntimeError('WEDJAT image archive is incomplete; check ZIP contents.')
  for name in wedjat_files:
   target=root/name
   target.parent.mkdir(parents=True,exist_ok=True)
   target.write_bytes(archive_file.read(name))
 wedjat_ready=True
# Approved original screenshots of the AlMehwar outpatient clinics website.
clinics_archive=next((root/name for name in ('clinics_real_mockups.zip','clinics_mockups_github_upload.zip') if (root/name).is_file()),root/'clinics_real_mockups.zip')
clinics_ready=False
if clinics_archive.is_file():
 clinics_files={f'assets/previews/clinics-real/{name}.webp' for name in
                ('home-hero','specialties-grid','clinic-detail','booking-modal')}
 with zipfile.ZipFile(clinics_archive) as z:
  present={item.filename for item in z.infolist() if not item.is_dir()}
  if not clinics_files.issubset(present):
   raise RuntimeError('Clinics screenshots ZIP is missing required files')
  for name in clinics_files:
   dest=root/name
   dest.parent.mkdir(parents=True,exist_ok=True)
   dest.write_bytes(z.read(name))
 clinics_ready=True
projects=[
 dict(slug='identyra-studio',title='Identyra Studio',tag='EMPLOYEE ID AUTOMATION',category='Products',status='Product website & ID studio',summary='A branded employee ID and certificate service with a self-service card studio, Excel uploads and image preparation.',challenge='Preparing employee ID cards from spreadsheets and mixed photo files takes repetitive manual work.',solution='An end-to-end identity card workflow: configure the brand, import employee data and photos, review individual cards and export print-ready files.',role='Product concept, UX design, brand identity and AI-assisted implementation.',tools=['Product Website','Excel Import','Photo Processing','PNG / PDF Export'],features=['Arabic landing page with services and pricing','Company branding and logo upload','Employee spreadsheet and photo import','Card preview, photo adjustment and export'],color='mint',number='01',link='https://identyra-studio.vercel.app/business.html#faq'),
 dict(slug='almehwar-dashboard',title='AlMehwar Social Intelligence',tag='MARKETING ANALYTICS',category='Analytics',status='Internal project / anonymized showcase',summary='A real social intelligence command center integrating monthly reporting, platform performance, content analysis and decisions.',challenge='Performance data lived across different channels and reporting surfaces, making it difficult to compare trends consistently.',solution='A consolidated reporting environment for exploring social performance, website insights and campaign comparisons.',role='Analytics logic, dashboard architecture, reporting workflows and AI-assisted implementation.',tools=['Google Sheets','Apps Script','GA4','Search Console','APIs'],features=['Monthly Report and executive KPIs','Platforms and Content Intelligence','Comparisons and Competitors','Recommendations and Data Health'],color='cyan',number='02'),
 dict(slug='wedjat',title='WEDJAT',tag='INDEPENDENT PRODUCT',category='Products',status='Evolving product',summary='An agency operations and social intelligence workspace for clients, tasks, content calendars, campaigns and analytics.',challenge='Agencies need one place to coordinate client work, publishing and performance reporting without fragmented tools.',solution='An evolving agency workspace bringing together client management, task workflows, content planning and marketing intelligence.',role='Product direction, experience design and AI-assisted implementation.',tools=['Next.js','Vercel','Supabase','OAuth'],features=['Client and agency workflows','Tasks and content calendars','Campaign and reporting views','Product design iteration'],color='violet',number='03',link='https://wedjatapp.com'),
 dict(slug='clinics-landing-page',title='AlMehwar Clinics Schedule',tag='OUTPATIENT CLINICS',category='Web',status='Published clinics schedule',summary='A focused digital schedule for patients to explore outpatient clinics, specialties and doctors appointment information.',challenge='Printed or scattered outpatient schedules make it hard to find a specialty and the right doctor quickly.',solution='A focused, responsive outpatient timetable experience supporting specialty discovery and schedule browsing.',role='Page planning, schedule UX and AI-assisted web UI implementation.',tools=['Responsive UI','UX Design','Schedule Filtering'],features=['Outpatient clinic schedules','Specialty and doctor browsing','Clear timetable presentation','Mobile-friendly access'],color='mint',number='04',link='https://almehwar-clinics-mohamed-alaa4.vercel.app/#'),
 dict(slug='marketing-analytics',title='Content & Performance Operations',tag='SOCIAL MEDIA INTELLIGENCE',category='Analytics',status='Experience / Sample workflow',summary='Turning channel-level performance into structured insights for better content decisions.',challenge='High volumes of platform metrics can obscure the lessons behind content performance.',solution='Repeatable approaches to content evaluation, channel reporting and campaign analysis.',role='Social media operations, reporting and interpretation.',tools=['Meta Business Suite','TikTok Analytics','YouTube Analytics','Google Sheets'],features=['Content analysis','Platform comparisons','Competitor reporting','Actionable insights'],color='rose',number='05'),
 dict(slug='healthcare-intelligence-demo',title='ClarityOS — Marketing Intelligence',tag='CUSTOM ANALYTICS PRODUCT',category='Products',status='Independent interactive demo / synthetic data',summary='A rebrandable marketing intelligence dashboard based on the architecture of real reporting workflows, with entirely fictional demo data.',challenge='Marketing teams need a repeatable way to connect channel insights, evaluate content and organize next actions.',solution='A standalone, rebrandable interactive demonstration featuring monthly reporting, platforms, content analysis, website intelligence, comparisons and recommendations.',role='Product concept, workflow design and demo implementation informed by experience building marketing dashboards.',tools=['Interactive Web Demo','Synthetic Data','Marketing Analytics','Custom Branding'],features=['Monthly reports and platform intelligence','Content analysis and quality controls','Comparisons, competitors and recommendations','Brand customization and sample exports'],color='mint',number='06',link='https://clarityos-intelligence-demo.vercel.app'),
]
project_order = ['wedjat','almehwar-dashboard','identyra-studio','clinics-landing-page','marketing-analytics','healthcare-intelligence-demo']
projects.sort(key=lambda p:project_order.index(p['slug']))
for n,project in enumerate(projects,1): project['number']=f'{n:02d}'
# Hide the badge-generator case study for now; keep its original source assets untouched.
import shutil
shutil.rmtree(root/'work'/'badge-generator',ignore_errors=True)
(root/'projects.json').write_text(json.dumps(projects,indent=2),encoding='utf-8')
config={'name':'Mohamed Alaa','title':'Marketing Technology & AI Solutions Specialist','email':'','whatsapp':'','linkedin':'','github':'','availability':True,'siteUrl':'','formEndpoint':''}
if not (root/'site.config.json').exists():
 (root/'site.config.json').write_text(json.dumps(config,indent=2),encoding='utf-8')
config=json.loads((root/'site.config.json').read_text(encoding='utf-8'))
def e(s):return html.escape(str(s),quote=True)
def visual(p,large=False):
 return f'''<div class="project-art art-{p['color']} {'project-art-large' if large else ''}" aria-hidden="true"><div class="art-top"><span class="art-dots"><i></i><i></i><i></i></span><span>INTELLIGENCE / {p['number']}</span></div><div class="art-interface"><div class="art-rail"><b></b><b></b><b></b><b></b></div><div class="art-main"><div class="art-lines"><span></span><span></span></div><div class="art-stats"><div><small>INSIGHT</small><strong>↗</strong></div><div><small>ANALYSIS</small><strong>◎</strong></div><div><small>SYSTEM</small><strong>⌁</strong></div></div><svg viewBox="0 0 360 140" preserveAspectRatio="none"><defs><linearGradient id="fill-{p['number']}" x1="0" x2="0" y1="0" y2="1"><stop stop-color="currentColor" stop-opacity=".27"/><stop offset="1" stop-color="currentColor" stop-opacity="0"/></linearGradient></defs><path d="M0 115 C40 110 38 50 86 78 S146 125 189 68 244 89 284 35 327 62 360 14 L360 140 L0 140Z" fill="url(#fill-{p['number']})"/><path d="M0 115 C40 110 38 50 86 78 S146 125 189 68 244 89 284 35 327 62 360 14" fill="none" stroke="currentColor" stroke-width="3"/></svg><div class="art-bottom"><span></span><span></span><span></span></div></div></div></div>'''
def head(title,description,depth=0):
 prefix='../'*depth
 return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="theme-color" content="#080e18"><meta name="description" content="{e(description)}"><title>{e(title)} | Mohamed Alaa</title><link rel="icon" type="image/svg+xml" href="{prefix}assets/favicon.svg"><link rel="stylesheet" href="{prefix}{style_asset}"><meta property="og:type" content="website"><meta property="og:title" content="{e(title)} | Mohamed Alaa"><meta property="og:description" content="{e(description)}"><meta property="og:image" content="{prefix}assets/og.svg"><script defer src="{prefix}assets/site.js"></script></head><body>'''
def header(depth=0):
 prefix='../'*depth
 return f'''<header class="nav-wrap"><nav class="nav container" aria-label="Main navigation"><a class="brand" href="{prefix}index.html" aria-label="Mohamed Alaa home"><img class="ma-logo" src="{prefix}assets/ma-mark.svg" alt="" width="46" height="34"><span class="brand-name">MOHAMED ALAA<small>MARKETING × TECHNOLOGY</small></span></a><button class="menu-toggle" type="button" aria-label="Toggle menu" aria-expanded="false" aria-controls="nav-links"><span></span><span></span><span></span></button><div class="nav-links" id="nav-links"><a href="{prefix}index.html#home">Home</a><a href="{prefix}index.html#about">About</a><a href="{prefix}index.html#work">Work</a><a href="{prefix}index.html#contact">Contact</a></div></nav></header>'''
def footer(depth=0):
 prefix='../'*depth
 return f'''<footer class="footer"><div class="container footer-inner"><a class="footer-brand" href="{prefix}index.html" aria-label="Mohamed Alaa"><img class="ma-logo" src="{prefix}assets/ma-mark.svg" alt="" width="46" height="34"></a><span>Independent thinking. Practical solutions.</span><span>© 2026 Mohamed Alaa</span><a href="#top">Back to top ↑</a></div></footer></body></html>'''
def preview_path(p):
 if p['slug']=='almehwar-dashboard': return 'assets/previews/almehwar-real/overview.webp'
 if p['slug']=='wedjat' and wedjat_ready: return 'assets/previews/wedjat-real/landing.webp'
 if p['slug']=='clinics-landing-page' and clinics_ready: return 'assets/previews/clinics-real/home-hero.webp'
 ext='avif' if p['slug']=='identyra-studio' else 'svg'
 return 'assets/previews/'+p['slug']+'.'+ext
card_summaries={
 'wedjat':'A social intelligence workspace for marketing analytics, recommendations and team workflows.',
 'almehwar-dashboard':'An anonymized showcase of social media reporting and performance analysis.',
 'identyra-studio':'A studio for creating employee ID cards and certificates from spreadsheets and photos.',
 'clinics-landing-page':'A digital schedule for exploring outpatient clinics, specialties and doctors.',
 'marketing-analytics':'A practical workflow for content analysis and performance reporting.',
 'healthcare-intelligence-demo':'An interactive marketing intelligence dashboard demo with fictional data.'
}
def projectcard(p):
 return f'''<a class="project-card" data-category="{p['category']}" href="work/{p['slug']}/"><div class="project-card-art"><img src="{preview_path(p)}" alt="{e('Actual Identyra Studio website collage' if p['slug']=='identyra-studio' else 'Illustrative demo preview of '+p['title'])}" loading="lazy" style="width:100%;height:100%;object-fit:cover;display:block"/></div><div class="project-card-info project-card-simple"><h3>{e(p['title'])}</h3><p>{e(card_summaries.get(p['slug'],p['summary']))}</p></div></a>'''
services=[
 [
  "01",
  "radar",
  "Social Media Analytics & Strategy",
  "Understand what makes content perform.",
  "Channel audits, content planning, performance analysis and practical strategy recommendations."
 ],
 [
  "02",
  "blocks",
  "AI-Assisted Digital Solutions",
  "Turn business needs into useful tools.",
  "AI-assisted product concepts, internal interfaces, workflow utilities and practical digital prototypes."
 ],
 [
  "03",
  "chart",
  "Marketing Dashboards & Reporting",
  "Make data easier to understand.",
  "Data analysis, KPI dashboards, campaign comparisons, recurring reports and Google Sheets workflows."
 ],
 [
  "04",
  "workflow",
  "AI & Workflow Automation",
  "Simplify recurring tasks.",
  "Lightweight workflow prototypes, reporting automation, data synchronization and AI-assisted summaries."
 ],
 [
  "05",
  "target",
  "Paid Ads & Campaign Support",
  "Support smarter campaign decisions.",
  "Basic campaign setup support, ad performance tracking and reporting on key metrics."
 ],
 [
  "06",
  "film",
  "Basic Video Editing & Design",
  "Prepare practical creative assets.",
  "Simple social media visuals, short-form video edits and basic Adobe creative workflows."
 ]
]
icon_paths=[
 "<circle cx=\"12\" cy=\"12\" r=\"9\"/><circle cx=\"12\" cy=\"12\" r=\"5\"/><path d=\"m12 12 7-7M12 3v3m9 6h-3\"/>",
 "<rect x=\"3\" y=\"3\" width=\"8\" height=\"8\" rx=\"2\"/><rect x=\"13\" y=\"13\" width=\"8\" height=\"8\" rx=\"2\"/><path d=\"M13 7h8m-4-4v8M3 17h8m-4-4v8\"/>",
 "<path d=\"M4 19V5m0 14h16\"/><path d=\"m7 14 4-4 3 3 5-7\"/><path d=\"M15 6h4v4\"/>",
 "<rect x=\"3\" y=\"3\" width=\"6\" height=\"6\" rx=\"1.5\"/><rect x=\"15\" y=\"15\" width=\"6\" height=\"6\" rx=\"1.5\"/><path d=\"M9 6h6a3 3 0 0 1 3 3v6M6 9v6a3 3 0 0 0 3 3h6\"/>",
 "<circle cx=\"12\" cy=\"12\" r=\"9\"/><circle cx=\"12\" cy=\"12\" r=\"5\"/><circle cx=\"12\" cy=\"12\" r=\"1.5\"/><path d=\"m16 8 5-5\"/>",
 "<rect x=\"3\" y=\"5\" width=\"18\" height=\"14\" rx=\"2\"/><path d=\"m10 9 5 3-5 3zM6 5v14m12-14v14\"/>"
]
service_icons=['<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.65" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'+path+'</svg>' for path in icon_paths]
def contact_anchor(key,label,url):
 if not url: return ''
 external=' target="_blank" rel="noopener noreferrer"' if url.startswith('https://') else ''
 return f'<a class="contact-link" data-contact="{key}" href="{e(url)}"{external}>{label} <span aria-hidden="true">↗</span></a>'
contact_urls={'email':'mailto:'+config['email'] if config.get('email') else '', 'whatsapp':'https://wa.me/'+''.join(x for x in config.get('whatsapp','') if x.isdigit()) if config.get('whatsapp') else '', 'linkedin':config.get('linkedin','') if config.get('linkedin','').startswith('https://') else ''}
contact_links=''.join(contact_anchor(key,label,contact_urls[key]) for key,label in [('email','Email'),('whatsapp','WhatsApp'),('linkedin','LinkedIn')])
contact_status='Prepare an inquiry in your email app. Nothing is sent until you confirm it.' if config.get('email') and not config.get('formEndpoint') else 'Complete the fields to prepare your inquiry.'
service_html=''.join(f'''<article class="service-card"><div class="service-card-top"><span class="service-symbol">{service_icons[i]}</span><span class="service-number">{x[0]}</span></div><h3>{x[2]}</h3><strong>{x[3]}</strong><p>{x[4]}</p><a href="#contact">Discuss a project <span aria-hidden="true">↗</span></a></article>''' for i,x in enumerate(services))
home_style_v3 = '''<style id="mohamed-profile-v2">
@media(min-width:801px){.nav{display:grid;grid-template-columns:1fr auto 1fr}.nav-links{justify-self:center}.nav .menu-toggle{display:none}}@media(max-width:800px){.nav{display:flex;justify-content:space-between}}
.portfolio-flow{background:radial-gradient(ellipse at 0% 20%,#39275565 0%,transparent 40%),radial-gradient(ellipse at 100% 63%,#2a285866,transparent 48%),#141322}
.personal-about{padding-block:84px 85px;position:relative}.legacy-anchor{position:absolute;top:0}.personal-heading{text-align:center;margin:0 0 32px}.personal-heading h2{font:800 clamp(43px,6vw,78px)/1.04 Manrope,Arial,sans-serif;letter-spacing:-.055em;margin:0;color:#f0eaf9}.personal-heading h2 em{font-style:normal;color:#c3a7ff}
.personal-intro{text-align:center;max-width:820px;margin:0 auto 35px}.personal-intro .hello{font:800 clamp(24px,3.4vw,39px)/1.2 Manrope,Arial,sans-serif;letter-spacing:-.04em;color:#f4efff;margin:0 0 9px}.personal-intro h3{font:700 clamp(15px,2vw,23px)/1.45 Manrope,Arial,sans-serif;color:#cdb8f9;margin:0 0 17px;letter-spacing:-.02em}.personal-intro p:not(.hello){font-size:17px;line-height:1.8;color:#c2bbd0;margin:0 auto;max-width:700px}
.platforms-row{display:flex;flex-wrap:wrap;justify-content:center;gap:12px;margin:0 auto 45px}.platform-pill{display:flex;align-items:center;gap:8px;border:1px solid #bfa4ff26;border-radius:12px;padding:11px 15px;background:#211c31dd;color:#e8e1f5;font-size:13px;font-weight:600}.platform-icon{width:25px;height:25px;color:var(--platform-color);display:grid;place-items:center}.platform-icon svg{width:24px;height:24px}
.competency-grid{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:14px}.competency{padding:20px 16px;border:1px solid #bfa4ff28;border-radius:16px;background:linear-gradient(150deg,#2b213ddc,#191727f5);min-width:0;box-shadow:0 12px 35px #08061240}.competency-icon{display:grid;place-items:center;width:43px;height:43px;color:#c9b2ff;border:1px solid #bfa4ff39;background:#8b5cf62a;border-radius:12px;margin-bottom:16px}.competency-icon svg{width:25px;height:25px}.competency h3{font:700 17px/1.25 Manrope,Arial,sans-serif;color:#f3edf9;margin:0 0 9px;letter-spacing:-.03em}.competency p{font-size:13px;line-height:1.6;color:#c2bacf;margin:0}
.personal-contact{text-align:center;padding-block:82px 100px}.personal-contact>p{color:#c4b9d4;margin:-15px 0 32px;font-size:17px}.personal-contacts{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));max-width:770px;gap:18px;margin:0 auto}.personal-contact-card{display:flex;align-items:center;flex-direction:column;justify-content:center;gap:15px;padding:28px 15px;border:1px solid #bfa4ff33;border-radius:17px;background:linear-gradient(150deg,#272034ed,#171524ed);color:#f4efff;transition:transform .2s ease,border-color .2s ease}.personal-contact-card:hover,.personal-contact-card:focus-visible{transform:translateY(-3px);border-color:#c4a5ff}.personal-contact-icon{width:52px;height:52px;display:grid;place-items:center;border-radius:14px;background:#8e68d325;color:#d6bbff}.personal-contact-icon svg{width:31px;height:31px}.personal-contact-icon.whatsapp{color:#55dc91}.personal-contact-icon.linkedin{color:#85bdff}.personal-contact-card strong{font:700 19px Manrope,Arial,sans-serif}
@media(max-width:1050px){.competency-grid{grid-template-columns:repeat(3,minmax(0,1fr))}}@media(max-width:760px){.personal-about{padding-block:56px 65px}.personal-intro p:not(.hello){font-size:15px}.personal-heading{margin-bottom:23px}.platforms-row{gap:8px;margin-bottom:26px}.platform-pill{padding:9px 10px;font-size:11px}.platform-icon{width:20px;height:20px}.platform-icon svg{width:20px;height:20px}.competency-grid{grid-template-columns:repeat(2,minmax(0,1fr));gap:11px}.competency{padding:16px 13px}.competency h3{font-size:14px}.competency p{font-size:12px}.personal-contact{padding-block:62px 70px}.personal-contacts{gap:10px}.personal-contact-card{padding:17px 7px;gap:10px}.personal-contact-icon{width:42px;height:42px}.personal-contact-icon svg{width:26px;height:26px}.personal-contact-card strong{font-size:14px}}
@media(max-width:350px){.competency-grid{grid-template-columns:1fr}.personal-contact-card strong{font-size:12px}}
</style>
<style id="mohamed-background-v3">
.portfolio-flow{background:linear-gradient(180deg,#141322 0px,#14132200 150px),url("assets/marketing-background.svg") center top/100% auto repeat-y,#101024}
.personal-contacts{grid-template-columns:repeat(4,minmax(0,1fr));max-width:920px}.personal-contact-icon.instagram{color:#eea6d2}
@media(max-width:760px){.portfolio-flow{background:linear-gradient(180deg,#141322 0px,#14132200 130px),linear-gradient(90deg,#10102440,transparent 28%,transparent 72%,#10102440),url("assets/marketing-background.svg") center top/100% auto repeat-y,#101024}.personal-contacts{grid-template-columns:repeat(2,minmax(0,1fr));max-width:360px}}
</style>
<style id="mohamed-seam-v4">
.hero.hero-wide{border-bottom:0!important;box-shadow:none}
.hero.hero-wide::after{content:"";position:absolute;left:0;right:0;bottom:-1px;height:clamp(115px,13vw,190px);z-index:2;pointer-events:none;background:linear-gradient(180deg,rgba(20,19,34,0) 0%,rgba(20,19,34,.35) 38%,#141322 100%)}
.portfolio-flow{background:linear-gradient(180deg,#141322 0,#141322 22px,#14132200 220px),url("assets/marketing-background.svg") center top/100% auto repeat-y,#101024;border-top:0;box-shadow:none}
.personal-about{border-top:0!important}
@media(max-width:760px){.hero.hero-wide::after{height:85px}.portfolio-flow{background:linear-gradient(180deg,#141322 0,#141322 14px,#14132200 140px),linear-gradient(90deg,#10102440,transparent 28%,transparent 72%,#10102440),url("assets/marketing-background.svg") center top/100% auto repeat-y,#101024}}
</style>
<style id="mohamed-simple-cards-v5">.project-card-info.project-card-simple{text-align:center;display:flex;align-items:center;flex-direction:column;justify-content:center;min-height:132px;gap:10px;padding:23px 18px 25px}.project-card-info.project-card-simple h3{font-family:Manrope,Arial,sans-serif;font-size:clamp(19px,2.1vw,27px);font-weight:800;display:block;color:#f3ecff;line-height:1.19;letter-spacing:-.035em;margin:0}.project-card-info.project-card-simple p{font-size:14px;line-height:1.6;max-width:360px;margin:0 auto;color:#c6bed5}@media(max-width:760px){.project-card-info.project-card-simple{min-height:107px;padding:20px 14px}.project-card-info.project-card-simple p{font-size:13px}}</style>
<style id="mohamed-hero-clean-v6">.hero-wide .hero-copy .hero-description{margin-bottom:0}@media(min-width:761px){.hero-wide .hero-copy{bottom:10%}}@media(max-width:760px){.hero-wide .hero-copy .hero-description{margin-bottom:0}}</style>'''
home=head('Marketing Technology & AI Solutions Specialist','Dashboards, automation, marketing analytics and better digital experiences built by Mohamed Alaa.').replace('</head>',home_style_v3+'</head>')+header()+'''
<main id="top"><section id="home" class="hero hero-editorial hero-wide">
<div class="hero-content"><h1><span class="hero-word">Mohamed Alaa</span></h1>
<div class="hero-copy"><h2 class="hero-role">Digital Marketing, MarTech<br><em>&amp; AI Solutions</em></h2>
<p class="hero-description">I build dashboards, digital tools and smarter workflows that make business simpler.</p>
</div>
</div><img class="hero-foreground" src="assets/mohamed-hero-foreground.svg" width="980" height="941" alt="Mohamed Alaa" fetchpriority="high" decoding="async"></section>
<div class="portfolio-flow"><section id="about" class="section container personal-about"><span id="services" class="legacy-anchor" aria-hidden="true"></span><div class="personal-heading"><h2>About <em>Me</em></h2></div><div class="personal-intro"><p class="hello">Hello, I'm Mohamed Alaa.</p><h3>Social Media Specialist · Digital Marketing, MarTech &amp; AI Solutions</h3><p>I work at the intersection of social media, marketing analytics and technology. At AlMehwar Hospital, I support content planning, channel performance and reporting. I also build practical marketing dashboards, AI-assisted tools and automation workflows that make everyday work more organized and measurable.</p></div><div class="platforms-row" aria-label="Social media platforms"><div class="platform-pill" style="--platform-color:#7caaff"><span class="platform-icon"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M14 21v-8h2.8l.5-3H14V8c0-.9.3-1.4 1.6-1.4H17V4a18 18 0 0 0-2.4-.2C11.9 3.8 10 5.4 10 8.4V10H7.5v3H10v8Z"/></svg></span><span>Facebook</span></div><div class="platform-pill" style="--platform-color:#f0a5d1"><span class="platform-icon"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.2" cy="6.8" r=".7" fill="currentColor"/></svg></span><span>Instagram</span></div><div class="platform-pill" style="--platform-color:#9eeef0"><span class="platform-icon"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M15 3c.5 3 2 4.5 5 5v3c-1.8 0-3.4-.6-5-1.6V16a5.5 5.5 0 1 1-5.5-5.5v3a2.5 2.5 0 1 0 2.5 2.5V3Z"/></svg></span><span>TikTok</span></div><div class="platform-pill" style="--platform-color:#ff7777"><span class="platform-icon"><svg viewBox="0 0 24 24"><rect x="2" y="5" width="20" height="14" rx="4" fill="currentColor"/><path d="m10 9 5 3-5 3Z" fill="#171423"/></svg></span><span>YouTube</span></div><div class="platform-pill" style="--platform-color:#80b7f3"><span class="platform-icon"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><circle cx="5" cy="5" r="2"/><path d="M3.4 9h3.2v12H3.4ZM10 9h3v1.8c.8-1.4 2.1-2.1 3.9-2.1 3 0 4.3 1.9 4.3 5.1V21H18v-6.6c0-1.8-.55-2.7-2.1-2.7-1.75 0-2.7 1.1-2.7 3V21H10Z"/></svg></span><span>LinkedIn</span></div></div><div class="competency-grid"><article class="competency"><span class="competency-icon"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="3" width="8" height="8" rx="2"/><rect x="13" y="3" width="8" height="8" rx="2"/><rect x="3" y="13" width="8" height="8" rx="2"/><path d="M13 17h8m-4-4v8"/></svg></span><h3>Social Media Management</h3><p>Content planning, publishing and channel performance.</p></article><article class="competency"><span class="competency-icon"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 3v18h18M7 15l4-5 4 3 5-7m-4 0h4v4"/></svg></span><h3>Data & Marketing Analysis</h3><p>KPIs, performance insights and practical recommendations.</p></article><article class="competency"><span class="competency-icon"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="2"/><path d="M3 8h18M9 8v13M12 17v-4m4 4v-7m3 7v-3"/></svg></span><h3>Dashboards & Reporting</h3><p>Build useful dashboards and recurring reports.</p></article><article class="competency"><span class="competency-icon"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 2l2.5 6.5L21 11l-6.5 2.5L12 20l-2.5-6.5L3 11l6.5-2.5L12 2Z"/><path d="M19 2v4m-2-2h4M5 17v4m-2-2h4"/></svg></span><h3>AI-Assisted Solutions</h3><p>Practical digital tools and AI-assisted analysis.</p></article><article class="competency"><span class="competency-icon"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="3" width="6" height="6" rx="1.5"/><rect x="15" y="15" width="6" height="6" rx="1.5"/><path d="M9 6h6a3 3 0 0 1 3 3v6M6 9v6a3 3 0 0 0 3 3h6"/></svg></span><h3>Workflow Automation</h3><p>Simplify repetitive tasks and connect data workflows.</p></article></div></section>
<section id="work" class="section work-section"><div class="container"><div class="section-head"><div><h2>Selected work.<br><em>Real solutions.</em></h2></div></div><div class="filters" aria-label="Filter projects"><button class="filter active" type="button" data-filter="All" aria-pressed="true">All Work</button><button class="filter" type="button" data-filter="Analytics" aria-pressed="false">Analytics</button><button class="filter" type="button" data-filter="Products" aria-pressed="false">Products</button><button class="filter" type="button" data-filter="Web" aria-pressed="false">Web</button><button class="filter" type="button" data-filter="Tools" aria-pressed="false">Tools</button></div><div class="project-grid">'''+''.join(projectcard(p) for p in projects)+'''</div></div></section>

<section id="contact" class="section container personal-contact"><div class="personal-heading"><h2>Contact</h2></div><p>Let's connect.</p><div class="personal-contacts"><a class="personal-contact-card" data-contact="email" href="mailto:mohamedalaa88998@gmail.com" ><span class="personal-contact-icon email"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m4 7 8 6 8-6"/></svg></span><strong>Email</strong></a><a class="personal-contact-card" data-contact="whatsapp" href="https://wa.me/201009514823" target="_blank" rel="noopener noreferrer"><span class="personal-contact-icon whatsapp"><svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M20.6 12a8.6 8.6 0 0 1-12.7 7.55L3 21l1.42-4.67A8.6 8.6 0 1 1 20.6 12Z" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"/><path d="M8.1 7.5c.25-.35.6-.35.85-.3l1 2.1c.1.25-.2.65-.6 1.05.75 1.6 1.95 2.8 3.55 3.5.4-.45.8-.85 1.05-.7l2.15 1.05c.25.15.25.6.05.9-.35.8-1.15 1.25-2.0 1.1-2.9-.35-6.35-3.8-6.8-6.7-.15-.8.25-1.65.75-2Z" fill="currentColor"/></svg></span><strong>WhatsApp</strong></a><a class="personal-contact-card" data-contact="linkedin" href="https://www.linkedin.com/in/mohamed-alaa-136379324/" target="_blank" rel="noopener noreferrer"><span class="personal-contact-icon linkedin"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><circle cx="5" cy="5" r="2"/><path d="M3.4 9h3.2v12H3.4ZM10 9h3v1.8c.8-1.4 2.1-2.1 3.9-2.1 3 0 4.3 1.9 4.3 5.1V21H18v-6.6c0-1.8-.55-2.7-2.1-2.7-1.75 0-2.7 1.1-2.7 3V21H10Z"/></svg></span><strong>LinkedIn</strong></a><a class="personal-contact-card" data-contact="instagram" href="https://www.instagram.com/muhamedalaa_1/" target="_blank" rel="noopener noreferrer"><span class="personal-contact-icon instagram"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.2" cy="6.8" r=".7" fill="currentColor"/></svg></span><strong>Instagram</strong></a></div></section></div></main>'''+footer()
(root/'index.html').write_text(home,encoding='utf-8')
def demo_gallery(p):
 if p['slug']=='clinics-landing-page' and clinics_ready:
  pages=[('specialties-grid','Specialties & Clinics'),('clinic-detail','Doctors & Schedules'),('booking-modal','Appointment Booking Flow')]
  figures=''.join('<figure><img loading="lazy" src="../../assets/previews/clinics-real/'+name+'.webp" alt="Original clinics interface screenshot — '+label+'"><figcaption>'+label+'</figcaption></figure>' for name,label in pages)
  return '<section class="case-gallery" aria-label="Actual outpatient clinics website screenshots"><h2>Explore the clinics experience</h2><p>Original screenshots from the outpatient clinics website, presented within a consistent browser frame.</p><div class="case-gallery-grid">'+figures+'</div></section>'
 if p['slug']=='wedjat' and wedjat_ready:
  pages=[('features','Platform Features'),('how-it-works','How It Works'),('workspace','Actual Workspace — private labels concealed')]
  figures=''.join('<figure><img loading="lazy" src="../../assets/previews/wedjat-real/'+name+'.webp" alt="Real WEDJAT screenshot: '+label+'"><figcaption>'+label+'</figcaption></figure>' for name,label in pages)
  return '<section class="case-gallery" aria-label="WEDJAT real screenshots"><h2>Inside WEDJAT</h2><p>Original product screenshots presented within a fixed browser frame. Some internal labels are obscured for privacy.</p><div class="case-gallery-grid">'+figures+'</div></section>'
 if p['slug']!='almehwar-dashboard': return ''
 return '''<section class="case-gallery" aria-label="Dashboard screenshots"><h2>Inside the dashboard</h2><p>Actual screenshots of the supplied synthetic-data demonstration, shown inside consistent browser frames.</p><div class="case-gallery-grid"><figure><img loading="lazy" src="../../assets/previews/almehwar-real/monthly-report.webp" alt="Monthly Report demo screenshot" ><figcaption>Monthly Report</figcaption></figure><figure><img loading="lazy" src="../../assets/previews/almehwar-real/content-intelligence.webp" alt="Content Intelligence demo screenshot" ><figcaption>Content Intelligence</figcaption></figure><figure><img loading="lazy" src="../../assets/previews/almehwar-real/platforms.webp" alt="Platforms demo screenshot" ><figcaption>Platforms</figcaption></figure><figure><img loading="lazy" src="../../assets/previews/almehwar-real/website-intelligence.webp" alt="Website Intelligence demo screenshot" ><figcaption>Website Intelligence</figcaption></figure></div></section>'''
for p in projects:
 d=root/'work'/p['slug'];d.mkdir(parents=True,exist_ok=True)
 items=''.join(f'<span>{e(t)}</span>' for t in p['tools']); feats=''.join(f'<li><span>↗</span>{e(t)}</li>' for t in p['features'])
 ext=f'<a class="btn btn-outline" href="{e(p["link"])}" target="_blank" rel="noopener noreferrer">{"Open interactive demo" if p["slug"] == "healthcare-intelligence-demo" else "Visit product website"} ↗</a>' if p.get('link') else ''
 page=head(p['title'],p['summary'],2)+header(2)+f'''<main id="top"><section class="case-hero container"><a class="back-link" href="../../index.html#work">← Back to all projects</a><div class="case-meta"><span>{e(p['tag'])}</span><span>{e(p['status'])}</span></div><h1>{e(p['title'])}<span class="period">.</span></h1><p>{e(p['summary'])}</p><div class="case-hero-art"><img src="../../{preview_path(p)}" alt="{e('Actual Identyra Studio website collage' if p['slug']=='identyra-studio' else 'Illustrative demo interface for '+p['title'])}" loading="eager" style="width:100%;height:auto;display:block;border-radius:15px"/></div><p class="case-disclaimer">{'Actual Identyra Studio screenshots supplied by the project owner; no private employee records.' if p['slug']=='identyra-studio' else 'DEMO VERSION — Representative interface illustration using fictional sample data only. No real business, employee, or patient data is shown.'}</p>{demo_gallery(p)}</section><section class="case-content container"><div class="case-sidebar"><p class="eyebrow"><span class="eyebrow-line"></span> PROJECT {p['number']}</p><h3>Overview</h3><div class="tool-tags">{items}</div></div><div class="case-story"><div class="case-block"><span>01 / THE CHALLENGE</span><h2>The problem.</h2><p>{e(p['challenge'])}</p></div><div class="case-block"><span>02 / THE APPROACH</span><h2>The solution.</h2><p>{e(p['solution'])}</p></div><div class="case-block"><span>03 / MY CONTRIBUTION</span><h2>What I worked on.</h2><p>{e(p['role'])}</p></div><div class="case-block"><span>04 / THE EXPERIENCE</span><h2>Key areas.</h2><ul class="feature-list">{feats}</ul></div><div class="case-block"><span>05 / OUTCOME & LEARNINGS</span><h2>What matters.</h2><p>This case study focuses on the workflow and design approach. Demo visualizations use fictional data. Quantitative outcomes and feature availability are not claimed without independent verification. Iteration and user feedback continue to shape how the solution evolves.</p>{ext}</div></div></section><section class="next-project container"><p class="eyebrow"><span class="eyebrow-line"></span> KEEP EXPLORING</p><a href="../{projects[(projects.index(p)+1)%len(projects)]['slug']}/">Next project <span>{e(projects[(projects.index(p)+1)%len(projects)]['title'])} ↗</span></a></section><section class="case-cta container"><h2>Working on something similar?</h2><a class="btn btn-primary" href="../../index.html#contact">Let's discuss it ↗</a></section></main>'''+footer(2)
 (d/'index.html').write_text(page,encoding='utf-8')
(root/'404.html').write_text(head('Page Not Found','The page you requested could not be found.')+header()+'''<main class="notfound container"><p class="eyebrow">404 / NOT FOUND</p><h1>Lost in the data?</h1><p>This page isn't here. Let's get you back to the good stuff.</p><a class="btn btn-primary" href="./index.html">Go home ↗</a></main>'''+footer(),encoding='utf-8')
(root/'robots.txt').write_text('User-agent: *\nAllow: /\n',encoding='utf-8')
(root/'.nojekyll').write_text('',encoding='utf-8')
# Generate canonical URLs and sitemap only after a verified public site URL is configured.
config=json.loads((root/'site.config.json').read_text(encoding='utf-8'))
base=config.get('siteUrl','').strip().rstrip('/')
if base.startswith('https://'):
 from xml.sax.saxutils import escape as xml_escape
 urls=['/',*['/work/'+p['slug']+'/' for p in projects]]
 entries=[]
 for url in urls:
  file=root/'index.html' if url=='/' else root/url.lstrip('/')/'index.html'
  if file.exists():
   content=file.read_text(encoding='utf-8')
   canonical=base+url
   content=content.replace('</head>',f'<link rel="canonical" href="{html.escape(canonical,quote=True)}"><meta property="og:url" content="{html.escape(canonical,quote=True)}"><meta property="og:image" content="{html.escape(base,quote=True)}/assets/og.svg"></head>')
   file.write_text(content,encoding='utf-8')
   entries.append('<url><loc>'+xml_escape(canonical)+'</loc></url>')
 (root/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(entries)+'</urlset>',encoding='utf-8')
 (root/'robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: '+base+'/sitemap.xml\n',encoding='utf-8')
else:
 (root/'sitemap.xml').unlink(missing_ok=True)
print('Generated',len(projects),'project pages')
