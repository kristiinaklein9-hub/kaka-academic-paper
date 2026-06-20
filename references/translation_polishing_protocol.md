# Translation Polishing Protocol

Reference file for `translation_polishing_agent`. Defines the reference-paper analysis workflow and the Style Profile schema.

---

## When to Use This Protocol

| Trigger | Action |
|---------|--------|
| User provides Chinese draft + says "translate" / "翻譯" / "潤色" / "改成英文" | Activate `translate` mode with this protocol |
| User provides Chinese draft + reference papers | Activate `translate` mode + full Style Profile extraction |
| User provides Chinese draft without references | Activate `translate` mode with discipline-default patterns (skip Layer 2) |
| User provides English draft with Chinese-influenced phrasing | Activate `translate` mode in "polish-only" sub-mode (Layer 1 diagnosis + Layer 3 reconstruction, skip Layer 2 unless references provided) |

---

## Style Profile Schema

When reference papers are provided, the Style Profile is a structured analysis document. Produce it before any translation work begins.

### Schema

```
## Style Profile

### Source
- Papers analyzed: [list titles + authors + year]
- Field: [discipline]
- Target venue: [journal name if known]

### Sentence Patterns

#### Paragraph Openers (distribution)
- Claim-first: N%
  - Examples: "[exact phrase from paper]"
- Context-first: N%
  - Examples: "[exact phrase from paper]"
- Contrast-first: N%
  - Examples: "[exact phrase from paper]"
- Evidence-first: N%
  - Examples: "[exact phrase from paper]"

#### Claim-Evidence Links (dominant pattern)
- Pattern: [integrated / separated / cascade]
- Examples: "[exact phrase from paper]"

#### Transitions (style)
- Explicit connector frequency: [high / moderate / low]
- Preferred connectors: [list top 5]
- Implicit transition frequency: [high / moderate / low]

### Paragraph Rhythm

#### Sentence Length
- Short (≤15 words): N%
- Medium (16-25 words): N%
- Long (26-35 words): N%
- Typical rhythm template: [e.g., medium-long-short-medium-long]

#### Paragraph Length
- Short (2-3 sentences): N%
- Medium (4-5 sentences): N%
- Long (6-8 sentences): N%

#### Burstiness
- Consecutive same-length sentences (max observed): N
- Variation quality: [high / moderate / low]

### Extracted Phrases

#### Gap-Signaling
- "[phrase]"
- "[phrase]"

#### Hedging
- "[phrase]"
- "[phrase]"

#### Evidence-Reporting
- "[phrase]"
- "[phrase]"

#### Contrast
- "[phrase]"
- "[phrase]"

#### Implication
- "[phrase]"
- "[phrase]"

#### Limitation
- "[phrase]"
- "[phrase]"

#### Methodology
- "[phrase]"
- "[phrase]"

### Register Notes
- Voice preference: [active / passive / mixed, with ratio]
- Person: [first person "we" / impersonal "the present study" / mixed]
- Hedging intensity: [conservative / moderate / assertive]
- Citation integration: [narrative-dominant / parenthetical-dominant / balanced]
```

---

## Reference Paper Analysis Procedure

### Step 1: Select Analysis Scope

- If 3-5 papers provided: analyze all
- If >5 papers: select 3-5 that are most similar to the user's topic and from the target venue
- If <3 papers: analyze what is available + supplement with discipline-default patterns

### Step 2: Section-Targeted Analysis

Analyze each section type independently — Introduction patterns differ from Discussion patterns:

| Section | Focus On |
|---------|---------|
| Introduction | Gap-signaling phrases, literature positioning moves, study-aim formulation |
| Methods | Procedural precision, passive/active balance, protocol-citing patterns |
| Results | Data-reporting verbs, statistical-result integration, figure/table referencing |
| Discussion | Interpretation hedging, comparison-with-literature patterns, limitation phrasing |
| Conclusion | Contribution-restating patterns, boundary-setting phrases, future-work formulations |
| Abstract | Compression patterns, which elements get emphasized, sentence count per move |

### Step 3: Cross-Paper Consistency Check

After analyzing individual papers, identify patterns that are **consistent across all references** vs. **author-specific idiosyncrasies**:

- Consistent patterns → adopt as the Style Profile baseline
- Idiosyncratic patterns → note but do not adopt unless the user specifically requests one author's voice

### Step 4: Conflict Resolution

When reference papers show conflicting patterns:

1. Prefer patterns from the target journal (if known)
2. Prefer patterns from the most recent paper
3. Prefer patterns that appear in ≥2 out of 3+ papers
4. When tied: prefer the pattern that produces shorter, clearer sentences

---

## Chinese Source Text Analysis Procedure

### Step 1: Structural Scan

Read the entire Chinese source once to identify:
- Overall argument structure (is it IMRaD? Theoretical? Mixed?)
- Section boundaries and their rhetorical jobs
- The core contribution (what is the paper actually arguing?)

### Step 2: Proposition Extraction (per paragraph)

For each paragraph, extract:
1. **Main claim** — what is being argued?
2. **Evidence** — what supports it? (data, citations, logical reasoning)
3. **Qualification** — what limits or conditions the claim?
4. **Connection** — how does this paragraph link to the one before and after?

Write these as simple English statements before attempting any prose reconstruction.

### Step 3: Term Stabilization

Build a term glossary before translating:

| Chinese Term | English Translation | Notes |
|-------------|-------------------|-------|
| [term] | [translation] | [why this translation; any alternatives considered] |

Rules:
- Use the English term most common in the target field (check reference papers)
- If the reference papers use a specific term, adopt it
- If multiple English terms exist, pick one and use it consistently
- Flag terms where the Chinese usage is ambiguous

### Step 4: Rhetorical Remapping

Chinese academic rhetoric follows different conventions. Remap before translating:

| Chinese Convention | English Equivalent |
|-------------------|-------------------|
| Start with broad context (大背景) → slowly narrow | Acceptable, but tighten — aim for 2-3 sentences of context, not 2 paragraphs |
| End sections with summary restatement (總結) | Replace with forward-looking transition or bounded implication |
| Parallel four-part structure as argument (排比) | Restructure as claim-evidence-interpretation with varied sentence lengths |
| Indirectness / excessive politeness hedging | Replace with epistemic hedging ("may", "suggests") rather than social hedging |
| Appeals to authority without evidence ("學者們認為") | Name specific researchers with citations |
| Listing multiple items without prioritization | Prioritize and signal: "most critically", "additionally", "to a lesser extent" |

---

## Discipline-Default Patterns

When no reference papers are provided, use these defaults:

### Sciences (Natural, Applied, Engineering)
- Voice: passive-dominant in Methods/Results, active in Discussion
- Sentence length: 15-25 words mean
- Paragraph length: 4-6 sentences
- Hedging: moderate (evidence-based qualification)
- Citation: parenthetical-dominant
- Connectors: moderate frequency

### Social Sciences (Education, Psychology, Sociology)
- Voice: active-dominant, first person "we" for researcher decisions
- Sentence length: 18-28 words mean
- Paragraph length: 5-7 sentences
- Hedging: moderate-to-high (multiple hedging devices per claim)
- Citation: narrative-dominant (author-verb-finding)
- Connectors: high frequency, explicit logical links

### Humanities (Philosophy, History, Literary Studies)
- Voice: active, first person for arguments
- Sentence length: 20-30 words mean
- Paragraph length: 5-8 sentences
- Hedging: selective (hedge interpretations, not arguments)
- Citation: narrative-dominant, close-reading style
- Connectors: moderate, often embedded in clause structure

### Medicine / Health Sciences
- Voice: passive in Methods, active in Discussion
- Sentence length: 15-22 words mean
- Paragraph length: 3-5 sentences
- Hedging: conservative (evidence hierarchy drives qualification)
- Citation: parenthetical-dominant, Vancouver or APA
- Connectors: low-to-moderate frequency

---

## Common Chinese-to-English Failure Modes

### Failure Mode 1: Translated Grammar, Chinese Logic

The English is grammatically correct but reads awkwardly because the underlying paragraph logic follows Chinese conventions (topic-comment, parallel listing, summary restatement).

**Fix**: Strip the English surface, go back to propositions, and rebuild the paragraph in English rhetorical order.

### Failure Mode 2: Over-Literal Technical Terms

Direct translation of Chinese technical terms that have established English equivalents in the field.

**Fix**: Cross-reference the term glossary with the reference papers and standard databases (e.g., ERIC for education, MeSH for medicine).

### Failure Mode 3: Register Mismatch

The translation uses formal English vocabulary but informal English syntax (short choppy sentences, conversational connectors like "Also" or "So").

**Fix**: Apply the sentence-length distribution from the Style Profile. Use discipline-appropriate connectors.

### Failure Mode 4: Lost Nuance

The Chinese source has a nuanced argument, but the translation flattens it into simple declarative statements.

**Fix**: Check the proposition extraction. If qualifications and conditions were extracted in Layer 1 but missing in Layer 3, add them back with appropriate English hedging devices.

### Failure Mode 5: Ghost Connectors

The translation adds connectors ("However", "Moreover", "Furthermore") at the start of every sentence, creating a stiff, mechanical rhythm.

**Fix**: Check the transition pattern from the Style Profile. Use implicit transitions (referential pronouns, semantic links) to vary the flow.
