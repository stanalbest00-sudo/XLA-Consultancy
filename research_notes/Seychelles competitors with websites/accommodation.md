# Seychelles small accommodation websites: competitor benchmark (December 2026)

**Method note (read first).** In this research session, no site could be loaded directly. Every host was refused by the session's network allowlist ("ENOTFOUND / not in allowed domains" for WebFetch, HTTP 403 for curl). That means "the URL loads" could not be confirmed by visiting it. Instead, I ran web searches restricted to each official domain. Most domains were returned with live indexed pages and snippets, which is strong evidence the site exists and is indexed. However, the snippets show only some of each page. Features that live in scripts or page chrome cannot be seen in snippets: platform generator tags, TripAdvisor widgets, WhatsApp floating buttons, language switchers, maps and mobile layout. Those are marked **unverified**. Anything inferred from URL structure is labelled as an inference. Owner personal names are omitted, and emails are recorded only as "email shown".

## Per-site findings and feature matrix

### Takeaway
Fourteen of the 15 domains came back as indexed official pages. The exception is fineviewvilla.com, which returned only OTA listings. buissonguesthouse.com was not found either; its property appears only on OTAs and seyvillas, and is listed on La Digue, not Praslin. Five Mahé sites (Mer Riviere, Anse Norwa, Crystal Shores, La Residence, Anse La Mouche Villas) share the same URL template (`/en/`, `/en/reservation`, `/en/location`, `/contactus`). Calou Guest House on La Digue uses it too. All six advertise "check rates and book direct" with an online rate or availability page. The older sites (Forbans, Le Relax, Jeanny's, Sailfish on Weebly) use static or legacy page structures.

### Cited Findings

**Mahé**

| Site | Domain | Indexed / loads? | Pages/sections seen | Booking | Prices shown | Contact shown | Platform clue | Verdict |
|---|---|---|---|---|---|---|---|---|
| fineviewvilla.com | .com | **Not found.** No page from the domain appeared in search. Property exists on OTAs and koek.sc | n/a | n/a (OTAs: Hotels.com, Expedia, seyvillas; also a koek.sc merchant page) | OTA only | n/a | Has a koek.sc subdomain page | Probably no working own site. Uses OTAs plus the local koek.sc platform |
| forbans.com (Chalets d'Anse Forbans) | .com | Yes, homepage and `liste-formule-EN.html` indexed | Home, rate/"formula" list | The site offers online booking and an enquiry option | **Yes**: about €180–190 for a standard bungalow, about €370–380 for a family chalet (3-night minimum), about €265–270 for another unit; rates vary by season and length of stay | Phone and fax | `-EN.html` file naming suggests an older static, multilingual (EN/FR) build (inference) | Dated structure but shows prices openly |
| merriviereseychelles.com | .com | Yes: `/en/`, `/en/contactus`, `/en/location` | Home, Contact, Location | Online, "discounted online rates" | Advertises discounted online rates; amounts not in snippet | Two phones; email shown | Shared `/en/` template (see below) | Modern template, direct booking |
| ansenorwa.com | .com | Yes: `/en/reservation`, `/contactus` | Reservation ("Check our rates and book direct"), Contact | Online, book direct | Rates page exists; amounts not in snippet | Phone; email shown | Shared `/en/` template | Modern template, direct booking |
| beauvallonstudios.com | .com | Yes, homepage indexed | Home with request form | **Enquiry only**: "Your request does not confirm a reservation and no payment is collected here" | Not in snippet | Phone; email shown (Yahoo address) | Unknown | Basic, enquiry-only |
| crystalshores-seychelles.com | .com | Yes: `/en/` | Home with promotions | Online, with rate plans including "NON REFUNDABLE 20%" and a weekly 15% discount | Promotions shown; price fields did not render in the snippet | Phone | Shared `/en/` template | Modern template with rate plans |
| anselamouchevillas.com | .com | Yes: `/en/`, `/en/reservation` ("rates & reservation") | Home, Rates and reservation | Online, check rate and book | Rate page exists | Not in snippet | Shared `/en/` template | Modern template, direct booking |
| laresidence.sc | **.sc** | Yes: `/reservation` | Reservation | Reservation page; price fields did not render in the snippet | Unclear | Two phones; email shown (seychelles.net address) | Similar reservation path | Functional; the only .sc domain in the list |
| sailfishvillas.weebly.com | Weebly subdomain | Yes: Reservations, Rates, Extras, Airport Transfers, Car Rental, Contact Us | Six pages listed | **Enquiry/reservation request** page (no engine evidence) | **Yes**: indicative nightly rates per villa, including taxes and fees, "subject to change without notice" | Contact page | **Weebly** (confirmed by the subdomain) | Dated, free-builder subdomain, but clear pages and extras upsell |

Sources: [forbans.com](https://www.forbans.com/), [forbans rates](https://forbans.com/liste-formule-EN.html), [Mer Riviere home](https://www.merriviereseychelles.com/en/), [Mer Riviere contact](https://www.merriviereseychelles.com/en/contactus), [Mer Riviere location](https://www.merriviereseychelles.com/en/location), [Anse Norwa reservation](https://www.ansenorwa.com/en/reservation), [Anse Norwa contact](https://ansenorwa.com/contactus), [Beau Vallon Studios](https://www.beauvallonstudios.com/), [Crystal Shores](https://www.crystalshores-seychelles.com/en/), [Anse La Mouche Villas](https://www.anselamouchevillas.com/en/), [Anse La Mouche reservation](https://www.anselamouchevillas.com/en/reservation), [La Residence reservation](https://laresidence.sc/reservation), [Sailfish reservations](https://sailfishvillas.weebly.com/reservations.html), [Sailfish rates](https://sailfishvillas.weebly.com/rates.html), [Sailfish extras](https://sailfishvillas.weebly.com/extras.html), [Sailfish airport transfers](https://sailfishvillas.weebly.com/airport-transfers.html), [Sailfish car rental](https://sailfishvillas.weebly.com/car-rental.html). Fine View Villa OTA presence: [Hotels.com](https://uk.hotels.com/ho923406976/fine-view-villa-mahe-island-seychelles), [koek.sc page](https://koek.sc/cz/merchant/fine-view-villa-anse-royale-mahe-seychelles).

**Praslin / La Digue**

| Site | Domain | Indexed / loads? | Pages/sections seen | Booking | Prices shown | Contact shown | Platform clue | Verdict |
|---|---|---|---|---|---|---|---|---|
| calouguesthouse.com (La Digue) | .com | Yes: `/en/photo`, `/en/reservation` ("Book now"). Indexed over **http**, not https | Photos (gallery), Reservation | Online "book now" with rate page | Rate page exists | Phone | Shared `/en/` template | Template site with gallery and booking; possible missing HTTPS (unverified) |
| buissonguesthouse.com | .com | **Not found.** The property appears only on Booking.com, seyvillas (from €105 for two with breakfast) and easyJet Hotels; it is listed in La Passe, **La Digue** | n/a | OTAs | OTA only | n/a | n/a | No own site found. Possibly lapsed |
| lerelaxhotel.com (Le Relax group) | .com | Yes: `/Hotel/Le-Relax-Beach-House-8`, `/Hotel/Le-Relax-St-Joseph-7`, `/contact.aspx`. Mixed http/https | Per-property pages (Praslin resort, St Joseph guesthouse, La Digue Beach House), Contact, island-hopping packages | Beach House says "email for rates" (**enquiry**) | No (email for rates); packages described | Phones and emails per property | `.aspx`, so **ASP.NET custom build** | Older multi-property group site; the only one selling island-hopping packages |
| jeannyapartment.com | .com | Yes: `/english.html`, indexed over http | Welcome page; services: half board/B&B, excursions, car rental, transfers | Contact (phone/email) only | Not in snippet | Phones and email | `english.html` suggests an old static multi-language site (inference) | Dated |
| villaadmiral.com | .com | Yes, homepage | Home | **Enquiry form**: the guest submits a form and the property replies with its best available rate and availability. Also phone/**WhatsApp** | No live prices | **WhatsApp** and phone | Unknown | Simple; enquiry plus WhatsApp |
| residencepraslinoise.com | .com | Yes: `/`, `/contact/` | Home, Contact; 14 self-catering units | Email reservations | Not in snippet | Phone; reservations email | Trailing-slash paths are consistent with WordPress (unverified) | Functional |

Sources: [Calou photos](http://www.calouguesthouse.com/en/photo), [Calou reservation](http://www.calouguesthouse.com/en/reservation), [Buisson on Booking.com](https://booking.com/hotel/sc/buisson-guesthouse.html), [Buisson on seyvillas](https://www.seyvillas.com/en/228/guesthouse-buisson-guest-house), [Le Relax Beach House](http://lerelaxhotel.com/Hotel/Le-Relax-Beach-House-8), [Le Relax St Joseph](https://lerelaxhotel.com/Hotel/Le-Relax-St-Joseph-7), [Le Relax contact](http://www.lerelaxhotel.com/contact.aspx), [Le Relax Beach Resort](http://lerelaxhotel.com/hotel/le-relax-beach-resort-6), [Jeanny's](http://www.jeannyapartment.com/english.html), [Villa Admiral](https://villaadmiral.com/), [Residence Praslinoise](https://residencepraslinoise.com/), [Residence Praslinoise contact](https://residencepraslinoise.com/contact/).

**Additional benchmark sites (own website, small properties)**
- **Kot Babi Self Catering Guesthouse** (La Passe, La Digue), **.sc** domain, `/en/` path, "book on line" option, positioned as simple and cosy rather than luxury. Source: [kotbabi.sc](https://www.kotbabi.sc/en/)
- **Zerof Guest House & Apartments** (Anse Réunion, La Digue): family-run guesthouse plus self-catering apartments, with "book direct" messaging. Source: [zerof-guesthouse.com](https://www.zerof-guesthouse.com/)
- **Villa Aya Self-Catering** (Amitié, Praslin): two villas, `/en/` path, "Book directly with us for the best rates and promotions!" Source: [villa-aya-seychelles.com](https://www.villa-aya-seychelles.com/en/)
- **Exotic Guest House** (Côte d'Or, Praslin): three self-catering apartments with ocean-facing verandahs; page title "Best Guest House in Seychelles - Exotic Guest House 2024". Source: [exoticguesthouse.com](https://exoticguesthouse.com/)
- **Les Elles Self-Catering Guesthouse** (Baie Lazare, Mahé) and **Sea Splash Self-Catering** (Grand Anse, Praslin, 6 villas): both are hosted as "Powered by Koek" pages on koek.sc subdomains, not their own domain. These are useful as a low-cost alternative benchmark. Sources: [Les Elles on koek.sc](https://les-elles-self-catering-guesthouse.koek.sc/en), [Sea Splash on koek.sc](https://koek.sc/en/merchant/sea-splash-self-catering)

### Inferences
- The shared `/en/`, `/en/reservation`, `/en/location` and `/contactus` structure across six sites points to one local web agency or SaaS template. It likely carries a built-in rate and availability engine with promotions such as non-refundable and weekly discounts. I could not identify the vendor. The `/en/` prefix implies at least one other language, probably French or German, but the language switchers were not seen.
- koek.sc is a local Seychelles merchant-page platform. Several small properties use it instead of their own domain. Fine View Villa, Les Elles and Sea Splash all have koek.sc pages.
- .com dominates. Only laresidence.sc and kotbabi.sc (2 of the 20 sites reviewed) use .sc.

### Gaps
- Direct confirmation that each URL loads, plus mobile-friendliness, TripAdvisor or review widgets, embedded maps, floating WhatsApp buttons, language switchers and CMS generator tags. All need a browser visit. The session's network allowlist blocked these hosts. Rerun with these domains allowed to fill the matrix.
- The name of the booking engine or template vendor behind the shared `/en/reservation` sites.
- Whether fineviewvilla.com and buissonguesthouse.com ever existed or have lapsed. Search shows no pages from either domain.

## What features are standard vs rare among these sites?

### Takeaway
Standard: a phone number and email in plain text, a contact page, and some form of reservation or enquiry page. Common on template sites: a photo gallery and a location page. Rare: published prices (only 2 of 15, Forbans and Sailfish), WhatsApp promoted as a booking channel (only Villa Admiral seen), extras or upsell pages, island-hopping packages, and .sc domains.

### Cited Findings
- Phone numbers appear on nearly every reachable site; examples include [Beau Vallon Studios](https://www.beauvallonstudios.com/), [Anse Norwa](https://ansenorwa.com/contactus), [Crystal Shores](https://www.crystalshores-seychelles.com/en/) and [Residence Praslinoise](https://residencepraslinoise.com/contact/).
- Free webmail (Yahoo/Gmail) is common rather than a domain email. Two examples are [Beau Vallon Studios](https://www.beauvallonstudios.com/) and [Mer Riviere](https://www.merriviereseychelles.com/en/contactus).
- Explicit public prices appear only on [Forbans](https://forbans.com/liste-formule-EN.html), with euro rates by unit and a minimum stay, and [Sailfish](https://sailfishvillas.weebly.com/rates.html), with indicative rates per villa including taxes.
- Rate plans and promotions (non-refundable 20%, weekly 15%) appear on [Crystal Shores](https://www.crystalshores-seychelles.com/en/).
- WhatsApp as a booking channel was seen only at [Villa Admiral](https://villaadmiral.com/).
- Upsell pages (airport transfers, car rental, extras) appear on [Sailfish](https://sailfishvillas.weebly.com/extras.html). [Jeanny's](http://www.jeannyapartment.com/english.html) lists excursions, car rental and transfers as services.
- Dedicated gallery pages: [Calou](http://www.calouguesthouse.com/en/photo). Location pages: [Mer Riviere](https://www.merriviereseychelles.com/en/location).
- Several sites are indexed over plain http: Calou, Jeanny's, and Le Relax in part ([Calou](http://www.calouguesthouse.com/en/reservation), [Jeanny's](http://www.jeannyapartment.com/english.html), [Le Relax](http://www.lerelaxhotel.com/contact.aspx)).

### Inferences
- A designer can stand out with four things that are rare here: transparent "from" prices, a one-tap WhatsApp button, a domain email, and HTTPS everywhere.
- The template sites set the baseline a small property now expects: a rates page with online booking and a gallery.

### Gaps
- Review widgets, maps and languages could not be counted (see above).

## Which offer direct online booking vs enquiry only?

### Takeaway
About half advertise online direct booking. The rest are enquiry-only (form, email or WhatsApp), and two properties have no own site at all.

### Cited Findings
- **Online or direct booking with rates:**
  - Anse Norwa: "Check our rates and book direct" ([source](https://www.ansenorwa.com/en/reservation))
  - Mer Riviere: discounted online rates ([source](https://www.merriviereseychelles.com/en/))
  - Crystal Shores: rate plans ([source](https://www.crystalshores-seychelles.com/en/))
  - Anse La Mouche Villas: rates and reservation ([source](https://www.anselamouchevillas.com/en/reservation))
  - Calou: "Book now" ([source](http://www.calouguesthouse.com/en/reservation))
  - Forbans: online booking and enquiries ([source](https://www.forbans.com/))
  - La Residence: reservation page ([source](https://laresidence.sc/reservation))
  - Extras: Kot Babi ([source](https://www.kotbabi.sc/en/)), Villa Aya ([source](https://www.villa-aya-seychelles.com/en/)), Zerof ([source](https://www.zerof-guesthouse.com/))
- **Enquiry only:**
  - Beau Vallon Studios: request form, no payment ([source](https://www.beauvallonstudios.com/))
  - Villa Admiral: form plus WhatsApp; the property replies with a rate ([source](https://villaadmiral.com/))
  - Le Relax: "email for rates" ([source](http://lerelaxhotel.com/Hotel/Le-Relax-Beach-House-8))
  - Sailfish: reservation request page ([source](https://sailfishvillas.weebly.com/reservations.html))
  - Jeanny's: contact only ([source](http://www.jeannyapartment.com/english.html))
  - Residence Praslinoise: email reservations ([source](https://residencepraslinoise.com/contact/))
- **No own site found (OTA only):**
  - Fine View Villa ([Hotels.com](https://uk.hotels.com/ho923406976/fine-view-villa-mahe-island-seychelles))
  - Buisson Guest House ([Booking.com](https://booking.com/hotel/sc/buisson-guesthouse.html))

### Inferences
- "Book direct" claims on a template site may hide a request-to-book flow rather than instant confirmation with payment. That could not be checked without loading the engines.

### Gaps
- No booking engine brand (for example Lodgify, SiteMinder or Beds24) was identified on any site, because the pages' scripts could not be inspected.
- Whether each "online booking" flow takes payment or only holds a request.
