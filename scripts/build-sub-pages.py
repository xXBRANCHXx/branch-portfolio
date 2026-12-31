# Writes work/index.html, about/index.html and process/index.html (run: python3 scripts/build-sub-pages.py, after editing index.html's contact section or fonts).
import re, sys
import os
root=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
home=open(f'{root}/index.html').read()
contact=home[home.index('  <section class="contact" id="contact"'):home.index('</footer>')+len('</footer>')]
fonts=home[home.index('<!-- fonts:start'):home.index('<!-- fonts:end -->')+len('<!-- fonts:end -->')]
def rel(html, up='../'):
    # public assets and src paths are one level deeper on sub pages
    html=re.sub(r'(href|src|srcset|poster)="(assets/)', lambda m: f'{m.group(1)}="{up}{m.group(2)}', html)
    html=re.sub(r'(, )(assets/)', lambda m: f'{m.group(1)}{up}{m.group(2)}', html)
    html=html.replace('url(assets/', f'url({up}assets/')
    return html
URL='https://branchvincent.radishlabs.id/'
def page(slug, title, desc, body):
    head=f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="author" content="Branch Vincent">
<meta name="theme-color" content="#0a0a0b">
<meta name="color-scheme" content="dark">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Branch Vincent">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{URL}{slug}/">
<meta property="og:image" content="{URL}assets/og-image.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="{URL}{slug}/">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<link rel="icon" href="assets/favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="assets/apple-touch-icon.png">
{fonts}
<script>
  (function () {{
    var d = document.documentElement;
    d.classList.add('has-js');
    setTimeout(function () {{ if (!d.classList.contains('js-live')) {{ d.classList.remove('has-js', 'motion'); d.classList.add('no-motion'); }} }}, 4000);
    try {{ if (!matchMedia('(prefers-reduced-motion: reduce)').matches && 'IntersectionObserver' in window) d.classList.add('motion'); }} catch (e) {{}}
  }})();
</script>
<style>@view-transition {{ navigation: auto; }}</style>
<link rel="stylesheet" href="../src/home.css">
</head>
<body class="sub">
<a class="skip" href="#main">Skip to content</a>
<div class="progress" aria-hidden="true"></div>

<header class="hd" id="site-header">
  <a class="hd-brand" href="../" aria-label="Branch Vincent, home">Branch Vincent</a>
  <nav class="hd-nav" aria-label="Main">
    <a href="../work/"{' aria-current="page"' if slug=='work' else ''}>Work</a>
    <a href="../about/"{' aria-current="page"' if slug=='about' else ''}>About</a>
    <a href="../process/"{' aria-current="page"' if slug=='process' else ''}>Process</a>
    <a href="#contact">Contact</a>
  </nav>
  <a class="hd-cta" href="https://radishlabs.id/" target="_blank" rel="noopener">Radish Labs ↗<span class="visually-hidden"> (opens in a new tab)</span></a>
</header>

<main id="main">
'''
    out=head+body+'\n'+contact.replace('href="#top"','href="#main"')+'\n\n<script type="module" src="../src/home.js"></script>\n</body>\n</html>\n'
    out=rel(out)
    import os; os.makedirs(f'{root}/{slug}',exist_ok=True)
    open(f'{root}/{slug}/index.html','w').write(out)

arrow='<svg viewBox="0 0 40 12" aria-hidden="true"><path d="M0 6h38M33 1l5 5-5 5" fill="none" stroke="currentColor" stroke-width="1.4"/></svg>'

# ---------------- WORK ----------------
work=[
 ('zero','ZERO','zerofoods.id','zero/cover.webp',864,1080,'ZERO syrup bottles in Hazelnut, Salted Caramel and Plain on a concrete bar top, in black and white',
  'Brand direction, product visuals and the website for ZERO, a zero-calorie syrup brand rebuilt with a sharper, more premium identity.',
  'Branch joined ZERO as its graphics guy when the company was very small, led the rebrand as CMO, and went on to rebuild its websites, an admin panel for campaigns and nearly every piece of software the company runs on. Today the website and four marketplace shops run on one catalog, so a price changed once changes everywhere.',
  'Brand · Product visuals · Website · Software'),
 ('ezkart','Ezkart','ezkart.id','ezkart/cover.webp',819,1024,'Two form. bottles, the demo brand used across Ezkart, in black and white',
  'A commerce platform for Indonesian sellers, designed and built by Branch as its solo developer.',
  'Sellers add their products, design a branded page without writing code, and share one link that takes customers straight to checkout. Branch designed the product, the page builder and the admin, and built all of it on his own.',
  'Commerce platform · Solo build'),
 ('easy-solutions','Easy Solutions','easysolutions.id','easy-solutions/cover.webp',819,1024,'A city skyline at dusk with a tall glass tower, in black and white',
  'The company site for Easy Solutions Indonesia, the technology company behind Ezkart, Ezpay and Business.',
  'A bilingual site, in English and Indonesian from day one, that introduces the company and shows how its three products fit together: Ezkart for selling, Ezpay for payments and Business for running operations.',
  'Company website · Bilingual'),
 ('jenang-gemi','Jenang Gemi','jenanggemi.com','jenang-gemi/cover.webp',864,1080,'An open Jenang Gemi Bubur box with its sachets on a wooden board, in black and white',
  'A modern home and storefront for Jenang Gemi, a traditional Indonesian functional-food brand.',
  'The site tells the story behind the brand’s bubur and jamu, sells them directly, and traces campaign orders back to the channel that brought them in, across a brand that sells on five channels.',
  'Brand website · Storefront'),
 ('royal-syrup','Royal Syrup','royalsyrup.id','royal-syrup/cover.webp',960,1200,'A bartender in black gloves holding a bottle of Royal Mint syrup and a jigger, in black and white',
  'Positioning and a website for Royal Syrup, a Yogyakarta syrup supplier for cafés, restaurants and hotels.',
  'The site is written for the people who buy for coffee shops: what each flavour is for and why a local supplier is the easier choice.',
  'Positioning · Website'),
]
rows=''
for i,(slug,name,dom,img,w,h,alt,lede,more,scope) in enumerate(work):
    rows+=f'''      <li class="reveal">
        <a class="wrow" href="../work/{slug}/" data-vt-link>
          <span class="wrow-num" aria-hidden="true">{i+1:02d}</span>
          <span class="wrow-body">
            <span class="wrow-name">{name} <span class="wrow-dom">{dom}</span></span>
            <span class="wrow-lede">{lede}</span>
            <span class="wrow-more">{more}</span>
            <span class="wrow-scope">{scope}</span>
            <span class="wrow-cta">Read the case study {arrow}</span>
          </span>
          <span class="wrow-media" data-vt-media><img src="assets/work/{img}" alt="{alt}" width="{w}" height="{h}" loading="{'eager' if i<2 else 'lazy'}" decoding="async"><i class="tint" aria-hidden="true"></i></span>
        </a>
      </li>
'''
page('work','Work · Branch Vincent','Websites, products and software by Branch Vincent for ZERO, Ezkart, Easy Solutions, Jenang Gemi and Royal Syrup.',f'''  <section class="page-hero page-hero-split" aria-labelledby="page-title">
    <div>
      <h1 class="page-title" id="page-title">Work</h1>
      <p class="page-lead">Five Indonesian brands, from a zero-calorie syrup to a commerce platform. Each one started with a website and most grew into the software the business runs on.</p>
    </div>
    <div class="page-art reveal"><div class="tex tex-page" aria-hidden="true">
      <span class="tex-media"><img src="assets/laptop.webp" alt="" width="712" height="872" decoding="async" style="object-position:40% 40%"></span>
      <span class="tex-label">01 / WORK</span>
      <span class="tex-block"><span class="tex-num">01</span></span>
    </div></div>
  </section>

  <section class="block" aria-label="Projects">
    <ol class="wrows">
{rows}    </ol>
    <p class="after-note reveal">Newer client work, from automations to internal dashboards, is on the <a href="https://radishlabs.id/stories" target="_blank" rel="noopener">Radish Labs stories page<span class="visually-hidden"> (opens in a new tab)</span></a>.</p>
  </section>
''')

# ---------------- ABOUT ----------------
story=[
 ('Graphics guy at ZERO','ZERO was a very small company then. It took a while to trust his own taste and make things look good, and that’s where it started.'),
 ('Rebrand, then CMO','He led the rebrand of ZERO, which is now the largest zero-calorie syrup brand in Indonesia, and became its CMO.'),
 ('A marketing team of one','Ads needed landing pages, so he built them. Then the websites, then an admin panel to track how they were doing and launch new campaigns.'),
 ('Every tool, rebuilt','One thing led to another, until he had rebuilt nearly every piece of software the company ran on.'),
 ('Solo developer at Ezkart','Hired to design and build a commerce platform on his own, from the product to the admin.'),
 ('Radish Labs','Co-founded a software studio with Brenton Vincent. Branch leads design; Brenton leads structure, data and logic. He’s still a business partner at ZERO, in a consulting role.'),
]
st=''.join(f'''      <li class="reveal" style="--d:{k*60}ms"><span class="st-num">{k+1:02d}</span><div><h3>{t}</h3><p>{d}</p></div></li>\n''' for k,(t,d) in enumerate(story))
page('about','About · Branch Vincent','Branch Vincent is a designer and software developer in Yogyakarta, Indonesia, and co-founder of Radish Labs. How he got here and how he works.',f'''  <section class="page-hero page-hero-split" aria-labelledby="page-title">
    <div>
      <h1 class="page-title" id="page-title">About</h1>
      <p class="page-lead">Branch Vincent is a designer and software developer in Yogyakarta, Indonesia, and co-founder of the software studio Radish Labs. He learned to build software the practical way: as the only person in marketing, every landing page he wanted to advertise was one he had to build himself.</p>
    </div>
    <div class="page-art reveal"><div class="tex tex-page" aria-hidden="true">
      <span class="tex-media"><img src="assets/portrait.webp" alt="" width="1080" height="1350" decoding="async" style="object-position:50% 25%"></span>
      <span class="tex-label">02 / ABOUT</span>
      <span class="tex-block"><span class="tex-num">02</span></span>
    </div></div>
  </section>

  <section class="block" aria-labelledby="story-title">
    <h2 id="story-title">How he got here</h2>
    <ol class="story">
{st}    </ol>
  </section>

  <section class="block studio" aria-labelledby="studio-title">
    <h2 id="studio-title">Radish Labs</h2>
    <div class="studio-grid">
      <p class="studio-lead reveal">A software studio in Indonesia that builds the automations, dashboards and AI tools a business runs on, and looks after them once they’re live.</p>
      <div class="studio-cols">
        <div class="reveal"><h3>Branch Vincent</h3><p>Co-founder. Leads design: how the software looks and feels for the people who use it every day, from the first sketch to the finished screen.</p></div>
        <div class="reveal" style="--d:80ms"><h3>Brenton Vincent</h3><p>Co-founder. Leads structure, data and logic: how the data fits together and the rules that keep everything dependable.</p></div>
        <div class="reveal" style="--d:160ms"><h3>One team</h3><p>No account managers and no hand-offs. The people who map the work also build it and support it, with a team of engineers.</p></div>
      </div>
      <ul class="chips reveal" aria-label="What the studio builds"><li>Automation</li><li>Workflow design</li><li>AI systems</li><li>Internal tools</li></ul>
      <a class="text-link reveal" href="https://radishlabs.id/studio" target="_blank" rel="noopener">Meet the studio {arrow}<span class="visually-hidden"> (opens in a new tab)</span></a>
    </div>
  </section>

  <section class="block" aria-labelledby="work-how-title">
    <h2 id="work-how-title">How he works</h2>
    <div class="exp-grid">
      <div class="prose reveal">
        <p>AI is part of the toolkit, but the vision stays his. Every project starts with a clear idea of where it’s going, and gets there in about half the time of a traditional build.</p>
        <p>Websites are where he started, not where he stops: back ends, admin panels, integrations, automations, and the 3D work he still uses today.</p>
        <p>He’s building toward a career as a software engineer, on things he’s proud of.</p>
      </div>
      <div class="reveal">
        <dl class="facts">
          <div><dt>Based in</dt><dd>Yogyakarta, Indonesia</dd></div>
          <div><dt>Grew up</dt><dd>In the U.S. until he was 8</dd></div>
          <div><dt>Languages</dt><dd>English and Indonesian</dd></div>
        </dl>
        <ul class="chips" aria-label="Skills">
          <li>Interface design</li><li>Creative direction</li><li>UI / UX</li><li>Front end</li>
          <li>Back-end systems</li><li>Admin dashboards</li><li>APIs &amp; webhooks</li><li>Automation</li>
          <li>AI-assisted dev</li><li>DNS &amp; hosting</li><li>Branding</li><li>3D</li>
        </ul>
      </div>
    </div>
  </section>

  <section class="block" aria-labelledby="off-title">
    <h2 id="off-title">Off screen</h2>
    <ul class="photos">
      <li class="reveal"><picture><source srcset="assets/cowboy.webp" type="image/webp"><img src="assets/cowboy.jpg" alt="Branch Vincent in a cowboy hat by a waterfall" width="520" height="780" loading="lazy" decoding="async"></picture></li>
      <li class="reveal" style="--d:80ms"><picture><source srcset="assets/moto.webp" type="image/webp"><img src="assets/moto.jpg" alt="Film photo of a classic motorcycle" width="743" height="212" loading="lazy" decoding="async"></picture></li>
      <li class="reveal" style="--d:160ms"><picture><source srcset="assets/cactus.webp" type="image/webp"><img src="assets/cactus.jpg" alt="Film photo of a cactus and a lit cigarette" width="502" height="222" loading="lazy" decoding="async"></picture></li>
      <li class="reveal" style="--d:240ms"><picture><source srcset="assets/road.webp" type="image/webp"><img src="assets/road.jpg" alt="A mountain road seen through a car windshield" width="226" height="242" loading="lazy" decoding="async"></picture></li>
    </ul>
  </section>
''')

# ---------------- PROCESS ----------------
steps=[
 ('Discover','A meeting, in person or on a call, where the team shows how the business runs from day to day: where orders come in, where the hours go, and what gets typed twice.','A clear picture of the week, from the people who live it.'),
 ('Map','How the work gets done now is written down step by step and shared before anything is built. Together, the team agrees what to fix first, and the steps nobody needs are cut.','A written map of the work and an agreed first part to build.'),
 ('Design','Branch sketches every screen in the order people actually work: one screen per job, and each person sees only what their job needs. The look and feel is settled before the code, so nothing has to be redone.','Screens the team has seen and agreed on.'),
 ('Build','Built a part at a time. Each part is handed over to try as soon as it works, so feedback comes early and nothing arrives as a black box at the end. The tools the team already knows stay.','Working software, in small parts, long before launch.'),
 ('Launch & support','The team is trained, the software is switched on, and the handover comes with documentation. The people who built it are the ones who look after it and keep improving it.','Software that keeps running after launch day.'),
]
ds=''.join(f'''      <li class="reveal"><span class="st-num">{k+1:02d}</span><div><h3>{t}</h3><p>{d}</p><p class="ds-out"><span>Outcome</span> {o}</p></div></li>\n''' for k,(t,d,o) in enumerate(steps))
principles=[('Fix the process first','A broken process is fixed before it’s automated, not after.'),
 ('Nothing typed twice','Anything a person types twice, software should be typing instead.'),
 ('Start with what’s there','The tools the team already knows stay; new ones are added only where they help.'),
 ('AI with people in control','AI does the reading, sorting and drafting where it saves real hours. When it’s unsure, it asks a person.'),
 ('Numbers without asking','How the business is doing is on one screen, not rebuilt in a spreadsheet every Monday.'),
 ('Talk to the builders','No account manager in the middle. Whoever answers a message already knows the project.')]
pr=''.join(f'''      <li class="reveal" style="--d:{(k%3)*70}ms"><h3>{t}</h3><p>{d}</p></li>\n''' for k,(t,d) in enumerate(principles))
tools=['Gmail','Outlook','Slack','WhatsApp','Google Sheets','Excel','Notion','Airtable','Google Drive','Postgres','Stripe','QuickBooks','Xero','Shopify','HubSpot','Salesforce','Zapier','n8n','Make']
page('process','Process · Branch Vincent','How Branch Vincent and Radish Labs take a project from the first call to launch and support, in five steps.',f'''  <section class="page-hero page-hero-split" aria-labelledby="page-title">
    <div>
      <h1 class="page-title" id="page-title">Process</h1>
      <p class="page-lead">Every project runs in the same five steps. It starts by sitting with the team to see where the hours go, and the people who map the work are the ones who build it.</p>
    </div>
    <div class="page-art reveal"><div class="tex tex-page" aria-hidden="true">
      <span class="tex-media"><img src="assets/origami-paper.webp" alt="" width="1162" height="1135" decoding="async" style="object-position:50% 40%"></span>
      <span class="tex-label">03 / PROCESS</span>
      <span class="tex-block"><span class="tex-num">03</span></span>
    </div></div>
  </section>

  <section class="block" aria-label="The five steps">
    <ol class="dsteps">
{ds}    </ol>
  </section>

  <section class="block" aria-labelledby="pr-title">
    <h2 id="pr-title">Principles</h2>
    <ul class="principles">
{pr}    </ul>
  </section>

  <section class="block" aria-labelledby="tools-title">
    <h2 id="tools-title">Built on what’s already there</h2>
    <p class="page-lead small reveal">Inbox, chat, spreadsheets and accounting get connected. Where a ready-made tool can’t do the job, the code gets written.</p>
    <ul class="chips reveal" aria-label="Tools">{''.join(f'<li>{t}</li>' for t in tools)}</ul>
    <a class="text-link reveal" href="https://radishlabs.id/book" target="_blank" rel="noopener">Book a call with Radish Labs {arrow}<span class="visually-hidden"> (opens in a new tab)</span></a>
  </section>
''')
print('ok')
