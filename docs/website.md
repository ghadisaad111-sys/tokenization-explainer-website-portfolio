# Website work (Squarespace 7.1)

The company site runs on Squarespace. Custom work goes into three places:
the site-wide **Custom CSS** box, **Code Injection** (site-wide or per page)
and **code blocks** inside pages. None of them has a draft mode or an API, so
every change was planned to be reversible and, where possible, invisible to
visitors until management approved it.

## 1. Site-wide design pass

Goal: make the whole site easier on the eye and closer to the brand, without
rewriting content.

| Item | What changed |
| --- | --- |
| Font | Four different fonts were in use (headings, body, navigation and buttons, the contact form). All text now uses Inter, the closest free match to the logo: a bold grotesque wordmark with a light, wide subtitle. |
| Type scale | Headings 52 / 40 / 28 / 21 px and body 17 px with 1.7 line height on desktop; smaller steps on tablet and phone. |
| Spacing | Even gaps between headings, paragraphs and lists, and 96 px padding between sections below the hero (72 px tablet, 48 px phone). The hero layout was left alone. |
| Colour | Small accent-coloured text and primary buttons moved to a darker shade of the brand colour that passes WCAG AA contrast. Dim grey text on the hero image was lightened. |
| Mobile | Benefit cards on three service pages were 11 px wider than the phone screen, and one row ran about 800 px off screen; both now wrap. Form inputs are 16 px so iPhone does not zoom in. |

**Testing:** before saving anything, I injected the CSS into the live pages in
my own browser only and checked all 14 pages in the sitemap at 1440 px and
360 px wide: every visible text element used the new font, and no page
scrolled sideways.

**Files:** [design-pass.css](../website/design-pass.css) (cleaned copy, page names removed)
and [editor-only-preview.css](../website/editor-only-preview.css) (the preview pattern).

## 2. Previewing before publishing

- **CSS:** scoped to `body.sqs-edit-mode`, so it shows only inside the
  Squarespace editor. Public pages, checked while signed out, kept the old
  design. Publishing later means removing the prefix.
- **Content:** a test page showed that pressing Save on an enabled page
  publishes at once on this plan. So the approved text changes went into
  **disabled copies** of six pages (home, how it works, about, FAQ, contact,
  application). Disabled pages return 404 to visitors; each was checked while
  signed out.
- **Navigation and footer** are shared by every page, so changing them would
  go live straight away. They were listed for the publishing day instead.

## 3. Application form: new field names without breaking automation

The application page has a form whose submissions feed an automation (Make)
and an in-page script that builds an offer from the answers. Both find the
answers **by the field's title**. Renaming two fields in the form would have
made the offer amount zero and could have broken the automation.

Instead, a small display layer on the draft copy shows the new names with CSS
(`::before` on the field label) while the real field titles stay unchanged.
Visitors read the new wording, and the scripts and the automation read the
same keys as before. The same approach replaced a help text under one field.

## 4. Offer preview after submitting

When a business submits the form, the page shows a **non-binding offer
preview** and lets the applicant download it as a PDF. A copy is also saved
for the team.

```mermaid
sequenceDiagram
    participant A as Applicant
    participant P as Application page (browser)
    participant M as Make scenario
    participant S as Google Sheet
    participant D as Team Drive folder
    A->>P: Submit form
    P->>P: Keep the answers, build the offer preview
    P->>M: Submission (form storage)
    M->>S: New row with a reference number
    loop every few seconds, up to a limit
        P->>M: Ask for the reference (by applicant email)
        M-->>P: Reference number
    end
    P->>P: Show the reference on the offer
    P->>A: Download PDF (html2canvas + jsPDF)
    P->>D: Save a PDF copy (Apps Script endpoint)
```

What I worked on:

- **Reference number:** the page asked for the reference by email only, so a
  second application from the same email could show the first one's number.
  The page now remembers the numbers it has already shown for that email and
  keeps asking until a new one arrives. The PDF file name uses the reference,
  and the saved copy waits for it.
- **After submit:** the form's thank-you text still showed above the offer.
  The page now hides everything around the offer, at every level of the block.
- **Size and sharpness:** the offer was a small box with a zoom. It now uses
  the screen width on desktop (capped), and PDFs are captured at 3x scale with
  higher JPEG quality.
- **Layout:** a new offer layout that follows the two templates management
  approved, with the old layout kept as a fallback.
- **Testing:** real test submissions (marked as tests), checked against the
  sheet row: the reference on the preview matched the row, and the figures
  matched the approved rules.

The live code is not included here: it contains company fees, offer terms,
endpoints and email addresses.
