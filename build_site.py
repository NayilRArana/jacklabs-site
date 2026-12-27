#!/usr/bin/env python3
"""Builds the JackLabs.ai static site in the original lkweb.site/jl design language."""
import os, re, pathlib

HERE = pathlib.Path(__file__).parent
LOGO_DIR = HERE / "assets" / "logos"

GOLD_P = "text-gold-primary"
GOLD_S = "text-gold-secondary"

def icon(name, cls="h-8 w-auto"):
    p = LOGO_DIR / (name + ".svg")
    if not p.exists():
        return ""
    s = p.read_text(encoding="utf-8")
    d = re.search(r'<path d="([^"]+)"', s)
    if not d:
        return ""
    return ('<svg class="%s fill-current" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">'
            '<path d="%s"/></svg>') % (cls, d.group(1))

SKILLS = [
    ("AI &amp; Machine Learning", ["PyTorch", "scikit-learn", "Large Language Models", "Deep Learning",
                                   "Classical ML", "Computer Vision", "Federated Learning"]),
    ("Data &amp; Analytics", ["pandas", "NumPy", "matplotlib", "PostgreSQL", "Microsoft SQL Server",
                              "Statistical Modeling", "Data Visualization"]),
    ("Programming Languages", ["Python", "SQL", "R", "Java", "C#", "JavaScript", "TypeScript", "HTML", "CSS"]),
    ("Frameworks &amp; Tools", ["Flask", ".NET Core", "Spring Boot", "Vue.js", "Node.js", "Redis",
                                "Docker", "Kubernetes", "Git", "Linux CLI"]),
    ("Cloud &amp; Infrastructure", ["AWS Lambda", "SQS", "CloudWatch", "Microsoft Azure",
                                    "Infrastructure-as-Code", "Kubernetes Deployment"]),
    ("AI Integration &amp; Automation", ["OpenAI API", "IBM Granite", "Prompt Engineering",
                                          "Workflow Automation", "Intelligent Document Generation"]),
    ("Cybersecurity &amp; Systems", ["Threat Modeling", "Secure API Design", "Identity Management",
                                      "GDPR-Compliant Architecture"]),
    ("Productivity &amp; Collaboration", ["Jira", "Confluence", "Trello", "Agile / Scrum",
                                          "Cross-Team Collaboration"]),
    ("Academic &amp; Research", ["Privacy-Preserving AI", "Data Ethics", "Federated Systems",
                                  "Statistical Research Methods"]),
]

def skills_html():
    out = []
    for group, items in SKILLS:
        pills = "".join(
            '<span class="inline-block border border-stone-300 bg-white text-gray-700 rounded-full px-4 py-1.5 text-sm mr-2 mb-2">%s</span>' % it
            for it in items)
        out.append("""<div class="mb-7">
  <h3 class="font-faustina font-bold text-zinc-800 tracking-widest text-sm uppercase mb-3">%s</h3>
  <div class="h-0.5 w-10 bg-gold-primary mb-4"></div>
  <div class="flex flex-wrap">%s</div>
</div>""" % (group, pills))
    return "".join(out)

SOCIAL = """<div class="flex items-center">
<a href="https://www.linkedin.com/company/jacklabs/" aria-label="LinkedIn"><svg class="w-6 h-6 mx-1 text-gold-secondary hover:text-gold-light transition-colors duration-300" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" stroke-width="2" stroke="currentColor" fill="none" stroke-linecap="round" stroke-linejoin="round"><rect x="4" y="4" width="16" height="16" rx="2"></rect><line x1="8" y1="11" x2="8" y2="16"></line><line x1="8" y1="8" x2="8" y2="8.01"></line><line x1="12" y1="16" x2="12" y2="11"></line><path d="M16 16v-3a2 2 0 0 0 -4 0"></path></svg></a>
<a href="https://github.com/NayilRArana" aria-label="Github"><svg class="w-6 h-6 mx-1 text-gold-secondary hover:text-gold-light transition-colors duration-300" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" stroke-width="2" stroke="currentColor" fill="none" stroke-linecap="round" stroke-linejoin="round"><path d="M9 19c-4.3 1.4 -4.3 -2.5 -6 -3m12 5v-3.5c0 -1 .1 -1.4 -.5 -2c2.8 -.3 5.5 -1.4 5.5 -6a4.6 4.6 0 0 0 -1.3 -3.2a4.2 4.2 0 0 0 -.1 -3.2s-1.1 -.3 -3.5 1.3a12.3 12.3 0 0 0 -6.2 0c-2.4 -1.6 -3.5 -1.3 -3.5 -1.3a4.2 4.2 0 0 0 -.1 3.2a4.6 4.6 0 0 0 -1.3 3.2c0 4.6 2.7 5.7 5.5 6c-.6 .6 -.6 1.2 -.5 2v3.5"></path></svg></a>
<a href="mailto:info@jacklabs.ai" aria-label="Email"><svg class="w-6 h-6 mx-1 text-gold-secondary hover:text-gold-light transition-colors duration-300" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" stroke-width="2" stroke="currentColor" fill="none" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="5" width="18" height="14" rx="2"></rect><path d="M3 7l9 6l9 -6"></path></svg></a>
</div>"""

NAV_ITEMS = [("Home", "index.html"), ("About", "about.html"),
             ("Services", "services.html"), ("Contact", "contact.html")]

def nav(active):
    lis = []
    for label, href in NAV_ITEMS:
        base = "px-3 py-2 text-white rounded-md text-lg hover:text-gold-secondary transition-colors duration-300"
        cur = ' aria-current="page"' if label == active else ""
        extra = " text-gold-secondary font-bold" if label == active else " "
        lis.append('<li><a%s class="%s%s" href="%s">%s</a></li>' % (cur, base, extra, href, label))
    mob = []
    for label, href in NAV_ITEMS:
        cur = ' aria-current="page"' if label == active else ""
        lis2 = "px-3 py-2 text-white rounded-md text-lg hover:text-gold-secondary transition-colors duration-300 block"
        mob.append('<li><a%s class="%s%s" href="%s">%s</a></li>'
                   % (cur, lis2, " text-gold-secondary font-bold" if label == active else " ", href, label))
    return """
<nav class="bg-zinc-900 shadow-lg">
  <div class="container mx-auto px-4">
    <div class="flex justify-between items-center py-3">
      <div class="flex items-center">
        <a class="flex items-center space-x-2" href="index.html">
          <img alt="JackLabs AI logo" class="w-12 h-12 object-contain" src="assets/logo.png">
          <span class="font-bold font-faustina text-4xl text-gold-secondary hover:text-gold-light transition-colors duration-300">JackLabs.ai</span>
        </a>
      </div>
      <div class="hidden lg:flex items-center space-x-4">
        <ul class="flex items-center space-x-2 list-none">%s</ul>
        <div class="pl-4">%s</div>
      </div>
      <div class="lg:hidden">
        <button id="menu-toggle" type="button" class="text-white p-2 rounded-md focus:outline-none focus-visible:ring-2 focus-visible:ring-gold-secondary" aria-label="Open menu" aria-expanded="false" aria-controls="mobile-menu">
          <svg class="w-8 h-8" fill="none" stroke="currentColor" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg" aria-hidden="true"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 6h16M4 12h16m-7 6h7"></path></svg>
        </button>
      </div>
    </div>
  </div>
  <div id="mobile-menu" class="lg:hidden hidden border-t border-zinc-800">
    <ul class="list-none px-2 pt-2 pb-3 space-y-1 sm:px-3 text-center">%s<li class="flex justify-center pt-4">%s</li></ul>
  </div>
</nav>""" % ("".join(lis), SOCIAL, "".join(mob), SOCIAL)

WAVE = """<div class="absolute bottom-0 left-0 w-full overflow-hidden leading-[0]">
<svg data-name="Layer 1" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 120" preserveAspectRatio="none" class="relative block w-full h-[150px] [filter:drop-shadow(0_-8px_6px_rgba(0,0,0,0.15))]">
<path d="M321.39,56.44c58-10.79,114.16-30.13,172-41.86,82.39-16.72,168.19-17.73,250.45-.39C823.78,31,906.67,72,985.66,92.83c70.05,18.48,146.53,26.09,214.34,3V120H0V27.35A600.21,600.21,0,0,0,321.39,56.44Z" class="fill-current text-stone-50"></path>
</svg></div>"""

def hero(title, sub, para, with_image=False, compact=False):
    pad = "pt-20 pb-48" if compact else "pt-32 pb-48"
    img = ""
    cols = "grid grid-cols-1 gap-8 items-center"
    if with_image:
        cols = "grid grid-cols-1 md:grid-cols-2 gap-8 items-center"
        img = ('<div class="hidden md:block"><img alt="Seattle skyline at dusk" class="w-full max-w-full h-auto rounded-lg [filter:drop-shadow(0_10px_8px_rgba(255,255,255,0.05))]" src="assets/skyline.jpg"></div>')
    return """
<section class="bg-zinc-900 text-white relative">
  <div class="absolute inset-0 bg-white opacity-5"></div>
  <div class="container mx-auto %s px-4 relative z-10">
    <div class="%s">
      <div class="text-center md:text-left">
        <h1 class="font-faustina text-2xl md:text-4xl font-bold">
          <span class="block text-gold-secondary">%s</span>
          <span class="block text-lg md:text-2xl text-gray-200 mt-4 leading-relaxed">%s</span>
        </h1>
        <p class="mt-6 text-lg text-gray-300 max-w-xl mx-auto md:mx-0">%s</p>
      </div>
      %s
    </div>
  </div>
  %s
</section>""" % (pad, cols, title, sub, para, img, WAVE)

def cta(label, text, href="contact.html", btn="Get in touch!"):
    return """
<section class="bg-zinc-900 text-white relative">
  <div class="absolute inset-0 bg-white opacity-5"></div>
  <div class="container mx-auto py-20 px-4 relative z-10 text-center">
    <p class="text-gold-primary tracking-widest text-sm font-bold font-faustina uppercase">%s</p>
    <h2 class="font-faustina text-3xl md:text-4xl font-bold mt-3 max-w-3xl mx-auto">%s</h2>
    <a class="group relative inline-flex items-center justify-center px-8 py-4 mt-8 font-bold text-lg text-zinc-900 bg-white rounded-full transition-all duration-300 ease-in-out overflow-hidden hover:bg-gold-primary hover:text-white" href="%s">
      <span class="z-10 mr-10">%s</span>
      <span class="absolute right-3 top-1/2 -translate-y-1/2 w-8 h-8 bg-gold-primary rounded-full flex items-center justify-center text-white transform transition-transform duration-300 group-hover:bg-white group-hover:text-gold-primary">
        <svg class="w-5 h-5" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" stroke-width="2" stroke="currentColor" fill="none" stroke-linecap="round" stroke-linejoin="round"><line x1="5" y1="12" x2="19" y2="12"></line><line x1="15" y1="16" x2="19" y2="12"></line><line x1="15" y1="8" x2="19" y2="12"></line></svg>
      </span>
    </a>
  </div>
</section>""" % (label, text, href, btn)

def section_head(kicker, title, intro=""):
    p = '<p class="text-lg text-gray-700 max-w-3xl mx-auto mt-6">%s</p>' % intro if intro else ""
    return """<div class="container mx-auto px-4 text-center pt-16">
  <p class="text-gold-primary tracking-widest text-sm font-bold font-faustina uppercase">%s</p>
  <h2 class="text-4xl font-bold font-faustina text-zinc-800 mt-3">%s</h2>
  <div class="flex justify-center my-4"><div class="w-24 h-0.5 bg-gold-primary"></div></div>
  <div class="flex justify-center my-4"><div class="w-8 h-1 bg-gold-primary -mt-3"></div></div>
  %s
</div>""" % (kicker, title, p)

FOOTER = """
<footer class="bg-zinc-900 text-white font-faustina">
  <div class="bg-stone-50">
    <div class="container mx-auto py-4 px-5 flex flex-wrap flex-col sm:flex-row">
      <p class="text-gray-800 text-sm text-center sm:text-left">Connect with us on Social Media</p>
      <span class="inline-flex sm:ml-auto sm:mt-0 mt-2 justify-center sm:justify-start">%s</span>
    </div>
  </div>
  <div class="container mx-auto py-10 px-5">
    <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-8">
      <div class="w-full">
        <h2 class="font-bold text-gold-secondary tracking-widest text-lg mb-3">JackLabs AI</h2>
        <div class="h-0.5 w-16 bg-gold-primary mb-4"></div>
        <p class="text-gray-400 text-base leading-relaxed">Practical, ethical, human-aligned technology. Software engineering, AI integration, data, and security consulting.</p>
      </div>
      <div class="w-full">
        <h2 class="font-bold text-gold-secondary tracking-widest text-lg mb-3">SERVICES</h2>
        <div class="h-0.5 w-16 bg-gold-primary mb-4"></div>
        <nav class="list-none mb-10 flex flex-col space-y-2">
          <li><a href="services.html" class="text-gray-400 hover:text-white">Full-stack development</a></li>
          <li><a href="services.html" class="text-gray-400 hover:text-white">AI integration</a></li>
          <li><a href="services.html" class="text-gray-400 hover:text-white">Data analysis</a></li>
          <li><a href="services.html" class="text-gray-400 hover:text-white">Cybersecurity strategy</a></li>
        </nav>
      </div>
      <div class="w-full">
        <h2 class="font-bold text-gold-secondary tracking-widest text-lg mb-3">USEFUL LINKS</h2>
        <div class="h-0.5 w-16 bg-gold-primary mb-4"></div>
        <nav class="list-none mb-10 flex flex-col space-y-2">
          <li><a href="index.html" class="text-gray-400 hover:text-white">Home</a></li>
          <li><a href="about.html" class="text-gray-400 hover:text-white">About</a></li>
          <li><a href="about.html#leadership" class="text-gray-400 hover:text-white">Leadership</a></li>
          <li><a href="contact.html" class="text-gray-400 hover:text-white">Contact</a></li>
        </nav>
      </div>
      <div class="w-full">
        <h2 class="font-bold text-gold-secondary tracking-widest text-lg mb-3">CONTACT</h2>
        <div class="h-0.5 w-16 bg-gold-primary mb-4"></div>
        <p class="text-gray-400 mb-2">Seattle, Washington, US</p>
        <a href="mailto:info@jacklabs.ai" class="text-gray-400 mb-2 hover:text-white block">info@jacklabs.ai</a>
        <p class="text-gray-400 mb-2">Remote-first, distributed team</p>
      </div>
    </div>
  </div>
  <div class="bg-black bg-opacity-20">
    <div class="container mx-auto py-4 px-5 text-center">
      <p class="text-gray-400 text-sm">&copy; 2026 Jack's Holding and Consulting Company, LLC. All rights reserved.</p>
    </div>
  </div>
</footer>""" % SOCIAL

def page(filename, title, active, body):
    html = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>%s</title>
<meta name="description" content="JackLabs.ai is an ethical, AI-enabled consultancy and development studio: full-stack engineering, AI integration, data analysis, and cybersecurity strategy.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Faustina:ital,wght@0,400;0,500;0,600;0,700;1,400&family=EB+Garamond:wght@400;500;700&display=swap" rel="stylesheet">
<link rel="icon" type="image/png" href="assets/logo.png">
<link rel="stylesheet" href="assets/tw.css">
<link rel="stylesheet" href="assets/site.css">
</head>
<body class="bg-gray-50">
<div id="root">
<div class="flex flex-col min-h-screen bg-stone-50 font-garamond">
%s
<main class="flex-grow">
%s
</main>
%s
</div>
</div>
<script>
(function(){var b=document.getElementById("menu-toggle"),m=document.getElementById("mobile-menu");if(!b||!m)return;function set(o){b.setAttribute("aria-expanded",o?"true":"false");b.setAttribute("aria-label",o?"Close menu":"Open menu");m.classList.toggle("hidden",!o);}b.addEventListener("click",function(){set(m.classList.contains("hidden"));});document.addEventListener("keydown",function(e){if(e.key==="Escape"&&b.getAttribute("aria-expanded")==="true"){set(false);b.focus();}});})();
</script>
</body>
</html>
""" % (title, nav(active), body, FOOTER)
    (HERE / filename).write_text(html, encoding="utf-8")
    print("wrote", filename, len(html), "bytes")

# ---------------------------------------------------------------- shared bits
CLIENTS = [
    ("assets/logos/atlassian.svg", "Atlassian"),
    ("assets/logos/amazon-wordmark.svg", "Amazon"),
    ("assets/logos/cima.png", "Cayman Islands Monetary Authority"),
    ("assets/logos/rtcoopers.png", "RT Coopers Solicitors"),
    ("assets/logos/bmt.png", "BMT Solutions"),
    ("assets/logos/cuc.svg", "Caribbean Utilities Company"),
    ("assets/logos/itic.png", "IT Innovation Centre"),
    ("assets/logos/pams.png", "Pam's Kitchen"),
    ("assets/logos/musikage.png", "Musikage"),
]

def client_strip():
    tiles = []
    for asset, name in CLIENTS:
        img = ('<img src="%s" alt="" aria-hidden="true" '
               'style="height:30px;width:auto;max-width:104px;object-fit:contain;opacity:.75" '
               'class="hover:opacity-100 transition-opacity duration-300">' % asset)
        tiles.append('<div class="flex items-center justify-center space-x-2 px-4 py-3 text-gray-500 hover:text-gold-primary transition-colors duration-300">%s'
                     '<span class="font-faustina font-semibold tracking-wide text-sm uppercase text-center">%s</span></div>'
                     % (img, name))
    return """
<section class="bg-white border-b border-stone-200">
  <div class="container mx-auto px-4 py-10">
    <p class="text-center text-gold-primary tracking-widest text-xs font-bold font-faustina uppercase mb-6">Organisations our engineers have delivered for</p>
    <div class="flex flex-wrap items-center justify-center gap-x-2 gap-y-2">%s</div>
  </div>
</section>""" % "".join(tiles)

SERVICES = [
    ("Full-stack development",
     "Custom web applications built and maintained end to end, from data layer to interface, with security designed in rather than bolted on."),
    ("AI integration",
     "Large language models and automation wired into real business workflows, with evaluation, guardrails, and privacy boundaries that hold up in production."),
    ("Data analysis and insights",
     "Statistical modelling, pipelines, and reporting that replace manual spreadsheets with automated, auditable insight."),
    ("Cybersecurity strategy",
     "Threat modelling, secure API design, identity management, and GDPR-aligned architecture for regulated environments."),
]

def service_cards():
    cards = []
    for i, (name, desc) in enumerate(SERVICES, 1):
        cards.append("""<div class="bg-white rounded-lg shadow-sm border border-stone-200 p-6">
  <div class="h-0.5 w-12 bg-gold-primary mb-4"></div>
  <p class="text-gold-primary font-faustina font-bold text-sm tracking-widest">0%d</p>
  <h3 class="text-xl font-bold font-faustina text-zinc-800 mt-1 mb-2">%s</h3>
  <p class="text-gray-700">%s</p>
</div>""" % (i, name, desc))
    return '<div class="grid grid-cols-1 md:grid-cols-2 gap-6 mt-10">%s</div>' % "".join(cards)

# ---------------------------------------------------------------- home
home = hero(
    "Welcome to JackLabs",
    "IT Services and IT Consulting",
    "JackLabs.ai is a remote-first, distributed team of software engineers, AI researchers, and operations specialists. "
    "We build custom software, integrate artificial intelligence responsibly, and help organisations get real, measurable "
    "results out of the tools they already pay for.",
    with_image=True,
) + """
<section class="bg-stone-50">
  <div class="container mx-auto px-4 pt-12 pb-4 text-center">
    <h2 class="text-4xl font-bold font-faustina text-zinc-800">Software. Artificial Intelligence. Cybersecurity. Vision.</h2>
    <div class="flex justify-center my-4"><div class="w-24 h-0.5 bg-gold-primary"></div></div>
    <div class="flex justify-center my-4"><div class="w-8 h-1 bg-gold-primary -mt-3"></div></div>
    <p class="text-lg text-gray-700 max-w-3xl mx-auto mt-6">Our <a class="text-gold-primary hover:underline font-semibold" href="services.html">services</a> include custom full-stack web application development, AI integration for business workflows, data analysis and insights consulting, and threat modelling and cybersecurity strategy.</p>
    <p class="text-lg text-gray-700 max-w-3xl mx-auto mt-6"><a class="text-gold-primary hover:underline font-semibold" href="contact.html">Get in touch</a> at <a class="text-gold-primary hover:underline" href="mailto:info@jacklabs.ai">info@jacklabs.ai</a> to request a quote or schedule a free consultation.</p>
  </div>
</section>
""" + client_strip() + """
<section class="bg-stone-50 py-16">
  %s
  <div class="container mx-auto px-4">%s
    <div class="text-center mt-10">
      <a class="inline-flex items-center justify-center px-6 py-3 font-bold text-zinc-800 border-2 border-gold-primary rounded-full hover:bg-gold-primary hover:text-white transition-colors duration-300" href="services.html">See how we deliver</a>
    </div>
  </div>
</section>
""" % (section_head("What we do", "Four things we do properly"), service_cards()) + cta(
    "Leadership",
    "Led by a Managing Director with six-plus years of production engineering behind him.",
    "about.html", "Meet the team")

page("index.html", "JackLabs.ai | IT Services and IT Consulting", "Home", home)

# ---------------------------------------------------------------- about
NAYIL_BIO = ("Nayil R. Arana, MS is the Managing Director of JackLabs.ai. His work sits at the intersection of software "
             "engineering, AI integration, and applied research. Alongside building JackLabs.ai from its roots in 2014, he has "
             "held engineering roles at leading technology companies including Atlassian and Amazon, and has developed "
             "statistical software for the Cayman Islands Monetary Authority. He now sets the firm's technical and commercial "
             "direction, advancing its mission to deliver ethical, secure, and scalable systems for modern organisations.")
AMANA_BIO = ("Amana Antoinette is Director of People and Client Experience at JackLabs.ai. She brings more than ten years of "
             "leading and coaching teams in fast-moving, customer-facing businesses across the United States, with hands-on "
             "experience in hiring, training, scheduling, and compliance. At JackLabs she looks after the people doing the work "
             "and the clients they do it for, from the first conversation to the final handover.")
PABLO_BIO = "Pablo Solares leads animation at JackLabs.ai, bringing music, stories, and ideas to life on screen."
NEON_BIO = ("NeonCryptid is a music arranger and producer who has worked with Musikage on 8-bit and 16-bit releases, "
            "and advises JackLabs.ai on composition, arrangement, and sound.")
DEVANTE_BIO = ("Devante Mount advises JackLabs.ai on AI research, helping to explore new ideas and find where they can be "
               "useful in practice.")
JOSHUA_BIO = ("Joshua Purewal is a Research Assistant in AI/ML Systems at JackLabs.ai and an engineering student at Birmingham "
              "City University. Recent projects include a portfolio analytics app built with Python, a prototype app that helps "
              "friends build good habits together, and a team design for a drone that carries basic medical supplies. At "
              "JackLabs, Joshua supports research on machine learning systems, from early experiments to working prototypes.")


def team_card(initials, name, title, label, bio):
    return ('<div class="bg-white rounded-lg border border-stone-200 shadow-sm overflow-hidden">'
            '<div class="w-full bg-zinc-900 flex items-center justify-center relative" style="aspect-ratio:4 / 5" role="img" aria-label="' + name + ', ' + title + '">'
            '<div class="absolute inset-0" style="background:radial-gradient(circle at 50% 42%, rgba(210,181,69,0.22), rgba(24,24,27,0) 62%)"></div>'
            '<div class="relative text-center">'
            '<p class="font-faustina font-bold" style="font-size:4.5rem; line-height:1; color:#d2b545; letter-spacing:0.04em">' + initials + '</p>'
            '<div class="h-0.5 w-16 bg-gold-primary mx-auto mt-5 mb-4"></div>'
            '<p class="text-gold-primary font-faustina font-bold text-xs tracking-widest uppercase">' + label + '</p>'
            '</div></div>'
            '<div class="p-6"><div class="h-0.5 w-12 bg-gold-primary mb-4"></div>'
            '<h3 class="text-2xl font-bold font-faustina text-zinc-800">' + name + '</h3>'
            '<p class="text-gold-primary font-semibold tracking-wide text-sm uppercase mt-1 mb-3">' + title + '</p>'
            '<p class="text-gray-700">' + bio + '</p></div></div>')


def team_grid():
    nayil = ('<div class="bg-white rounded-lg border border-stone-200 shadow-sm overflow-hidden">'
             '<img alt="Nayil R. Arana, Managing Director of JackLabs.ai" class="w-full h-auto" width="800" height="1000" src="assets/nayil.jpg">'
             '<div class="p-6"><div class="h-0.5 w-12 bg-gold-primary mb-4"></div>'
             '<h3 class="text-2xl font-bold font-faustina text-zinc-800">Nayil R. Arana, MS</h3>'
             '<p class="text-gold-primary font-semibold tracking-wide text-sm uppercase mt-1 mb-3">Managing Director</p>'
             '<p class="text-gray-700">' + NAYIL_BIO + '</p></div></div>')
    cards = [nayil,
             team_card("AA", "Amana Antoinette", "Director of People and Client Experience", "Director of People", AMANA_BIO),
             team_card("PS", "Pablo Solares", "Principal Consultant, Animation", "Principal Consultant", PABLO_BIO),
             team_card("NC", "NeonCryptid", "Senior Consultant, Music Production", "Senior Consultant", NEON_BIO),
             team_card("DM", "Devante Mount", "Consultant, AI Research", "Consultant", DEVANTE_BIO),
             team_card("JP", "Joshua Purewal", "Research Assistant - AI/ML Systems", "Research Assistant", JOSHUA_BIO)]
    return ('<div class="container mx-auto px-4"><div class="grid grid-cols-1 md:grid-cols-2 gap-8">'
            + "".join(cards) + "</div></div>")

about = hero(
    "About JackLabs",
    "Six-plus years of production engineering, founded in 2014",
    "JackLabs.ai began in 2014 with the acquisition of its first asset and internal client, the digital brand and multimedia "
    "presence Musikage. What started as a technical and creative experiment became the foundation for a modern, scalable "
    "software practice.",
    compact=True,
) + """
<section class="bg-stone-50 pb-8">
  <div class="container mx-auto px-4 pt-12 max-w-4xl">
    <div class="grid grid-cols-1 md:grid-cols-3 gap-6 text-center">
      <div class="bg-white rounded-lg border border-stone-200 p-6"><p class="text-3xl font-bold font-faustina text-gold-primary">2014</p><p class="text-gray-700 mt-1">First asset and client</p></div>
      <div class="bg-white rounded-lg border border-stone-200 p-6"><p class="text-3xl font-bold font-faustina text-gold-primary">2025</p><p class="text-gray-700 mt-1">Formally incorporated</p></div>
      <div class="bg-white rounded-lg border border-stone-200 p-6"><p class="text-3xl font-bold font-faustina text-gold-primary">ACM WWW</p><p class="text-gray-700 mt-1">Published research, 2024</p></div>
    </div>
    <div class="mt-10 space-y-4 text-lg text-gray-700">
      <p>Formally incorporated in January 2025, JackLabs.ai unites six-plus years of production engineering with a company history that goes back to 2014: full-stack web application development, AI integration and research, and operational consulting for small to mid-sized businesses. Our background spans internal initiatives and professional contributions across industries, giving us a practical understanding of how technology drives real results.</p>
      <p>Today JackLabs.ai operates as an ethical, AI-enabled consultancy and development studio. We design and deploy targeted, secure, and human-aligned systems that enhance productivity, improve decision-making, and strengthen technical resilience.</p>
    </div>
  </div>
</section>
<section class="bg-white py-16 border-y border-stone-200">
  <div class="container mx-auto px-4 text-center">
    <p class="text-gold-primary tracking-widest text-sm font-bold font-faustina uppercase">Our mission</p>
    <div class="h-0.5 w-24 bg-gold-primary mx-auto mt-4"></div>
    <p class="text-2xl font-faustina text-zinc-800 max-w-3xl mx-auto mt-6 leading-relaxed">To make advanced technology practical, ethical, and accessible. We bridge the gap between innovation and execution, helping organisations adopt AI and automation responsibly. Every solution we build is designed to empower people, safeguard privacy, and deliver measurable impact without unnecessary complexity or hype.</p>
  </div>
</section>
<section id="leadership" class="bg-stone-50 py-16">
  %s
  %s
</section>
<section class="bg-white py-16 border-t border-stone-200">
  %s
  <div class="container mx-auto px-4 max-w-5xl">%s</div>
</section>
""" % (section_head("Leadership", "The people doing the work"), team_grid(),
       section_head("Toolkit", "Skills", "Six-plus years of production work across research, finance, identity, and automation."),
       skills_html())

page("about.html", "About | JackLabs.ai", "About", about)

# ---------------------------------------------------------------- services
PROJECTS = [
    ("Atlassian", "Enterprise identity at scale",
     "Drove the multi-org domain claim feature in Atlassian Guard across three teams. Adopted by 325 organisations including Ford, Disney, and DHL, enabling 157 new multi-org domains and 42,000 additional accounts inside two weeks. Also designed the Redis caching layer that cut data retrieval latency 25% and served 98% of requests from cache.",
     "325 orgs, $128K monthly revenue"),
    ("Amazon", "Serverless reliability automation",
     "Built dead-letter-queue recovery for distributed services using AWS Lambda and SQS, improving event recovery and uptime across microservices in a live production estate.",
     "DLQ recovery in production"),
    ("Cayman Islands Monetary Authority", "Regulatory analytics platform",
     "Built a full-stack analytics platform replacing legacy Excel workflows with automated report generation inside a newly formed statistics division. A secure C#/.NET Core backend modernised the financial reporting behind the CIMA banking statistical digest, supporting compliance and data-driven supervision in a regulated sector.",
     "New data science team funded"),
    ("RT Coopers Solicitors", "Legal document automation",
     "A web application that automates drafting for academic appeal documents, cutting the time taken to write them by 30% for a working practice.",
     "30% less drafting time"),
    ("BMT Solutions (Cayman)", "AI ticket triage",
     "Flask and IBM Granite integration that automatically triages incoming Jira tickets and routes them to the right owners.",
     "30% efficiency gain"),
    ("Caribbean Utilities Company", "Employment verification API",
     "An API-driven tool that generates employment verification letters automatically for Cayman's electricity provider, removing manual HR workload.",
     "10 minutes to seconds"),
    ("BMT Solutions (Cayman)", "Legal compliance agent",
     "An AI agent that analyses incoming email to identify unauthorised legal advice and applies intelligent routing workflows for law firm operations.",
     "Intelligent routing"),
    ("IT Innovation Centre", "Clinical machine learning pipeline",
     "Engineered an end-to-end ML pipeline for COPD exacerbation prediction, moving a proof-of-concept notebook to a containerised application with a clinician-facing interface. Presented to the European Commission and secured GBP 50,000 in research funding for the Centre.",
     "GBP 50,000 in research funding"),
    ("Pam's Kitchen, LLC", "Event flyer automation",
     "Prompt-engineered automation that replaced hours of design work per event flyer with a minutes-long process.",
     "Hours to minutes"),
    ("Musikage", "Channel growth automation",
     "Growth and automation scripts supporting channel expansion from 1K to 10K subscribers, with tooling for community analysis and intelligent promotion.",
     "1K to 10K subscribers"),
]

def project_cards():
    cards = []
    for co, name, desc, metric in PROJECTS:
        cards.append("""<div class="bg-white rounded-lg border border-stone-200 shadow-sm p-6">
  <p class="text-gold-primary font-faustina font-bold text-xs tracking-widest uppercase">%s</p>
  <h3 class="text-xl font-bold font-faustina text-zinc-800 mt-2 mb-2">%s</h3>
  <p class="text-gray-700">%s</p>
  <p class="inline-block mt-4 text-sm font-bold text-gold-primary border border-gold-primary rounded px-2 py-1">%s</p>
</div>""" % (co, name, desc, metric))
    return '<div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6 mt-10">%s</div>' % "".join(cards)

services = hero(
    "Services",
    "Targeted, secure, human-aligned systems",
    "Automation scripting, full-stack application development, AI integration and research, and operational consulting "
    "for small to mid-sized businesses. Every engagement is scoped to a measurable outcome.",
    compact=True,
) + """
<section class="bg-stone-50 py-16">
  %s
  <div class="container mx-auto px-4">%s</div>
</section>
<section class="bg-white py-16 border-y border-stone-200">
  %s
  <div class="container mx-auto px-4">
    <p class="text-lg text-gray-700 max-w-3xl mx-auto mt-6 text-center">Production-grade solutions delivered across technology, finance, research, and law, from global enterprises to regulatory authorities.</p>
    %s
  </div>
</section>
<section class="bg-stone-50 py-16">
  %s
  <div class="container mx-auto px-4 max-w-4xl text-lg text-gray-700">
    <p>Our founder's first-author paper, <em>An Investigation into the Feasibility of Performing Federated Learning on Social Linked Data Servers</em>, was published at the ACM International World Wide Web Conference 2024 in Singapore. It informs how we approach ethical, privacy-aligned AI integration for clients. Research is not decoration here: it is the reason the guardrails hold.</p>
  </div>
</section>
""" % (section_head("Capabilities", "Core areas of expertise"), service_cards(),
       section_head("Portfolio", "Selected work"), project_cards(),
       section_head("Research &amp; development", "Privacy-preserving AI")) + cta(
    "Next step",
    "Tell us what you are trying to build, and we will tell you what it actually takes.",
    "contact.html", "Start a project")

page("services.html", "Services | JackLabs.ai", "Services", services)

# ---------------------------------------------------------------- contact
contact = hero(
    "Contact",
    "Let us hear what you are working on",
    "Whether you are exploring AI integration, web development, or process automation, we are ready to help. Clear "
    "communication, and solutions built to perform.",
    compact=True,
) + """
<section class="bg-stone-50 py-16">
  <div class="container mx-auto px-4 max-w-4xl">
    <div class="grid grid-cols-1 md:grid-cols-3 gap-6">
      <div class="bg-white rounded-lg border border-stone-200 shadow-sm p-6 text-center">
        <div class="h-0.5 w-12 bg-gold-primary mx-auto mb-4"></div>
        <p class="text-gold-primary font-faustina font-bold text-xs tracking-widest uppercase">Email</p>
        <a class="block mt-2 text-lg text-zinc-800 hover:text-gold-primary" href="mailto:info@jacklabs.ai">info@jacklabs.ai</a>
      </div>
      <div class="bg-white rounded-lg border border-stone-200 shadow-sm p-6 text-center">
        <div class="h-0.5 w-12 bg-gold-primary mx-auto mb-4"></div>
        <p class="text-gold-primary font-faustina font-bold text-xs tracking-widest uppercase">Based in</p>
        <p class="mt-2 text-lg text-zinc-800">Seattle, Washington, US</p>
      </div>
      <div class="bg-white rounded-lg border border-stone-200 shadow-sm p-6 text-center">
        <div class="h-0.5 w-12 bg-gold-primary mx-auto mb-4"></div>
        <p class="text-gold-primary font-faustina font-bold text-xs tracking-widest uppercase">Working model</p>
        <p class="mt-2 text-lg text-zinc-800">Remote-first and distributed</p>
      </div>
    </div>
    <div class="bg-white rounded-lg border border-stone-200 shadow-sm p-8 mt-8 text-center">
      <p class="text-gold-primary font-faustina font-bold text-xs tracking-widest uppercase">Satisfaction guaranteed</p>
      <p class="text-gray-700 mt-3 text-lg">We deliver results you can trust, with clear communication and solutions built to perform.</p>
      <a class="group relative inline-flex items-center justify-center px-8 py-4 mt-6 font-bold text-lg text-white bg-gold-primary rounded-full transition-all duration-300 ease-in-out overflow-hidden hover:bg-zinc-900" href="mailto:info@jacklabs.ai?subject=Project%20inquiry%20for%20jacklabs.ai">
        <span class="z-10 mr-10">Email us</span>
        <span class="absolute right-3 top-1/2 -translate-y-1/2 w-8 h-8 bg-white rounded-full flex items-center justify-center text-gold-primary">
          <svg class="w-5 h-5" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" stroke-width="2" stroke="currentColor" fill="none" stroke-linecap="round" stroke-linejoin="round"><line x1="5" y1="12" x2="19" y2="12"></line><line x1="15" y1="16" x2="19" y2="12"></line><line x1="15" y1="8" x2="19" y2="12"></line></svg>
        </span>
      </a>
    </div>
    <div class="grid grid-cols-1 md:grid-cols-3 gap-6 mt-10 text-center">
      <div><p class="text-gold-primary font-faustina font-bold">01</p><p class="text-gray-700 mt-1">We review your inquiry and outline a proposal.</p></div>
      <div><p class="text-gold-primary font-faustina font-bold">02</p><p class="text-gray-700 mt-1">We discuss it together.</p></div>
      <div><p class="text-gold-primary font-faustina font-bold">03</p><p class="text-gray-700 mt-1">We get to work.</p></div>
    </div>
  </div>
</section>
"""

page("contact.html", "Contact | JackLabs.ai", "Contact", contact)

# ---------------------------------------------------------------- 404 + robots
notfound = hero(
    "404",
    "That page does not exist",
    "The link you followed is dead or was never here. The rest of the site is one click away.",
    compact=True,
) + """
<section class="bg-stone-50 py-16">
  <div class="container mx-auto px-4 text-center">
    <a class="inline-flex items-center justify-center px-8 py-4 font-bold text-white bg-gold-primary rounded-full hover:bg-zinc-900 transition-colors duration-300" href="index.html">Back to the home page</a>
  </div>
</section>
"""
page("404.html", "Page not found | JackLabs.ai", "Home", notfound)

(HERE / "robots.txt").write_text(
    "User-agent: *\nAllow: /\nSitemap: https://jacklabs.ai/sitemap.xml\n", encoding="utf-8")
(HERE / "sitemap.xml").write_text(
    '<?xml version="1.0" encoding="UTF-8"?>\n'
    '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "".join('  <url><loc>https://jacklabs.ai/%s</loc></url>\n' % p
              for p in ("", "about.html", "services.html", "contact.html"))
    + "</urlset>\n", encoding="utf-8")
print("wrote robots.txt, sitemap.xml")

# ---------------------------------------------------------------- dash gate
import audit_dashes
if audit_dashes.main() != 0:
    raise SystemExit("Dash audit failed: fix the hits above before shipping.")
print("done")
