#!/usr/bin/env python3
"""JackLabs.ai one-page site builder.

The site is ONE page (index.html) plus lumen.html and three small lead pages
(about.html, services.html, contact.html) that send old addresses to the right
section. The HTML below is the shipped source of truth: run this file to write
the pages, sitemap.xml and robots.txt again, then it runs the dash audit.

Styles live in assets/onepage.css and behaviour in assets/onepage.js; both are
referenced with a version query (v=onepage-2) so browsers pick up changes.
"""
import pathlib

HERE = pathlib.Path(__file__).parent

index_html = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>JackLabs.ai | IT Services and IT Consulting</title>
<meta name="description" content="JackLabs.ai is an ethical, AI-enabled consultancy and development studio: full-stack engineering, AI integration, data analysis, and cybersecurity strategy.">
<link rel="canonical" href="https://jacklabs.ai/">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Faustina:ital,wght@0,400;0,500;0,600;0,700;1,400&family=EB+Garamond:wght@400;500;700&display=swap" rel="stylesheet">
<link rel="icon" type="image/png" href="assets/logo.png">
<link rel="stylesheet" href="assets/onepage.css?v=onepage-2">
</head>
<body>
<a class="skip" href="#services">Skip to content</a>

<header class="top" id="top">
  <div class="top-in">
    <a class="brand" href="#home" aria-label="JackLabs.ai, top of page">
      <img src="assets/logo.png" alt="JackLabs AI logo" width="40" height="40">
      <span>JackLabs.ai</span>
    </a>
    <nav class="menu" id="site-menu" aria-label="Sections">
      <ul id="menu-list">
        <li><a href="#services">Services</a></li>
        <li><a href="#work">Work</a></li>
        <li><a href="#clients">Clients</a></li>
        <li><a href="#skills">Skills</a></li>
        <li><a href="#team">Team</a></li>
        <li><a href="#story">Story</a></li>
        <li><a href="#contact">Contact</a></li>
        <li><a href="lumen.html">Lumen</a></li>
      </ul>
    </nav>
    <button class="menu-btn" id="menu-toggle" type="button" aria-expanded="false" aria-controls="site-menu">
      <span class="sr">Open menu</span>
      <svg viewBox="0 0 24 24" aria-hidden="true" width="26" height="26"><path d="M4 7h16M4 12h16M4 17h16" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round"></path></svg>
    </button>
  </div>
</header>

<main>

<section class="band dark hero" id="home">
  <div class="wrap hero-in">
    <div class="hero-text">
      <h1>Welcome to JackLabs</h1>
      <p class="hero-line">IT Services and IT Consulting</p>
      <p class="lead">JackLabs.ai is a remote-first, distributed team of software engineers, AI researchers, and operations specialists. We build custom software, integrate artificial intelligence responsibly, and help organisations get real, measurable results out of the tools they already pay for.</p>
      <p class="hero-cta"><a class="btn" href="#contact">Get in touch</a></p>
    </div>
    <div class="hero-art"><img src="assets/skyline.jpg" alt="Seattle skyline at dusk" width="640" height="400"></div>
  </div>
</section>

<section class="band light" id="services">
  <div class="wrap">
    <p class="num">01</p>
    <h2>Services</h2>
    <p class="sub">Targeted, secure, human-aligned systems</p>
    <p class="intro">Automation scripting, full-stack application development, AI integration and research, and operational consulting for small to mid-sized businesses. Every engagement is scoped to a measurable outcome.</p>
    <div class="cards">
      <article class="card reveal"><p class="card-n">01</p><h3>Full-stack development</h3><p>Custom web applications built and maintained end to end, from data layer to interface, with security designed in rather than bolted on.</p></article>
      <article class="card reveal"><p class="card-n">02</p><h3>AI integration</h3><p>Large language models and automation wired into real business workflows, with evaluation, guardrails, and privacy boundaries that hold up in production.</p></article>
      <article class="card reveal"><p class="card-n">03</p><h3>Data analysis and insights</h3><p>Statistical modelling, pipelines, and reporting that replace manual spreadsheets with automated, auditable insight.</p></article>
      <article class="card reveal"><p class="card-n">04</p><h3>Cybersecurity strategy</h3><p>Threat modelling, secure API design, identity management, and GDPR-aligned architecture for regulated environments.</p></article>
    </div>
    <p class="more"><a class="btn-line" href="#contact">Start a project</a></p>
  </div>
</section>

<section class="band white" id="work">
  <div class="wrap">
    <p class="num">02</p>
    <h2>Work</h2>
    <p class="sub">Production-grade solutions across technology, finance, research, and law</p>
    <p class="intro">From global enterprises to regulatory authorities.</p>
    <div class="cards">
      <article class="card reveal"><p class="client">Atlassian</p><h3>Enterprise identity at scale</h3><p>Drove the multi-org domain claim feature in Atlassian Guard across three teams. Adopted by 325 organisations including Ford, Disney, and DHL, enabling 157 new multi-org domains and 42,000 additional accounts inside two weeks. Also designed the Redis caching layer that cut data retrieval latency 25% and served 98% of requests from cache.</p><p class="result">325 orgs, $128K monthly revenue</p></article>
      <article class="card reveal"><p class="client">Amazon</p><h3>Serverless reliability automation</h3><p>Built dead-letter-queue recovery for distributed services using AWS Lambda and SQS, improving event recovery and uptime across microservices in a live production estate.</p><p class="result">DLQ recovery in production</p></article>
      <article class="card reveal"><p class="client">Cayman Islands Monetary Authority</p><h3>Regulatory analytics platform</h3><p>Built a full-stack analytics platform replacing legacy Excel workflows with automated report generation inside a newly formed statistics division. A secure C#/.NET Core backend modernised the financial reporting behind the CIMA banking statistical digest, supporting compliance and data-driven supervision in a regulated sector.</p><p class="result">New data science team funded</p></article>
      <article class="card reveal"><p class="client">RT Coopers Solicitors</p><h3>Legal document automation</h3><p>A web application that automates drafting for academic appeal documents, cutting the time taken to write them by 30% for a working practice.</p><p class="result">30% less drafting time</p></article>
      <article class="card reveal"><p class="client">BMT Solutions (Cayman)</p><h3>AI ticket triage</h3><p>Flask and IBM Granite integration that automatically triages incoming Jira tickets and routes them to the right owners.</p><p class="result">30% efficiency gain</p></article>
      <article class="card reveal"><p class="client">Caribbean Utilities Company</p><h3>Employment verification API</h3><p>An API-driven tool that generates employment verification letters automatically for Cayman's electricity provider, removing manual HR workload.</p><p class="result">10 minutes to seconds</p></article>
      <article class="card reveal"><p class="client">BMT Solutions (Cayman)</p><h3>Legal compliance agent</h3><p>An AI agent that analyses incoming email to identify unauthorised legal advice and applies intelligent routing workflows for law firm operations.</p><p class="result">Intelligent routing</p></article>
      <article class="card reveal"><p class="client">IT Innovation Centre</p><h3>Clinical machine learning pipeline</h3><p>Engineered an end-to-end ML pipeline for COPD exacerbation prediction, moving a proof-of-concept notebook to a containerised application with a clinician-facing interface. Presented to the European Commission and secured GBP 50,000 in research funding for the Centre.</p><p class="result">GBP 50,000 in research funding</p></article>
      <article class="card reveal"><p class="client">Pam's Kitchen, LLC</p><h3>Event flyer automation</h3><p>Prompt-engineered automation that replaced hours of design work per event flyer with a minutes-long process.</p><p class="result">Hours to minutes</p></article>
      <article class="card reveal"><p class="client">Musikage</p><h3>Channel growth automation</h3><p>Growth and automation scripts supporting channel expansion from 1K to 10K subscribers, with tooling for community analysis and intelligent promotion.</p><p class="result">1K to 10K subscribers</p></article>
    </div>
  </div>
</section>

<section class="band light" id="clients">
  <div class="wrap">
    <p class="num">03</p>
    <h2>Clients</h2>
    <p class="sub">Organisations our engineers have delivered for</p>
    <ul class="logos">
      <li><img src="assets/logos/atlassian.svg" alt="" width="96" height="32"><span>Atlassian</span></li>
      <li><img src="assets/logos/amazon-wordmark.svg" alt="" width="96" height="32"><span>Amazon</span></li>
      <li><img src="assets/logos/cima.png" alt="" width="96" height="32"><span>Cayman Islands Monetary Authority</span></li>
      <li><img src="assets/logos/rtcoopers.png" alt="" width="96" height="32"><span>RT Coopers Solicitors</span></li>
      <li><img src="assets/logos/bmt.png" alt="" width="96" height="32"><span>BMT Solutions</span></li>
      <li><img src="assets/logos/cuc.svg" alt="" width="96" height="32"><span>Caribbean Utilities Company</span></li>
      <li><img src="assets/logos/itic.png" alt="" width="96" height="32"><span>IT Innovation Centre</span></li>
      <li><img src="assets/logos/pams.png" alt="" width="96" height="32"><span>Pam's Kitchen</span></li>
      <li><img src="assets/logos/musikage.png" alt="" width="96" height="32"><span>Musikage</span></li>
    </ul>
  </div>
</section>

<section class="band dark" id="skills">
  <div class="wrap">
    <p class="num">04</p>
    <h2>Skills</h2>
    <p class="sub">Six-plus years of production work across research, finance, identity, and automation</p>
    <div class="groups">
      <div class="group"><h3>AI and machine learning</h3><p>PyTorch, scikit-learn, Large Language Models, Deep Learning, Classical ML, Computer Vision, Federated Learning</p></div>
      <div class="group"><h3>Data and analytics</h3><p>pandas, NumPy, matplotlib, PostgreSQL, Microsoft SQL Server, Statistical Modeling, Data Visualization</p></div>
      <div class="group"><h3>Languages</h3><p>Python, SQL, R, Java, C#, JavaScript, TypeScript, HTML, CSS</p></div>
      <div class="group"><h3>Frameworks and tools</h3><p>Flask, .NET Core, Spring Boot, Vue.js, Node.js, Redis, Docker, Kubernetes, Git, Linux CLI</p></div>
      <div class="group"><h3>Cloud and infrastructure</h3><p>AWS Lambda, SQS, CloudWatch, Microsoft Azure, Infrastructure-as-Code, Kubernetes Deployment</p></div>
      <div class="group"><h3>AI integration and automation</h3><p>OpenAI API, IBM Granite, Prompt Engineering, Workflow Automation, Intelligent Document Generation</p></div>
      <div class="group"><h3>Cybersecurity and systems</h3><p>Threat Modeling, Secure API Design, Identity Management, GDPR-Compliant Architecture</p></div>
      <div class="group"><h3>Productivity and research</h3><p>Jira, Confluence, Trello, Agile / Scrum, Privacy-Preserving AI, Data Ethics, Federated Systems, Statistical Research Methods</p></div>
    </div>
  </div>
</section>

<section class="band light" id="team">
  <div class="wrap">
    <p class="num">05</p>
    <h2>Team</h2>
    <p class="sub">The people doing the work</p>
    <div class="team">
      <article class="person reveal">
        <img class="person-photo" src="assets/nayil.jpg" alt="Nayil R. Arana" width="800" height="1000">
        <h3>Nayil R. Arana, MS</h3>
        <p class="role">Managing Director</p>
        <p>Nayil R. Arana, MS is the Managing Director of JackLabs.ai. His work sits at the intersection of software engineering, AI integration, and applied research. Alongside building JackLabs.ai from its roots in 2014, he has held engineering roles at leading technology companies including Atlassian and Amazon, and has developed statistical software for the Cayman Islands Monetary Authority. He now sets the firm's technical and commercial direction, advancing its mission to deliver ethical, secure, and scalable systems for modern organisations.</p>
      </article>
      <article class="person reveal">
        <div class="mono" aria-hidden="true"><span>AA</span><small>Principal Consultant</small></div>
        <h3>Amana Antoinette</h3>
        <p class="role">Principal Consultant, People, Clients &amp; PR</p>
        <p>Amana Antoinette is Principal Consultant for People, Clients and Public Relations at JackLabs.ai. She brings more than ten years of leading and coaching teams in fast-moving, customer-facing businesses across the United States, with hands-on experience in hiring, training, scheduling, and compliance. At JackLabs she looks after the people doing the work and the clients they do it for, from the first conversation to the final handover.</p>
      </article>
      <article class="person reveal">
        <div class="mono" aria-hidden="true"><span>PS</span><small>Principal Consultant</small></div>
        <h3>Pablo Solares</h3>
        <p class="role">Principal Consultant, Animation</p>
        <p>Pablo Solares leads animation at JackLabs.ai, bringing music, stories, and ideas to life on screen.</p>
      </article>
      <article class="person reveal">
        <div class="mono" aria-hidden="true"><span>NC</span><small>Senior Consultant</small></div>
        <h3>NeonCryptid</h3>
        <p class="role">Senior Consultant, Music Production</p>
        <p>NeonCryptid is a music arranger and producer who has worked with Musikage on 8-bit and 16-bit releases, and advises JackLabs.ai on composition, arrangement, and sound.</p>
      </article>
      <article class="person reveal">
        <div class="mono" aria-hidden="true"><span>DM</span><small>Consultant</small></div>
        <h3>Devante Mount</h3>
        <p class="role">Consultant, AI Research</p>
        <p>Devante Mount advises JackLabs.ai on AI research, helping to explore new ideas and find where they can be useful in practice.</p>
      </article>
      <article class="person reveal">
        <div class="mono" aria-hidden="true"><span>JP</span><small>Research Assistant</small></div>
        <h3>Joshua Purewal</h3>
        <p class="role">Research Assistant - AI/ML Systems</p>
        <p>Joshua Purewal is a Research Assistant in AI/ML Systems at JackLabs.ai and an engineering student at Birmingham City University. Recent projects include a portfolio analytics app built with Python, a prototype app that helps friends build good habits together, and a team design for a drone that carries basic medical supplies. At JackLabs, Joshua supports research on machine learning systems, from early experiments to working prototypes.</p>
      </article>
    </div>
  </div>
</section>

<section class="band dark" id="story">
  <div class="wrap">
    <p class="num">06</p>
    <h2>Story</h2>
    <p class="sub">Six-plus years of production engineering, founded in 2014</p>
    <div class="facts">
      <div class="fact"><p class="fact-big">2014</p><p>JackLabs.ai began with the acquisition of its first asset and internal client, the digital brand and multimedia presence Musikage. What started as a technical and creative experiment became the foundation for a modern, scalable software practice.</p></div>
      <div class="fact"><p class="fact-big">2025</p><p>Formally incorporated in January 2025, JackLabs.ai unites six-plus years of production engineering with a company history that goes back to 2014.</p></div>
      <div class="fact"><p class="fact-big">ACM WWW 2024</p><p>Published research: a first-author paper on federated learning on social linked data servers, presented at the ACM International World Wide Web Conference 2024 in Singapore.</p></div>
    </div>
    <div class="mission">
      <h3>Our mission</h3>
      <p>To make advanced technology practical, ethical, and accessible. We bridge the gap between innovation and execution, helping organisations adopt AI and automation responsibly. Every solution we build is designed to empower people, safeguard privacy, and deliver measurable impact without unnecessary complexity or hype.</p>
    </div>
  </div>
</section>

<section class="band light" id="contact">
  <div class="wrap">
    <p class="num">07</p>
    <h2>Contact</h2>
    <p class="sub">Let us hear what you are working on</p>
    <p class="intro">Whether you are exploring AI integration, web development, or process automation, we are ready to help. Clear communication, and solutions built to perform.</p>
    <div class="facts contact-facts">
      <div class="fact"><h3>Email</h3><p><a href="mailto:info@jacklabs.ai">info@jacklabs.ai</a></p></div>
      <div class="fact"><h3>Based in</h3><p>Seattle, Washington, US</p></div>
      <div class="fact"><h3>Working model</h3><p>Remote-first and distributed</p></div>
    </div>
    <ol class="steps">
      <li>We review your inquiry and outline a proposal.</li>
      <li>We discuss it together.</li>
      <li>We get to work.</li>
    </ol>
    <p class="more"><a class="btn" href="mailto:info@jacklabs.ai">Email us</a></p>
    <p class="small">Satisfaction guaranteed. We deliver results you can trust, with clear communication and solutions built to perform.</p>
  </div>
</section>

</main>

<footer class="foot">
  <div class="wrap foot-grid">
    <div>
      <p class="foot-h">JackLabs AI</p>
      <p>Practical, ethical, human-aligned technology. Software engineering, AI integration, data, and security consulting.</p>
    </div>
    <div>
      <p class="foot-h">Sections</p>
      <ul>
        <li><a href="#services">Services</a></li>
        <li><a href="#work">Work</a></li>
        <li><a href="#team">Team</a></li>
        <li><a href="#story">Story</a></li>
        <li><a href="#contact">Contact</a></li>
        <li><a href="lumen.html">Lumen</a></li>
      </ul>
    </div>
    <div>
      <p class="foot-h">Contact</p>
      <p>Seattle, Washington, US</p>
      <p><a href="mailto:info@jacklabs.ai">info@jacklabs.ai</a></p>
      <p>Remote-first, distributed team</p>
      <p><a href="https://www.linkedin.com/company/jacklabs/">LinkedIn</a> &middot; <a href="https://github.com/NayilRArana">GitHub</a></p>
    </div>
  </div>
  <div class="foot-bottom">
    <p>&copy; 2026 Jack's Holding and Consulting Company, LLC. All rights reserved.</p>
  </div>
</footer>

<script src="assets/onepage.js?v=onepage-2" defer></script>
</body>
</html>
"""

lumen_html = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Lumen | JackLabs.ai</title>
<meta name="description" content="Lumen, a JackLabs.ai project. Testers only for now; it opens soon.">
<link rel="icon" type="image/png" href="assets/logo.png">
<link href="https://fonts.googleapis.com/css2?family=Faustina:wght@400;700&family=EB+Garamond:wght@400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/onepage.css?v=onepage-2">
</head>
<body>
<header class="top">
  <div class="top-in">
    <a class="brand" href="index.html#top"><img src="assets/logo.png" alt="JackLabs AI logo" width="40" height="40"><span>JackLabs.ai</span></a>
    <nav class="menu" id="site-menu" aria-label="Sections">
      <ul id="menu-list">
        <li><a href="index.html#services">Services</a></li>
        <li><a href="index.html#work">Work</a></li>
        <li><a href="index.html#clients">Clients</a></li>
        <li><a href="index.html#skills">Skills</a></li>
        <li><a href="index.html#team">Team</a></li>
        <li><a href="index.html#story">Story</a></li>
        <li><a href="index.html#contact">Contact</a></li>
        <li><a href="lumen.html" aria-current="page">Lumen</a></li>
      </ul>
    </nav>
    <button class="menu-btn" id="menu-toggle" type="button" aria-expanded="false" aria-controls="site-menu">
      <span class="sr">Open menu</span>
      <svg viewBox="0 0 24 24" aria-hidden="true" width="26" height="26"><path d="M4 7h16M4 12h16M4 17h16" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round"></path></svg>
    </button>
  </div>
</header>
<main class="plain">
  <h1>Lumen</h1>
  <p>Lumen is a JackLabs.ai project. It is in testing with a small group of testers only.</p>
  <p>It opens soon. Until then there is nothing to sign in to here.</p>
  <p>Questions: <a href="mailto:info@jacklabs.ai">info@jacklabs.ai</a>. Back to the <a href="index.html">home page</a>.</p>
</main>
<script src="assets/onepage.js?v=onepage-2" defer></script>
</body>
</html>
"""

about_html = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta http-equiv="refresh" content="0; url=index.html#team">
<link rel="canonical" href="https://jacklabs.ai/#team">
<title>About | JackLabs.ai</title>
<link rel="stylesheet" href="assets/onepage.css?v=onepage-2">
</head>
<body>
<main class="plain">
  <h1>About</h1>
  <p>The team now lives on one page. <a href="index.html#team">Go to the team</a>.</p>
</main>
</body>
</html>
"""

services_html = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta http-equiv="refresh" content="0; url=index.html#services">
<link rel="canonical" href="https://jacklabs.ai/#services">
<title>Services | JackLabs.ai</title>
<link rel="stylesheet" href="assets/onepage.css?v=onepage-2">
</head>
<body>
<main class="plain">
  <h1>Services</h1>
  <p>Our services now live on one page. <a href="index.html#services">Go to services</a>.</p>
</main>
</body>
</html>
"""

contact_html = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta http-equiv="refresh" content="0; url=index.html#contact">
<link rel="canonical" href="https://jacklabs.ai/#contact">
<title>Contact | JackLabs.ai</title>
<link rel="stylesheet" href="assets/onepage.css?v=onepage-2">
</head>
<body>
<main class="plain">
  <h1>Contact</h1>
  <p>Contact details now live on one page. <a href="index.html#contact">Go to contact</a>.</p>
</main>
</body>
</html>
"""

SITEMAP = """<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url><loc>https://jacklabs.ai/</loc></url>
  <url><loc>https://jacklabs.ai/lumen.html</loc></url>
</urlset>
"""

ROBOTS = "User-agent: *\r\nAllow: /\r\nSitemap: https://jacklabs.ai/sitemap.xml\r\n"

FILES = {
    "index.html": index_html,
    "lumen.html": lumen_html,
    "about.html": about_html,
    "services.html": services_html,
    "contact.html": contact_html,
    "sitemap.xml": SITEMAP,
    "robots.txt": ROBOTS,
}


def main():
    for name, text in FILES.items():
        (HERE / name).write_bytes(text.encode("utf-8"))
        print("wrote", name)
    import audit_dashes
    if audit_dashes.main() != 0:
        raise SystemExit("Dash audit failed: fix the hits above before shipping.")
    print("done")


if __name__ == "__main__":
    main()
