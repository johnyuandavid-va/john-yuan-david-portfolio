# PROGRESS
## Done
Stages 1-5 built: spec, design system, homepage (10 sections), both case studies, resume PDF, README.
## Checked by script
- All local links, images, CSS and JS paths in the 3 HTML pages resolve (see README QA note).
- Resume PDF is 1 page with selectable text.
## NOT yet tested (needs a real browser)
Visual layout on desktop/tablet/mobile, mobile menu, theme toggle and persistence, lightbox, mailto and LinkedIn buttons, and loading from the GitHub Pages URL. Open the site and click through before sharing.
## Inconsistencies found in your sources (please decide)
1. **Research group:** PowerPoint says "co-led a 7-person group"; resume says "collaborated with 7 team members". Site and resume PDF use the resume wording.
2. **Hours:** PowerPoint says "20 hrs / week capacity"; resume says "Flexible schedule". Site uses the resume wording; 20 hrs/week was left out.
3. **Gmail categories:** PowerPoint says "5 email categories", but the screenshot shows 3 label groups (Action, Business, Reference) with 15 sub-labels. Site describes what the screenshot shows, not "5".
4. **Dates:** calendar screenshot is Sept 6-12, 2026; the follow-up tracker has Nov-Dec 2026 dates. Not mentioned on the site; consider re-capturing one for consistency.
5. **English certificate:** RESOLVED. EF SET certificate (C1 Advanced, 70/100, awarded 31 Aug 2026) added to About, Why Me and the resume PDF. No verification link is shown; add one if EF SET gave you a public certificate URL.
6. **HubSpot contacts:** the PowerPoint describes associated contacts but has no contacts screenshot, so none is shown.
7. **HubSpot** is on your PowerPoint but not on your resume. Consider adding it to the resume (edit tools/build_resume.py).
8. PowerPoint contact slide shows a WhatsApp number; it is not published on the site or in the new resume PDF. The resume still lists "no dedicated laptop power backup"; kept as in your source, you may remove that line.
9. Resume "Portfolio" link points to your Google Slides. After publishing, change it to your website URL and rebuild.
## Not available from your sources
Open Graph preview image needs an absolute URL after deployment (see README). No testimonials, as none exist.
## Next steps
1. Click through the site in a browser. 2. Fix anything you find. 3. Follow README to deploy.
