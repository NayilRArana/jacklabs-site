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
        <li><a href="lumen.html">Team sign in</a></li>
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
        <li><a href="lumen.html">Team sign in</a></li>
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
<title>Workspace | Lumen | JackLabs.ai</title>
<style>
/* Lumen avatar component (same-origin, no requests).
   Usage: put data-lumen-avatar on a wrapper that contains one SVG figure,
   optional [data-la-mood] buttons and a [data-lumen-poses] grid. The component
   adds mood syncing, a pose grid, pointer gaze, tap-to-cycle and a talking
   mouth. It never opens chat and never asks for sign in. */

[data-lumen-avatar] {
  --la-ink: #10241d;
  --la-gold: #f2c14b;
  --la-green: #1f7a4d;
  --la-card: #fbfdf8;
  --la-line: #c4d3c4;
  display: grid;
  gap: 10px;
  justify-items: center;
  width: 100%;
}

[data-lumen-avatar] .fig {
  width: clamp(190px, 24vw, 300px);
  max-width: 44vw;
  height: auto;
  display: block;
  margin: 0 auto;
  cursor: pointer;
  touch-action: manipulation;
}

[data-lumen-avatar] .fig:focus-visible {
  outline: 3px solid var(--la-gold);
  outline-offset: 4px;
  border-radius: 50%;
}

[data-lumen-avatar] .la-controls {
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
  justify-content: center;
  width: 100%;
}

[data-lumen-avatar] .la-controls button {
  font: inherit;
  font-size: 14px;
  line-height: 1.2;
  min-height: 38px;
  padding: 6px 12px;
  border: 1px solid var(--la-line);
  background: var(--la-card);
  color: var(--la-ink);
  border-radius: 999px;
  cursor: pointer;
}

[data-lumen-avatar] .la-controls button[aria-pressed="true"] {
  background: var(--la-green);
  border-color: var(--la-green);
  color: #fff;
}

[data-lumen-avatar] .la-controls button:focus-visible,
[data-lumen-avatar] .la-grid button:focus-visible {
  outline: 3px solid var(--la-gold);
  outline-offset: 2px;
}

[data-lumen-avatar] .la-hint {
  margin: 0;
  font-size: 13px;
  opacity: .78;
  text-align: center;
}

[data-lumen-avatar] details {
  width: 100%;
  max-width: 340px;
}

[data-lumen-avatar] summary {
  cursor: pointer;
  font-size: 14px;
  padding: 6px 0;
}

[data-lumen-avatar] .la-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(110px, 1fr));
  gap: 8px;
  margin-top: 8px;
}

[data-lumen-avatar] .la-grid button {
  display: grid;
  gap: 4px;
  justify-items: center;
  padding: 6px;
  border: 1px solid var(--la-line);
  background: var(--la-card);
  color: var(--la-ink);
  border-radius: 8px;
  cursor: pointer;
  font: inherit;
  font-size: 12px;
}

[data-lumen-avatar] .la-grid button[aria-pressed="true"] {
  border-color: var(--la-green);
  box-shadow: 0 0 0 2px var(--la-green);
}

[data-lumen-avatar] .la-grid svg {
  width: 100%;
  height: auto;
  display: block;
}

[data-lumen-avatar] .la-grid svg * {
  animation: none !important;
}

/* moods */
[data-lumen-avatar] .sleep,
[data-lumen-avatar] .think,
[data-lumen-avatar] .joy,
[data-lumen-avatar] .talk-mouth { display: none; }

[data-lumen-avatar] [data-s="rest"] .sleep,
[data-lumen-avatar] [data-s="think"] .think,
[data-lumen-avatar] [data-s="happy"] .joy,
[data-lumen-avatar] [data-s="talk"] .talk-mouth { display: block; }

[data-lumen-avatar] [data-s="rest"] .open,
[data-lumen-avatar] [data-s="happy"] .open,
[data-lumen-avatar] [data-s="rest"] .smile,
[data-lumen-avatar] [data-s="think"] .smile,
[data-lumen-avatar] [data-s="talk"] .smile { display: none; }

[data-lumen-avatar] [data-s="talk"] .open { display: block; }

/* motion */
[data-lumen-avatar] .body { animation: la-bob 3.4s ease-in-out infinite; }
[data-lumen-avatar] .pHairB { transform-origin: 200px 120px; animation: la-sway 3.2s ease-in-out infinite alternate; }
[data-lumen-avatar] .sprout { transform-origin: 200px 76px; animation: la-sway 3s ease-in-out infinite alternate; }
[data-lumen-avatar] .orb { animation: la-orb 2.6s ease-in-out infinite; }
[data-lumen-avatar] .lids { opacity: 0; animation: la-blink 4.6s infinite; }
[data-lumen-avatar] [data-s="happy"] .wave { animation: la-wave .7s ease-in-out infinite alternate; }
[data-lumen-avatar] [data-s="think"] .think circle { animation: la-drift 2.8s ease-in-out infinite; }
[data-lumen-avatar] [data-s="think"] .think circle:nth-child(2) { animation-delay: .5s; }
[data-lumen-avatar] [data-s="think"] .think circle:nth-child(3) { animation-delay: 1s; }
[data-lumen-avatar] [data-s="talk"] .body { animation: la-talk-bob .45s ease-in-out infinite alternate; }
[data-lumen-avatar] [data-s="talk"] .talk-mouth {
  animation: la-mouth .32s ease-in-out infinite alternate;
  transform-box: view-box;
  transform-origin: 200px 224px;
}

@keyframes la-bob { 50% { transform: translateY(-4px); } }
@keyframes la-orb { 50% { transform: translateY(-7px); } }
@keyframes la-sway { from { transform: rotate(-5deg); } to { transform: rotate(6deg); } }
@keyframes la-blink { 0%, 94%, 100% { opacity: 0; } 96%, 98% { opacity: 1; } }
@keyframes la-wave { from { transform: rotate(-7deg); } to { transform: rotate(9deg); } }
@keyframes la-drift { 0%, 100% { transform: translateY(0) scale(1); opacity: .9; } 50% { transform: translateY(-6px) scale(1.12); opacity: 1; } }
@keyframes la-talk-bob { from { transform: translateY(0); } to { transform: translateY(-3px); } }
@keyframes la-mouth { from { transform: scaleY(.82); } to { transform: scaleY(1.18); } }

@media (prefers-reduced-motion: reduce) {
  [data-lumen-avatar] .body,
  [data-lumen-avatar] .pHairB,
  [data-lumen-avatar] .sprout,
  [data-lumen-avatar] .orb,
  [data-lumen-avatar] .lids,
  [data-lumen-avatar] [data-s="happy"] .wave,
  [data-lumen-avatar] [data-s="think"] .think circle,
  [data-lumen-avatar] [data-s="talk"] .body,
  [data-lumen-avatar] [data-s="talk"] .talk-mouth { animation: none !important; }
}
</style>
<script>
/* Lumen avatar component (same-origin, no requests, no dependencies).
 *
 * Usage:
 *   <div data-lumen-avatar>
 *     <svg class="fig" viewBox="..." role="img" aria-label="..."> ...figure... </svg>
 *     <div class="la-controls">
 *       <button type="button" data-la-mood="idle" aria-pressed="true">Hello</button>
 *       ...
 *     </div>
 *     <details><summary>Poses</summary><div class="la-grid" data-lumen-poses></div></details>
 *   </div>
 *
 * The component reads the figure already in the page, adds a talking mouth,
 * builds the pose grid, follows the pointer with the eyes and changes pose on
 * tap. It never opens chat, never asks for sign in and makes no requests.
 */
(function () {
  'use strict';

  var NS = 'http://www.w3.org/2000/svg';
  var INK = '#10241d', SKIN = '#8d5836', SOCK = '#1b2a2c', BOOT = '#1f7a4d',
      GLOVE = '#17211f', GOLD = '#f2c14b', MINT = '#3fbf7b', SKIRT = '#1d4a3a',
      WOOD = '#8a5a34';
  var L = [146, 266], R = [254, 266];

  function mix(a, b, t) { return [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t]; }
  function add(a, v, k) { k = k || 1; return [a[0] + v[0] * k, a[1] + v[1] * k]; }
  function dir(a, b) {
    var d = Math.hypot(b[0] - a[0], b[1] - a[1]) || 1;
    return [(b[0] - a[0]) / d, (b[1] - a[1]) / d];
  }
  function cap(j, g, c) {
    var a = j[0], b = j[1], ra = j[2], rb = j[3], f = j[4], ends = j[5] || 3;
    var uv = dir(a, b), A = ra + g, B = rb + g;
    function p(q, r) { return (q[0] - uv[0] * r) + ' ' + (q[1] + uv[1] * r); }
    var s = '<path fill="' + (c || f) + '" d="M' + p(a, A) + 'L' + p(b, B) + 'L' + p(b, -B) + 'L' + p(a, -A) + 'Z"/>';
    if (ends & 1) s += '<circle cx="' + a[0] + '" cy="' + a[1] + '" r="' + A + '" fill="' + (c || f) + '"/>';
    if (ends & 2) s += '<circle cx="' + b[0] + '" cy="' + b[1] + '" r="' + B + '" fill="' + (c || f) + '"/>';
    return s;
  }
  function limb(joints) {
    return joints.map(function (j) { return cap(j, 2.4, INK); }).join('') +
           joints.map(function (j) { return cap(j, -0.9); }).join('');
  }
  function line(d, w, c) {
    return '<path d="' + d + '" fill="none" stroke="' + INK + '" stroke-width="' + (w + 6) + '" stroke-linecap="round" stroke-linejoin="round"/>' +
           '<path d="' + d + '" fill="none" stroke="' + c + '" stroke-width="' + w + '" stroke-linecap="round" stroke-linejoin="round"/>';
  }
  function across(a, b, t, r, w, c) {
    var p = mix(a, b, t), uv = dir(a, b);
    return '<path stroke="' + c + '" stroke-width="' + w + '" d="M' + (p[0] - uv[1] * r) + ' ' + (p[1] + uv[0] * r) + 'L' + (p[0] + uv[1] * r) + ' ' + (p[1] - uv[0] * r) + '"/>';
  }
  function leg(j) {
    var h = j[0], k = j[1], a = j[2], f = j[3];
    var s = mix(h, k, 0.56), c = mix(k, a, 0.32), b = mix(k, a, 0.68);
    return limb([[h, s, 27, 22, SKIN], [s, k, 22, 16, SOCK, 2], [k, c, 16, 16, SOCK], [c, a, 16, 10, SOCK], [b, a, 13, 11, BOOT, 2], [a, add(a, f), 11, 8, BOOT]]) +
           across(h, k, 0.56, 23.5, 14, INK) + across(h, k, 0.56, 21.5, 8, MINT) + across(k, a, 0.68, 12.5, 4, GOLD);
  }
  function flap(j) {
    var h = j[0], k = j[1], e = mix(h, k, 0.46), uv = dir(h, k);
    return cap([h, e, 30, 31, SKIRT, 1], 2.4, INK) + cap([h, e, 30, 31, SKIRT, 1], -0.9) +
           [-14, 2, 17].map(function (o) {
             return '<path stroke="#12342a" stroke-width="5" d="M' + (h[0] - uv[0] * o + uv[1] * 8) + ' ' + (h[1] + uv[0] * o + uv[1] * 8) + 'L' + (e[0] - uv[0] * o) + ' ' + (e[1] + uv[0] * o) + '"/>';
           }).join('') +
           across(h, k, 0.42, 29, 4, '#7fe3a4') + across(h, k, 0.465, 33, 3.5, INK);
  }
  function arm(j) {
    var s = j[0], e = j[1], h = j[2], turn = j[3] || 0;
    var uv = dir(e, h), t = turn * Math.PI / 180;
    function r(x) { return [uv[0] * Math.cos(x) - uv[1] * Math.sin(x), uv[0] * Math.sin(x) + uv[1] * Math.cos(x)]; }
    var m = add(h, r(t), 9);
    return limb([[s, e, 11.5, 10, SKIN], [e, h, 10, 7.5, SKIN], [h, m, 8.5, 9.5, GLOVE],
      ...[-0.42, -0.05, 0.32].map(function (x) { return [m, add(m, r(t + x), 17), 4.6, 3.6, GLOVE]; }),
      [h, add(h, r(t + 1), 14), 4, 3.4, GLOVE]]) +
      across(e, h, 1, 9, 4.5, GOLD);
  }
  function flower(x, y, r, c) {
    var p = '<g stroke="' + INK + '" stroke-width="1.8">';
    for (var i = 0; i < 6; i++) {
      p += '<circle cx="' + (x + Math.cos(i * 1.047) * r * 0.62) + '" cy="' + (y + Math.sin(i * 1.047) * r * 0.62) + '" r="' + (r * 0.5) + '" fill="' + c + '"/>';
    }
    return p + '<circle cx="' + x + '" cy="' + y + '" r="' + (r * 0.36) + '" fill="#ffe08a"/></g>';
  }
  var FL = ['#e85d9e', '#8a5bd6', '#f28b30', '#f2c14b', '#4fb8e0', '#e8524a'];
  function bunch(l) { return l.map(function (p, i) { return flower(p[0], p[1], p[2], FL[i % 6]); }).join(''); }
  function orb(x, y) {
    return '<circle cx="' + x + '" cy="' + y + '" r="34" fill="#ffe08a" opacity=".28"/>' +
           '<circle cx="' + x + '" cy="' + y + '" r="24" fill="#ffe08a" opacity=".5"/>' +
           '<circle class="o" cx="' + x + '" cy="' + y + '" r="15" fill="#fff1b8"/>';
  }

  var POSES = [
    { n: 'Off duty', s: 'idle', v: '0 42 400 528', t: 6, h: -8,
      sit: [[[190, 392], [100, 406], [112, 516], [-28, 10]], [[212, 392], [98, 374], [74, 480], [-25, 16]]],
      a: [[L, [102, 216], [150, 176]], [R, [298, 216], [250, 176]]],
      back: line('M285 424Q318 330 300 268Q284 232 246 236M268 420Q290 340 276 290', 7, WOOD) +
            line('M160 432L146 550M276 432L296 550M236 436L240 540', 8, WOOD) +
            line('M156 490Q216 508 286 490', 5, WOOD) +
            '<ellipse class="o" cx="218" cy="428" rx="72" ry="13" fill="' + WOOD + '"/>',
      sh: [200, 552, 120] },
    { n: 'In bloom', s: 'idle', v: '20 42 400 548', t: -3, h: -6,
      sit: [[[210, 392], [300, 406], [288, 518], [28, 10]], [[188, 392], [302, 374], [326, 480], [25, 16]]],
      a: [[L, [106, 316], [116, 366]], [R, [296, 316], [250, 350]]],
      back: line('M160 440L126 552M246 440L276 552', 8, '#c08a55') +
            '<path class="o" fill="#fbfdf8" d="M100 352C92 420 116 446 160 448L250 448C296 446 310 410 300 346C296 330 280 330 276 346L268 392L132 392L124 356C120 336 102 336 100 352Z"/>',
      front: '<path d="M150 372L134 340M176 376L170 330M214 376L222 326M246 372L262 336" stroke="#2f9c62" stroke-width="5"/>' +
             bunch([[136, 346, 17], [162, 332, 18], [190, 346, 19], [216, 330, 17], [238, 346, 19], [262, 332, 15], [176, 362, 15], [212, 364, 16]]) +
             bunch([[70, 556, 15], [98, 566, 17], [128, 560, 13], [322, 566, 16], [350, 558, 14], [376, 566, 16]]),
      sh: [210, 556, 140] },
    { n: 'Studio cube', s: 'idle', v: '10 42 390 542', t: -4, h: 7,
      sit: [[[190, 394], [142, 444], [126, 546], [-20, 16]], [[214, 392], [168, 440], [96, 544], [-24, 14]]],
      a: [[L, [112, 326], [140, 392], -20], [R, [268, 330], [196, 396], 10]],
      back: '<path class="o" fill="#6e3527" d="M136 414L290 414L294 540L132 540Z"/>' +
            '<path class="n" stroke="#4a2018" stroke-width="3" d="M136 456H291M134 498H293M175 414V540M214 414V540M253 414V540"/>' +
            '<g fill="' + GOLD + '"><circle cx="214" cy="456" r="3.5"/><circle cx="253" cy="456" r="3.5"/><circle cx="214" cy="498" r="3.5"/><circle cx="253" cy="498" r="3.5"/></g>',
      sh: [200, 552, 130] },
    { n: 'Hip pop', s: 'happy', v: '0 60 400 600', t: -7, h: 9,
      st: [[[224, 374], [238, 498], [222, 612], [20, 16]], [[178, 374], [136, 484], [108, 596], [-24, 16]]],
      a: [[L, [104, 322], [146, 372], -10], [R, [308, 304], [252, 336]]],
      sh: [176, 632, 100] },
    { n: 'Runway', s: 'idle', v: '0 60 400 600', t: 3, h: -3,
      st: [[[184, 374], [214, 488], [250, 580], [8, 24]], [[214, 374], [196, 498], [190, 612], [-14, 20]]],
      a: [[L, [106, 318], [122, 374]], [R, [292, 314], [312, 366]]],
      sh: [205, 634, 90] },
    { n: 'Cover star', s: 'happy', v: '0 40 400 620', t: -3, h: -6,
      st: [[[186, 374], [206, 496], [222, 612], [20, 16]], [[216, 374], [196, 496], [176, 610], [-20, 17]]],
      a: [[L, [92, 306], [146, 336]], [R, [312, 226], [330, 170]]],
      topin: orb(334, 112),
      sh: [198, 632, 92] },
    { n: 'Picnic', s: 'rest', v: '-75 42 440 420', t: 9, h: -10,
      sit: [[[206, 396], [92, 392], [-22, 404], [-24, -12]], [[192, 390], [88, 366], [-14, 392], [-26, -10]]],
      a: [[L, [104, 318], [122, 356]], [R, [298, 326], [300, 392], 20]],
      back: '<ellipse cx="140" cy="426" rx="200" ry="24" fill="#cfe8cf" stroke="#2f9c62" stroke-width="3"/>',
      front: bunch([[310, 432, 12], [334, 424, 14], [-36, 434, 12]]),
      sh: [140, 424, 0] },
    { n: 'Twirl', s: 'happy', v: '0 60 400 600', t: -5, h: -6, wide: 1.16,
      st: [[[216, 374], [262, 474], [326, 540], [20, 18]], [[186, 374], [180, 498], [184, 612], [-14, 20]]],
      a: [[L, [94, 250], [48, 212]], [R, [304, 240], [352, 206]]],
      sh: [186, 634, 80] },
    { n: 'Thinking', s: 'think', v: '0 40 400 620', t: -2, h: -8,
      st: [[[186, 374], [214, 498], [240, 600], [18, 18]], [[214, 374], [196, 498], [190, 610], [-14, 18]]],
      a: [[L, [160, 236], [190, 212]], [R, [286, 300], [312, 322]]],
      sh: [200, 632, 92] }
  ];

  function makeDrawer(P) {
    return function (p) {
      function T(x) { return '<g transform="rotate(' + p.t + ' 200 340)">' + x + '</g>'; }
      function H(x) { return '<g transform="rotate(' + p.h + ' 200 244)">' + x + '</g>'; }
      var low = p.sit
        ? limb([[[200, 346], mix(p.sit[0][0], p.sit[1][0], 0.5), 33, 34, SKIRT]]) +
          p.sit.map(function (l) { return leg(l) + flap(l); }).join('')
        : p.st.map(leg).join('') +
          '<g transform="rotate(' + (p.t * 0.5) + ' 200 340) translate(' + (200 * (1 - (p.wide || 1))) + ' 0) scale(' + (p.wide || 1) + ' 1)">' + P.sk + '</g>';
      return '<ellipse cx="' + p.sh[0] + '" cy="' + p.sh[1] + '" rx="' + p.sh[2] + '" ry="9" fill="' + INK + '" opacity=".2"/>' +
             (p.back || '') +
             '<g class="body">' + T(H(P.hb)) + low + T(P.bl + p.a.map(arm).join('') + P.jk + H(P.hd) + (p.topin || '')) + (p.front || '') + '</g>';
    };
  }

  function prepareEyes(svg) {
    var eyes = svg.querySelectorAll('.open > g');
    Array.prototype.forEach.call(eyes, function (eye) {
      if (eye.querySelector(':scope > .la-gaze')) return;
      var kids = Array.prototype.slice.call(eye.children);
      if (kids.length < 6) return;
      var g = document.createElementNS(NS, 'g');
      g.setAttribute('class', 'la-gaze');
      g.setAttribute('data-la-mirrored', /scale\(\s*-1/.test(eye.getAttribute('transform') || '') ? '1' : '0');
      for (var i = 1; i <= 5; i++) g.appendChild(kids[i]);
      eye.insertBefore(g, kids[6] || null);
    });
  }

  function mount(svg) {
    if (svg.getAttribute('data-lumen-ready') === '1') return;
    var root = svg.closest('[data-lumen-avatar]') || svg.parentElement;
    root.setAttribute('data-lumen-avatar', '');
    root.setAttribute('data-lumen-ready', '1');

    var prefix = 'la' + Math.random().toString(36).slice(2, 8);
    var ids = {};
    Array.prototype.forEach.call(svg.querySelectorAll('[id]'), function (el) {
      if (!ids[el.id]) ids[el.id] = prefix + '-' + Object.keys(ids).length;
      el.setAttribute('id', ids[el.id]);
    });
    if (svg.id && !ids[svg.id]) ids[svg.id] = prefix + '-root';
    if (svg.id) svg.setAttribute('id', ids[svg.id]);

    var head = svg.querySelector('.pHead');
    if (head && !head.querySelector(':scope > .talk-mouth')) {
      var mouth = document.createElementNS(NS, 'g');
      mouth.setAttribute('class', 'talk-mouth');
      mouth.innerHTML = '<path fill="#6b1f2a" d="M186 214Q200 206 214 214Q212 232 200 234Q188 232 186 214Z"/>' +
                       '<path fill="#f28d8d" d="M191 224Q200 218 209 224Q205 230 200 230Q195 230 191 224Z"/>' +
                       '<path fill="#ffffff" d="M189 215Q200 219 211 215L210 219Q200 223 190 219Z"/>';
      head.appendChild(mouth);
    }

    var original = svg.innerHTML;
    var originalBox = svg.getAttribute('viewBox') || '0 0 400 600';

    var parts = {
      hb: svg.querySelector('.pHairB').outerHTML,
      sk: svg.querySelector('.pSkirt').outerHTML,
      bl: svg.querySelector('.pBlouse').outerHTML,
      jk: svg.querySelector('.pJacket').outerHTML,
      hd: svg.querySelector('.pHead').outerHTML
    };
    var draw = makeDrawer(parts);

    var moodBar = root.querySelector('.la-controls');
    if (!moodBar) {
      moodBar = document.createElement('div');
      moodBar.className = 'la-controls';
      moodBar.setAttribute('role', 'group');
      moodBar.setAttribute('aria-label', 'Lumen mood');
      var LABELS = { idle: 'Hello', happy: 'Well done', think: 'Thinking', talk: 'Talking', rest: 'Resting' };
      ['idle', 'happy', 'think', 'talk', 'rest'].forEach(function (m) {
        var b = document.createElement('button');
        b.type = 'button';
        b.setAttribute('data-la-mood', m);
        b.setAttribute('aria-pressed', 'false');
        b.textContent = LABELS[m];
        moodBar.appendChild(b);
      });
      root.insertBefore(moodBar, svg.nextSibling);
    }

    var hint = root.querySelector('.la-hint');
    if (!hint) {
      hint = document.createElement('p');
      hint.className = 'la-hint';
      hint.textContent = 'Tap Lumen to change her pose.';
      root.insertBefore(hint, moodBar.nextSibling);
    }

    var poseBox = root.querySelector('details.la-poses');
    if (!poseBox) {
      poseBox = document.createElement('details');
      poseBox.className = 'la-poses';
      var summary = document.createElement('summary');
      summary.textContent = 'Poses';
      var grid = document.createElement('div');
      grid.className = 'la-grid';
      grid.setAttribute('data-lumen-poses', '');
      poseBox.appendChild(summary);
      poseBox.appendChild(grid);
      root.insertBefore(poseBox, hint.nextSibling);
    }

    var moodButtons = Array.prototype.slice.call(root.querySelectorAll('[data-la-mood]'));
    var poseHost = root.querySelector('[data-lumen-poses]');
    var current = { type: 'mood', mood: svg.getAttribute('data-s') || 'idle', index: -1 };
    var gazeEyes = [];

    function refreshGaze() {
      gazeEyes = Array.prototype.slice.call(svg.querySelectorAll('.la-gaze'));
    }

    function setGaze(clientX, clientY) {
      if (window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
      var vb = svg.viewBox && svg.viewBox.baseVal;
      if (!vb || !vb.width) return;
      var rect = svg.getBoundingClientRect();
      if (!rect.width || !rect.height) return;
      var px = (clientX - rect.left) / rect.width * vb.width + vb.x;
      var py = (clientY - rect.top) / rect.height * vb.height + vb.y;
      var lx = (px - 28) / 0.86, ly = (py - 33.6) / 0.86;
      var dx = lx - 175, dy = ly - 188;
      var len = Math.hypot(dx, dy), max = 5;
      if (len > max) { dx = dx / len * max; dy = dy / len * max; }
      var t = 'translate(' + dx.toFixed(2) + ' ' + dy.toFixed(2) + ')';
      gazeEyes.forEach(function (g) {
        var tx = g.getAttribute('data-la-mirrored') === '1' ? -dx : dx;
        g.setAttribute('transform', 'translate(' + tx.toFixed(2) + ' ' + dy.toFixed(2) + ')');
      });
    }

    function resetGaze() {
      gazeEyes.forEach(function (g) { g.removeAttribute('transform'); });
    }

    function syncButtons() {
      moodButtons.forEach(function (b) {
        b.setAttribute('aria-pressed', String(current.type === 'mood' && b.getAttribute('data-la-mood') === current.mood));
      });
      Array.prototype.forEach.call(root.querySelectorAll('.la-grid button'), function (b, i) {
        b.setAttribute('aria-pressed', String(current.type === 'pose' && current.index === i));
      });
    }

    function prepare() {
      prepareEyes(svg);
      refreshGaze();
      resetGaze();
    }

    function setMood(m) {
      svg.innerHTML = original;
      svg.setAttribute('viewBox', originalBox);
      svg.setAttribute('data-s', m);
      current = { type: 'mood', mood: m, index: -1 };
      syncButtons();
      prepare();
    }

    function setPose(i) {
      var p = POSES[i];
      if (!p) return;
      svg.innerHTML = draw(p);
      svg.setAttribute('viewBox', p.v);
      svg.setAttribute('data-s', p.s);
      current = { type: 'pose', mood: p.s, index: i };
      syncButtons();
      prepare();
    }

    function cyclePose() {
      if (current.type === 'pose') setPose((current.index + 1) % POSES.length);
      else setPose(0);
    }

    if (poseHost) {
      POSES.forEach(function (p, i) {
        var b = document.createElement('button');
        b.type = 'button';
        b.setAttribute('aria-pressed', 'false');
        b.setAttribute('aria-label', p.n);
        var thumb = document.createElementNS(NS, 'svg');
        thumb.setAttribute('viewBox', p.v);
        thumb.setAttribute('data-s', p.s);
        thumb.setAttribute('aria-hidden', 'true');
        thumb.innerHTML = draw(p);
        Array.prototype.forEach.call(thumb.querySelectorAll('text'), function (t) { t.remove(); });
        b.appendChild(thumb);
        var label = document.createElement('span');
        label.textContent = p.n;
        b.appendChild(label);
        b.addEventListener('click', function () { setPose(i); });
        poseHost.appendChild(b);
      });
    }

    moodButtons.forEach(function (b) {
      b.addEventListener('click', function () { setMood(b.getAttribute('data-la-mood')); });
    });

    svg.addEventListener('click', function (e) {
      e.preventDefault();
      cyclePose();
    });
    svg.addEventListener('pointermove', function (e) { setGaze(e.clientX, e.clientY); }, { passive: true });
    svg.addEventListener('pointerleave', resetGaze);

    svg.addEventListener('lumen:set-state', function (e) {
      var m = e.detail && e.detail.mood;
      if (m) setMood(m);
    });

    var start = svg.getAttribute('data-s') || 'idle';
    if (POSES.some(function (p) { return p.n === start; })) setPose(POSES.findIndex(function (p) { return p.n === start; }));
    else setMood(start);
  }

  function boot() {
    Array.prototype.forEach.call(document.querySelectorAll('svg.fig'), mount);
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot);
  else boot();
})();
</script>
<meta name="description" content="Team sign in for the JackLabs.ai Lumen workspace. By invitation only.">
<link rel="canonical" href="https://jacklabs.ai/lumen.html">
<link rel="icon" type="image/png" href="assets/logo.png">
<link href="https://fonts.googleapis.com/css2?family=Faustina:wght@400;700&family=EB+Garamond:wght@400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/onepage.css?v=onepage-2">
<style>
[hidden]{display:none!important}
.lumen-wrap{display:grid;gap:28px;align-items:center;grid-template-columns:minmax(0,1fr) minmax(0,1.2fr)}
.fig{width:200px;max-width:44vw;height:auto;display:block;margin:0 auto}
.lumen-list{list-style:none;padding:0;margin:16px 0 24px}
.lumen-list li{padding:8px 0;border-bottom:1px solid rgba(0,0,0,.12);font-size:18px}
.lumen-btn{display:inline-block;padding:12px 26px;border-radius:6px;background:#1f7a4d;color:#fff;font-weight:600;text-decoration:none}
.lumen-btn:focus-visible{outline:3px solid #e9b93f;outline-offset:2px}
.lumen-note{font-size:17px}
.o{stroke:#10241d;stroke-width:3.5;stroke-linejoin:round;stroke-linecap:round}.n{fill:none}
.sleep,.think,.joy{display:none}
[data-s=rest] .sleep,[data-s=think] .think,[data-s=happy] .joy{display:block}
[data-s=rest] .open,[data-s=happy] .open,[data-s=rest] .smile,[data-s=think] .smile{display:none}
.body{animation:bob 3.4s ease-in-out infinite}.orb{animation:orb 2.6s ease-in-out infinite}
.lids{opacity:0;animation:blink 4.6s infinite}[data-s=rest] .lids{display:none}
.sprout{transform-origin:200px 76px;animation:sway 3s ease-in-out infinite alternate}
@keyframes bob{50%{transform:translateY(-4px)}}@keyframes orb{50%{transform:translateY(-7px)}}
@keyframes sway{from{transform:rotate(-5deg)}to{transform:rotate(6deg)}}
@keyframes blink{0%,94%,100%{opacity:0}96%,98%{opacity:1}}
@media (prefers-reduced-motion:reduce){.body,.orb,.sprout,.lids{animation:none!important}}
@media (max-width:620px){.lumen-wrap{grid-template-columns:minmax(0,1fr);gap:8px;text-align:center}.lumen-list{text-align:left;margin:6px 0 8px}.lumen-list li{padding:5px 0;font-size:16px}.plain h1{font-size:36px}.plain p{margin-top:10px}.plain p.lumen-note{font-size:16px}.lumen-btn{padding:10px 24px}[data-lumen-avatar] .fig{width:104px;max-width:104px}.lumen-wrap h1{margin-top:0}}
</style>
</head>
<body>
<a class="skip" href="#lumen-main">Skip to content</a>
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
        <li><a href="lumen.html" aria-current="page">Team sign in</a></li>
      </ul>
    </nav>
    <button class="menu-btn" id="menu-toggle" type="button" aria-expanded="false" aria-controls="site-menu">
      <span class="sr">Open menu</span>
      <svg viewBox="0 0 24 24" aria-hidden="true" width="26" height="26"><path d="M4 7h16M4 12h16M4 17h16" stroke="currentColor" stroke-width="2" fill="none" stroke-linecap="round"></path></svg>
    </button>
  </div>
</header>
<main class="plain" id="lumen-main">
  <div class="lumen-wrap">
    <div>
      <svg class="fig" id="lumen-fig" data-s="idle" viewBox="40 54 330 602" role="img" aria-label="Lumen, a cheerful Black woman with curly green hair and golden ends, green low cut crop top, short dark jacket, pleated skirt and thigh high socks">
<g id="lumen">
<ellipse cx="200" cy="640" rx="82" ry="9" fill="#10241d" opacity=".22"/>
<g class="body">
<!-- hair behind --><g class="pHairB" transform="translate(28 33.6) scale(.86)">
<g class="o" fill="#f2c14b"><circle cx="122" cy="284" r="14"/><circle cx="146" cy="302" r="15"/><circle cx="278" cy="284" r="14"/><circle cx="254" cy="302" r="15"/></g><path class="o" fill="#17653f" d="M144 296A22 22 0 0 1 120 274A22 22 0 0 1 110 244A22 22 0 0 1 106 210A22 22 0 0 1 108 174A22 22 0 0 1 116 140A22 22 0 0 1 134 108A22 22 0 0 1 162 86L238 86A22 22 0 0 1 266 108A22 22 0 0 1 284 140A22 22 0 0 1 292 174A22 22 0 0 1 294 210A22 22 0 0 1 290 244A22 22 0 0 1 280 274A22 22 0 0 1 256 296L236 284L164 284Z"/><path class="n" stroke="#f2c14b" stroke-width="5" stroke-linecap="round" d="M112 200q-8 12 4 20q12 2 12-10M120 246q-4 14 8 18q10-2 8-12M288 200q8 12-4 20q-12 2-12-10M280 246q4 14-8 18q-10-2-8-12"/>
</g><!-- legs --><g transform="translate(0 -78.4) scale(1 1.2)">
<path class="o" fill="#8d5836" d="M146 386L199 386C199 410 198 430 195 452L158 452C150 430 146 410 146 386ZM254 386L201 386C201 410 202 430 205 452L242 452C250 430 254 410 254 386Z"/>
<path fill="#6d4027" d="M148 392L198 392L198 414C182 422 162 421 150 412ZM252 392L202 392L202 414C218 422 238 421 250 412Z"/>
<path class="o" fill="#1b2a2c" d="M155 442L197 442C197 466 194 484 191 500C193 520 192 542 190 562L168 562C162 542 160 522 164 500C158 482 154 462 155 442ZM245 442L203 442C203 466 206 484 209 500C207 520 208 542 210 562L232 562C238 542 240 522 236 500C242 482 246 462 245 442Z"/>
<path fill="#33494a" d="M163 454C164 480 170 492 170 504C167 522 171 542 174 556L179 556C176 540 173 522 176 504C175 490 169 474 169 454ZM211 454C212 478 216 490 216 504C213 522 215 542 216 556L221 556C220 540 219 522 222 504C221 490 217 474 217 454Z"/>
<path class="o" fill="#3fbf7b" d="M153 437L198 437L198 449L154 449ZM202 437L247 437L246 449L202 449Z"/>
<path class="o" fill="#1f7a4d" d="M165 548L192 548L193 584C193 594 188 597 178 597L156 597C150 597 149 588 156 583L165 577ZM235 548L208 548L207 584C207 594 212 597 222 597L244 597C250 597 251 588 244 583L235 577Z"/>
<path class="n" stroke="#f2c14b" stroke-width="4" d="M166 556L192 556M208 556L234 556"/>
<path class="n" stroke="#0e3b27" stroke-width="4" d="M153 593L191 593M209 593L247 593"/>
</g><!-- skirt --><g class="pSkirt">
<path class="o" fill="#1d4a3a" d="M163 332L237 332C262 346 278 376 286 404L264 415L243 405L221 418L200 407L179 418L157 405L136 415L114 404C122 376 138 346 163 332Z"/>
<path fill="#12342a" d="M172 336L157 405L136 415L152 364ZM190 336L179 418L166 411L181 338ZM210 336L200 407L188 413L200 338ZM228 336L243 405L228 415L217 338ZM236 338L264 415L273 410L246 354Z"/>
<path class="n" stroke="#7fe3a4" stroke-width="4" stroke-linejoin="round" d="M119 394L137 404L158 394L179 407L200 396L221 407L242 394L263 404L281 394"/>
</g><!-- blouse --><g class="pBlouse">
<path class="o" fill="#8d5836" d="M166 246L234 246C244 266 245 288 231 312C230 322 236 330 239 336C214 344 186 344 161 336C164 330 170 322 169 312C155 288 156 266 166 246Z"/>
<path class="n" stroke="#6d4027" stroke-width="2.5" stroke-linecap="round" d="M181 256Q188 260 195 257M219 256Q212 260 205 257M200 317V323"/>
<path class="o" fill="#4cc27f" d="M166 246L176 246C179 265 189 281 200 286C211 281 221 265 224 246L234 246C243 266 245 286 235 304C212 311 188 311 165 304C155 286 157 266 166 246Z"/><path class="n" stroke="#2f9c62" stroke-width="3" stroke-linecap="round" d="M177 293Q187 302 197 296M203 296Q213 302 223 293"/>
<path class="o" fill="#1d4a3a" d="M162 329C186 337 214 337 238 329L240 340C214 347 186 347 160 340Z"/>
</g><!-- arm with light -->
<path class="n" stroke="#10241d" stroke-width="25" stroke-linecap="round" d="M254 276Q274 306 305 300"/><path class="n" stroke="#8d5836" stroke-width="18" stroke-linecap="round" d="M254 276Q274 306 305 300"/>
<path class="o" fill="#17211f" d="M299 292C295 283 297 274 303 274C310 274 311 283 311 292Z"/><path class="o" fill="#17211f" d="M290 289C302 293 320 292 335 284C342 281 347 288 342 294C333 307 317 314 303 313C293 312 288 307 288 300Z"/><path class="n" stroke="#3a5150" stroke-width="2.5" stroke-linecap="round" d="M318 298Q329 295 336 289M314 305Q325 302 332 297"/><path class="n" stroke="#f2c14b" stroke-width="5" d="M290 289L288 311"/>
<!-- waving arm -->
<g class="wave"><path class="n" stroke="#10241d" stroke-width="25" stroke-linecap="round" d="M146 276Q112 290 97 240"/><path class="n" stroke="#8d5836" stroke-width="18" stroke-linecap="round" d="M146 276Q112 290 97 240"/>
<path class="o" fill="#17211f" d="M85 238C78 226 71 218 66 209C63 202 71 199 76 205L82 212L79 192C79 184 88 183 90 191L93 208L97 188C99 181 108 183 107 191L104 210L112 199C117 194 123 199 119 206C113 216 112 227 109 237C102 243 92 243 85 238Z"/><path class="n" stroke="#f2c14b" stroke-width="5" d="M85 238Q97 244 109 237"/></g>
<!-- jacket --><g class="pJacket">
<path class="o" fill="#1c2b2b" d="M168 243C154 244 146 252 142 266C136 282 142 294 150 303C157 307 163 307 168 305C165 288 172 264 176 246ZM232 243C246 244 254 252 258 266C264 282 258 294 250 303C243 307 237 307 232 305C235 288 228 264 224 246Z"/>
<path fill="#31474a" d="M160 251C152 255 149 262 149 270L152 298C155 282 156 266 160 251ZM240 251C248 255 251 262 251 270L248 298C245 282 244 266 240 251Z"/>
<path class="n" stroke="#f2c14b" stroke-width="3.5" stroke-linecap="round" d="M173 250C168 270 162 286 165 301M227 250C232 270 238 286 235 301M152 300Q158 304 165 301M248 300Q242 304 235 301"/>
<!-- puff sleeves -->
<path class="o" fill="#4cc27f" d="M152 246C134 248 126 264 132 282C142 292 156 288 161 278C164 264 162 252 152 246ZM248 246C266 248 274 264 268 282C258 292 244 288 239 278C236 264 238 252 248 246Z"/>
<path class="n" stroke="#2f9c62" stroke-width="3.5" stroke-linecap="round" d="M139 278C144 283 152 282 156 276M261 278C256 283 248 282 244 276M143 260L141 270M257 260L259 270"/>
<!-- neck and bow -->
<path fill="#6d4027" d="M187 222L213 222L214 247C206 253 194 253 186 247Z"/>
<path d="M187 241Q200 249 213 241" class="n" stroke="#10241d" stroke-width="9"/><path d="M187 241Q200 249 213 241" class="n" stroke="#3fbf7b" stroke-width="4.5"/>
<g transform="translate(80 132) scale(.6)"><path class="o" fill="#1f7a4d" d="M199 261C188 249 174 250 172 258C171 267 174 274 180 277C188 276 195 270 199 265ZM201 261C212 249 226 250 228 258C229 267 226 274 220 277C212 276 205 270 201 265ZM196 266L186 292L195 289L200 268L205 289L214 292L204 266Z"/>
<circle class="o" cx="200" cy="263" r="7" fill="#ffe08a"/></g>
</g><!-- head --><g class="pHead" transform="translate(28 33.6) scale(.86)">
<path class="o" fill="#96603c" d="M141 152C139 198 168 232 200 236C232 232 261 198 259 152C257 104 143 104 141 152Z"/>
<path fill="#734529" d="M143 160C152 176 168 170 190 172C206 168 214 160 224 146C232 158 244 172 257 162L258 146L142 146Z" opacity=".75"/>
<path fill="#c4593f" opacity=".6" d="M150 202a11 6 0 1 0 22 0a11 6 0 1 0-22 0M228 202a11 6 0 1 0 22 0a11 6 0 1 0-22 0"/>
<g class="open"><g id="eye"><path fill="#fff" d="M160 184C160 168 188 168 188 184C188 202 180 206 174 206C166 206 160 200 160 184Z"/><ellipse cx="175" cy="188" rx="11" ry="16" fill="#1c7a4c"/><path fill="#6fe39a" d="M165 193C168 206 182 206 185 193C180 198 170 198 165 193Z"/><ellipse cx="175" cy="187" rx="5" ry="8" fill="#0c2a1d"/><circle cx="171" cy="180" r="4.6" fill="#fff"/><circle cx="180" cy="196" r="2.4" fill="#fff6c9"/><path class="n" stroke="#10241d" stroke-width="5" stroke-linecap="round" d="M156 184C160 168 184 166 190 180"/></g>
<g transform="translate(400 0) scale(-1 1)"><path fill="#fff" d="M160 184C160 168 188 168 188 184C188 202 180 206 174 206C166 206 160 200 160 184Z"/><ellipse cx="175" cy="188" rx="11" ry="16" fill="#1c7a4c"/><path fill="#6fe39a" d="M165 193C168 206 182 206 185 193C180 198 170 198 165 193Z"/><ellipse cx="175" cy="187" rx="5" ry="8" fill="#0c2a1d"/><circle cx="179" cy="180" r="4.6" fill="#fff"/><circle cx="170" cy="196" r="2.4" fill="#fff6c9"/><path class="n" stroke="#10241d" stroke-width="5" stroke-linecap="round" d="M156 184C160 168 184 166 190 180"/></g></g>
<g class="lids"><path fill="#96603c" d="M155 164H193V209H155ZM207 164H245V209H207Z"/><path class="n" stroke="#10241d" stroke-width="5" stroke-linecap="round" d="M158 191Q174 201 189 191M211 191Q226 201 242 191"/></g>
<path class="n" stroke="#5c341f" stroke-width="3" stroke-linecap="round" d="M192 197Q196 203 200 200Q204 203 208 197"/>
<g class="sleep"><path fill="#a8483f" d="M188 217Q195 209 200 212Q205 209 212 217Q200 227 188 217Z"/><path class="n" stroke="#10241d" stroke-width="5" stroke-linecap="round" d="M158 191Q174 201 189 191M211 191Q226 201 242 191"/><path class="n o" d="M193 216Q200 220 207 216"/><text x="272" y="104" font-size="26" font-weight="700" fill="#1f7a4d">z</text><text x="290" y="82" font-size="34" font-weight="700" fill="#1f7a4d">z</text></g>
<g class="joy"><path class="n" stroke="#10241d" stroke-width="5.5" stroke-linecap="round" d="M158 194Q174 176 189 194M211 194Q226 176 242 194"/></g>
<g class="think"><path fill="#a8483f" d="M188 216Q195 208 200 211Q205 208 212 216Q200 227 188 216Z"/><path class="n o" d="M192 217Q200 212 208 217"/><g fill="#f2c14b" class="o"><circle cx="284" cy="112" r="6"/><circle cx="300" cy="94" r="8"/><circle cx="322" cy="74" r="11"/></g></g>
<g class="smile"><path fill="#a8483f" d="M180 209Q191 203 200 207Q209 203 220 209C219 229 208 234 200 234C191 234 181 229 180 209Z"/><path fill="#6b1f2a" d="M185 211Q200 214 215 211C214 225 206 228 200 228C193 228 186 225 185 211Z"/><path fill="#fff" d="M187 212Q200 215 213 212L212 216Q200 219 188 216Z"/><path fill="#f28d8d" d="M191 224Q200 218 209 224Q205 229 200 229Q195 229 191 224Z"/></g>
<path class="n" stroke="#0e3b27" stroke-width="4.5" stroke-linecap="round" d="M160 163Q172 156 185 161M215 161Q228 156 240 163"/>
<!-- hair in front -->
<path class="n" stroke="#f2c14b" stroke-width="4" d="M137 224a8 8 0 1 0 16 0a8 8 0 1 0-16 0M247 224a8 8 0 1 0 16 0a8 8 0 1 0-16 0"/>
<path class="o" fill="#2a9a5e" d="M136 212A18 18 0 0 1 122 184A20 20 0 0 1 122 150A22 22 0 0 1 134 116A22 22 0 0 1 160 90A24 24 0 0 1 200 78A24 24 0 0 1 240 90A22 22 0 0 1 266 116A22 22 0 0 1 278 150A20 20 0 0 1 278 184A18 18 0 0 1 264 212A14 14 0 0 1 250 188A16 16 0 0 1 245 160A16 16 0 0 1 220 149A16 16 0 0 1 196 151A16 16 0 0 1 172 149A16 16 0 0 1 155 160A16 16 0 0 1 150 188A14 14 0 0 1 136 212Z"/>
<path fill="#5fd58f" d="M154 112C166 94 186 88 206 90C190 96 174 104 164 120C160 122 154 118 154 112ZM226 96C238 100 246 108 250 120C240 114 232 108 224 104Z"/>
<path class="n" stroke="#17653f" stroke-width="3.5" stroke-linecap="round" d="M134 160q-6 14 6 18q10-2 6-12M146 132q6-14 20-8q6 12-6 16M190 128q4-14 18-10q8 10-4 18M226 134q10-10 20 0q2 12-10 12M266 160q6 14-6 18q-10-2-6-12"/>
<!-- sprout -->
<g class="sprout"><path class="n" stroke="#10241d" stroke-width="9" stroke-linecap="round" d="M200 74Q199 60 202 52"/><path class="n" stroke="#3fbf7b" stroke-width="4" stroke-linecap="round" d="M200 74Q199 60 202 52"/><path class="o" fill="#7fe3a4" d="M202 54C190 34 170 36 162 44C170 58 188 62 202 54ZM202 54C210 36 228 34 238 42C232 56 216 62 202 54Z"/><path class="n" stroke="#2f9c62" stroke-width="2.5" d="M170 45Q186 48 199 54M231 43Q218 46 206 53"/></g>
<!-- lantern clip -->
<path class="o" fill="#f2c14b" d="M243 104L261 104L266 112L261 136L243 136L238 112Z"/><path fill="#fff6c9" d="M246 113H258L256 130H248Z"/><path class="n o" d="M246 104Q252 92 258 104"/>
</g>
</g><!-- light -->
<g class="orb"><circle cx="312" cy="252" r="34" fill="#ffe08a" opacity=".28"/><circle cx="312" cy="252" r="24" fill="#ffe08a" opacity=".45"/><circle class="o" cx="312" cy="252" r="15" fill="#fff1b8"/><path fill="#fff" d="M303 248C304 242 309 240 313 241C308 243 305 246 305 251Z"/><path class="n" stroke="#f2c14b" stroke-width="3.5" stroke-linecap="round" d="M312 212V204M344 252H352M336 228L342 222M288 228L282 222"/></g>
</g></svg>
    </div>
    <div>
      <h1>Workspace</h1>
      <p class="lumen-note">By invitation only. Sign in to reach your team.</p>
      <ul class="lumen-list">
        <li>Team board and chat</li>
        <li>Learn</li>
        <li>Documents</li>
        <li>Lumen</li>
      </ul>
      <p><a class="lumen-btn" id="lumen-signin" href="https://citadelarana.tail9f7439.ts.net/" hidden>Sign in</a></p>
      <p id="lumen-closed" class="lumen-note" hidden>Lumen is resting right now. Sign in opens here when it is ready; please check back soon.</p>
      <p class="lumen-note">Questions: <a href="mailto:info@jacklabs.ai">info@jacklabs.ai</a>. Back to the <a href="index.html">home page</a>.</p>
    </div>
  </div>
</main>
<script src="assets/onepage.js?v=onepage-2" defer></script>
<script>
(function () {
  var fig = document.getElementById('lumen-fig');
  var btn = document.getElementById('lumen-signin');
  var closedMsg = document.getElementById('lumen-closed');
  function showClosed() {
    btn.hidden = true;
    closedMsg.hidden = false;
    if (fig) {
      fig.setAttribute('data-s', 'rest');
      fig.dispatchEvent(new CustomEvent('lumen:set-state', { detail: { mood: 'rest' } }));
    }
  }
  function showOpen() {
    closedMsg.hidden = true;
    btn.hidden = false;
  }
  if (!window.fetch || !window.AbortController) { showClosed(); return; }
  var ctl = new AbortController();
  var timer = setTimeout(function () { ctl.abort(); }, 4000);
  fetch('https://citadelarana.tail9f7439.ts.net/', { mode: 'no-cors', cache: 'no-store', signal: ctl.signal })
    .then(function () { clearTimeout(timer); showOpen(); })
    .catch(function () { clearTimeout(timer); showClosed(); });
})();
</script>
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
