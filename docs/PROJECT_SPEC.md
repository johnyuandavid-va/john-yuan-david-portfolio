# PROJECT_SPEC: John Yuan David Portfolio Website
**Goal:** credible entry-level Administrative VA portfolio. Static site (HTML5, CSS3, vanilla JS) for GitHub Pages. No backend, no paid services.

## Branding and design
- Navy `#0b1526`, white, muted gold `#c9a961` (dark) / `#7d611a` (light, for contrast). Georgia headings, system-ui body. No external fonts.
- Dark mode default; toggle saved in localStorage (`jyd-theme`). Reduced-motion respected. Scroll reveal is subtle.
- Breakpoints: 1040px (mobile menu), 900px, 820px (hero stacks), 600px.

## Architecture
```
index.html                      homepage, 10 sections
case-studies/inbox-calendar.html
case-studies/hubspot-onboarding.html
css/style.css, css/case-studies.css
js/config.js   <- EDIT contact details here
js/theme.js, js/main.js
assets/images/ assets/documents/resume.pdf
tools/build_resume.py           optional resume rebuild
docs/  PROJECT_SPEC.md, PROGRESS.md  (not needed by the website)
```
Homepage sections: Nav, Hero, About, Services (6), Skills & Tools, Portfolio (2 practice projects), My Process (4 steps), Why Work With Me, Resume, Contact (mailto + LinkedIn).

## Content rules
- Sources: PowerPoint portfolio, resume PDF, LinkedIn photo.
- No fabricated jobs, clients, testimonials, results, certificates. Both projects labeled Practice project / simulated.
- Process uses the 4 steps from the PowerPoint (Discovery, Setup, Execution, Reporting).
- Phone number is NOT published anywhere.

## Content checklist
- [x] Nav with resume button, theme toggle, mobile menu
- [x] Hero, About, Services x6, Skills, Portfolio x2, Process, Why Me, Resume, Contact
- [x] 2 case studies with 11 required parts + lightbox gallery
- [x] Resume PDF
