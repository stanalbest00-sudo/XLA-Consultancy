# CLAUDE.md: XLA Consultancy website

This file is the entry point for Claude working in this repository. It replaces the handoff's `START_HERE.md`. Read it first, then the documents in `handoff/` that it points to.

## What this project is

A relaunch website for **XLA Consultancy**, a construction and property consultancy in Seychelles. XLA represents the property owner from the first cost estimate through to handover.

- **Stan** builds and maintains the site. Stan prepares the copy and confirms the brief.
- **The owner** (XLA's founder) approves all public content, claims and image permissions.
- Tagline: **"Clarity at every stage."**

## Where things are

| Path | What it holds | Read it when |
| --- | --- | --- |
| `handoff/CLIENT_BRIEF.md` | The business, the owner's goals, the launch offer and open questions | Before writing any copy |
| `handoff/OWNER_CONTENT_REVIEW.md` | Wording awaiting owner approval: positioning, service names, enquiry process | Before changing service names or claims |
| `handoff/WEBSITE_DIRECTION.md` | Five-page structure, homepage layout, three visitor routes, seven FAQ answers and the placement of all seven pictures | Before any design or page work |
| `handoff/SCOPE_AND_BUILD_ORDER.md` | Scope, build phases, acceptance checks, technical and security plan, and four decisions needed before pricing | Before production setup |
| `handoff/MOBILE_PREVIEW.html` | Homepage design preview. It links to `SERVICES_PREVIEW.html` | To see the current design |
| `handoff/SERVICES_PREVIEW.html` | Services page preview, one section per route | To see the current design |
| `handoff/preview-assets/` | Web-ready logo, hero and service images, plus desktop and mobile screenshots of the preview | When building pages |
| `handoff/original-uploads/` | Original submissions: logo variants, the seven project pictures in Stan's upload order, and the old business card | When regenerating image sizes |
| `handoff/generated_images/` | A design intermediate, kept for reference | Rarely |

Open the previews directly from `handoff/`. They use relative paths and work offline.

## Current status

1. **Done:** discovery brief, image plan, homepage preview and Services preview.
2. **Now:** Stan and the client review the headline, imagery and the three owner routes, then record approval or edits.
3. **Done (design):** full five-page site design in `site/` (Home, Services, How We Work, About XLA, Contact). Edit `site/src/layout.html` and `site/src/pages/*.html`, then run `python3 site/build.py` to regenerate `site/*.html`. Do not hand-edit the built pages. The enquiry form validates and shows feedback but sends nothing (no endpoint until approval). Phone, email and WhatsApp come from the old card and are still unverified.
4. **Client preview (live):** https://xla-consultancy-stanalbest00-sudos-projects.vercel.app on Vercel project `xla-consultancy` (team `stanalbest00-sudos-projects`). Public, no login, hidden from search engines (`site/vercel.json` sends `X-Robots-Tag: noindex`). Its purpose is client review only, not a launch. Redeploy by running `python3 site/build.py`, then uploading `site/` (without `src/` and `build.py`) to the project. An older project, `xla-consultancy-stage-1`, is separate and untouched.
5. **Later, to discuss:** advanced features.
6. **Approval gate:** do not start production setup, connect the enquiry form, configure hosting or DNS, or launch until Stan records the client's acceptance of the design. Hosting and form providers are confirmed with Stan at that point. Vendor names are deliberately left open.

## Brand assets (`brand/`)

- `brand/xla-logo.svg`: logo traced to clean vector from the high-resolution intermediate. Rebuild with `python3 brand/trace_logo.py`.
- `brand/business-card/`: print-ready business card. `xla-business-card-print.pdf` is vector, 2 pages (front, back), 90 x 55 mm with 3 mm bleed and embedded Montserrat. `xla-business-card-preview.png` is a stacked preview. Rebuild with `python3 brand/business-card/build_card.py`. Colours are RGB; the printer converts to CMYK. The card still lists the old five services and the email, both unconfirmed.
- `brand/fonts/`: Montserrat (SIL OFL) used for print.

## Rules to follow

- **Logo:** use `handoff/preview-assets/xla-logo-transparent.png` as the current website logo.
- **Hero:** keep the full-width house image (picture 4, `plan-to-handover.jpg`) with the small logo at top left, and the tagline and consultation action along the lower edge.
- **Consultation links** lead to information about the free consultation.
- **Picture numbering** follows Stan's upload order (`original-uploads/project-pictures/1–7`). Placements are set out in `WEBSITE_DIRECTION.md`.
- **Unverified contact details:** the old business card (`original-uploads/business-card/`) shows +248 2 546838 and xla.consultancy@yahoo.com. Test both and confirm WhatsApp before publishing any phone, email or WhatsApp link.
- **Old card services:** the card lists Bill of Quantities, Contract Agreement, Property Evaluation, Project Supervision and Procurement Management. The owner must reconfirm these, procurement in particular. Do not reuse them as public service names without approval.
- **Permissions:** confirm web-use permission for every image and any identifiable person before publication. Use the scenes as service illustrations, not as specific project credits.
- **Public copy limits:** leave out fee percentages, standard contract terms, termination promises, unverified credentials, the founder's family story and the FIDIC or contractor-advance example until each is approved. Use "valuation" only for a confirmed formal market valuation service.
- **Enquiry form:** text only. Ask for name, location, stage, concern and preferred contact method with the matching phone number or email. Drawings and legal paperwork are requested privately after initial payment, never through the site.

## Design system

- Colours: charcoal `#202726`, warm ivory `#fcf7ef`, orange accent `#f58222` used sparingly. Line colour `#c8c1b7`.
- Type: **Spectral** for headings, **Source Sans 3** for body text.
- Interaction: clear press feedback, visible keyboard focus and immediate submission feedback. The page must work with reduced motion.
- One responsive design. Check phone and desktop widths.

## Production architecture, after approval

- Five static pages (Home, Services, How We Work, About XLA, Contact) generated as HTML and CSS from shared templates.
- The enquiry is sent over HTTPS to a managed form handler that delivers to a fixed, verified XLA inbox. No custom database at launch.
- Images: responsive WebP sizes with a JPEG fallback and explicit dimensions. Load the hero immediately and defer images below the fold. Give each image short, factual alt text.
- Security: multifactor authentication on domain, hosting, form and email admin. Validate fields on the server, add spam and volume controls, and keep enquiry content out of analytics and logs.
- Full acceptance checks are in `SCOPE_AND_BUILD_ORDER.md`. Record the launch results there.

## Working conventions

- Develop on the assigned feature branch and push there. Do not open a pull request unless asked.
- Keep the handoff documents as the source of truth. When a decision is approved, update the relevant `handoff/*.md` and this file's status section.
