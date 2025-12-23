PART 1 — Framework

### Probiotics Involvement Framework

To determine if a company is involved in probiotics, we evaluate the following 4 categories. This framework distinguishes between core players, peripheral players, and irrelevant entities.

**1. Product Portfolio & Nomenclature**
*   **What to look for:** Explicit product lines labeled "Probiotic", "Synbiotic", or "Postbiotic". specific product formats (capsules, sachets, suspensions) and clear ingredient lists.
*   **Why it matters:** This is the strongest signal of commercial intent. A company mentioning "gut health" without a probiotic product might just be a general wellness brand.

**2. Scientific Specificity (Strain-Level Detail)**
*   **What to look for:** Mentions of specific bacterial strains (not just species), e.g., *Lactobacillus rhamnosus GG* rather than just *Lactobacillus*. Look for CFU (Colony Forming Units) counts and references to clinical trials or patents.
*   **Why it matters:** Specificity indicates seriousness. Generic mentions often signal marketing fluff or low-quality involvement. Real players talk in Strains and CFUs.

**3. Regulatory & Quality Certifications**
*   **What to look for:** Certifications like "GMP", "FSSAI Nutraceutical", "GRAS" status, or specific health claims sanctioned by bodies like EFSA or FDA. Mentions of "Pharma-grade" or "Clinical-grade".
*   **Why it matters:** Probiotics manufacturing requires strict environmental controls. Detailed quality assurance pages separate manufacturers/serious brands from mere re-sellers or lifestyle blogs.

**4. Business Context & Audience**
*   **What to look for:** Who is the customer? (B2B ingredients vs B2C supplements). Is the company a "Biotech/Life Sciences" entity or a "Food & Beverage" entity?
*   **Why it matters:** Helps classify the type of player (e.g., API supplier vs. finished formulation seller).

---

PART 2 — Company Profile

**Company:** DeepThought
**Website:** https://deepthought.education/

**Analysis:**

A) What clearly fits (Strong Evidence)
*   **None.** There is zero evidence on the website linking this company to probiotics, life sciences, or healthcare.

B) What does NOT fit (Clear Negative Signals)
*   **Core Business:** The homepage meta description explicitly states: "DT powers the teams of futuristic startups... positions the education industry".
*   **Keywords:** The keywords found are "leadership", "young contributors", "socio-economic value", "Tesla". These are strictly EdTech and Management jargon.
*   **Industry:** The domain extension `.education` and the content clearly identify this as an Education Technology (EdTech) entity.

C) What cannot be determined
*   **N/A.** The nature of the business is unambiguous.

---

PART 3 — Final Classification

**Classification: Not relevant**

**Justification:**
The company "DeepThought" is an education technology and leadership training organization. It operates in the EdTech sector, focusing on startup ecosystem and student learning. It has absolutely no connection to the pharmaceutical, nutraceutical, or probiotics industries.

---

PART 4 — Scraper Logic

To automate this classification, a scraper should operate on a scoring system that penalizes non-relevant industries.

A) Pages to Scrape
1.  **Homepage** (Meta title, Meta description, H1 headers)
2.  **About Us** (To determine industry vertical)
3.  **Products / Solutions** (To scan for catalogue items)
4.  **footer** (To find quick links to certifications or disclaimers)

B) Signals to Extract & Scoring Model

**Positive Signals (Add points):**
*   **Keywords (High Value):** "Probiotic", "Prebiotic", "Synbiotic", "Biotic" (+3 each)
*   **Scientific Terms:** "Lactobacillus", "Bifidobacterium", "Strain", "CFU", "Microbiome", "Gut Flora" (+2 each)
*   **Context:** "Pharma", "Nutraceutical", "Dietary Supplement", "Health" (+1)

**Negative Signals (Subtract points):**
*   **Irrelevant Industries:** "Education", "School", "Software", "Automotive", "Marketing Agency", "Real Estate" (-5 each)
*   **Irrelevant Context:** "Curriculum", "Student", "Class", "Course" (-2 each)

C) Classification Logic (Thresholds)

*   **Score > 5:** **Probiotics-focused** (Likely a manufacturer or brand)
*   **Score 1 to 5:** **Probiotics-adjacent** (E.g., general food company with one yoghurt product, or general pharma without specific focus)
*   **Score < 1:** **Not relevant**

**Application to DeepThought:**
*   "Education" found (-5)
*   "Socio-economic" found (0)
*   "Probiotic" NOT found (0)
*   **Total Score: -5** -> **Not relevant**
