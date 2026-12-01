# SSB Practice Portal

A React, TypeScript, Vite and Tailwind CSS portal. The OIR bank has 100 questions. Each item identifies its source document and PDF page. Eighty answers were matched to a source key; 20 were independently solved where a printed key was not found. See `OCR_REVIEW.md` for excluded questions and source discrepancies.

## Run

```sh
npm install
npm run dev
```

For a production build, run `npm run build` and `npm run preview`.

The assessment remains disabled if bank validation fails or a required diagram cannot be loaded. Attempts are stored in the browser's local storage.

## Test timer expiry

With Chrome installed, run `npm run build` followed by `npx playwright test`. The tests run the production preview with the real bank at desktop and mobile viewport sizes. They advance the browser clock to the existing 30-minute deadline and check both an open attempt and one reopened after expiry.
# SSB-Mock-Test-
