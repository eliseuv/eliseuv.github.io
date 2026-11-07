# Homepage Implementation Handoff

## Objective

Redesign `eliseuv.dev/` from a résumé-style page into a focused recruiting landing page.

The homepage should quickly communicate:

> Software engineer with production experience and unusually strong computational/scientific depth.

The full résumé should move to a dedicated `/resume` page.

The homepage should optimize for:
- recruiter scanability,
- clear role positioning,
- proof of engineering ability,
- fast access to flagship work,
- strong links into deeper content.

---

# Success Criteria

A first-time visitor should understand:

### Within 5 seconds
- Eliseu is a software engineer.
- His differentiator is computational/scientific depth.

### Within 20 seconds
- He has production engineering experience.
- He works primarily with Rust, C++, Python, and Julia.
- He has strong backend/systems and scientific-computing experience.
- There are concrete projects worth opening.

### Within 60 seconds
The visitor should have seen:
- current production engineering experience,
- one flagship interactive research project,
- one backend/systems project,
- one algorithmic/high-performance project,
- peer-reviewed research credibility,
- evidence that the portfolio site itself is engineered.

The homepage should **not** attempt to reproduce the full résumé.

---

# Proposed Route Structure

Recommended top-level routes:

```text
/
├── /work
├── /simulations
├── /resume
├── /research        # optional
├── /notes           # hide until populated
└── external links
    ├── GitHub
    └── LinkedIn
```

Minimum required for this redesign:

```text
/
/simulations
/resume
```

If `/work` does not exist yet, project CTAs may link directly to individual project/simulation pages.

---

# Homepage Section Order

Implement the page in this order:

1. `Hero`
2. `ProofStrip`
3. `FeaturedWork`
4. `ProfessionalSnapshot`
5. `EngineeringFocus`
6. `ResearchHighlight`
7. `SiteArchitecture`
8. `ContactCTA`

Do not place a traditional skills section before the projects.

---

# 1. Hero

## Goal

Answer:
- Who is Eliseu?
- What kind of engineer is he?
- Why is the profile distinctive?
- What should the visitor click next?

## Recommended Content

### Eyebrow

Optional.

```text
Software Engineer · Computational Scientist
```

If used, keep it visually small.

### Name

```text
Eliseu Venites Filho
```

### Primary headline

Preferred:

```text
Software Engineer & Computational Scientist
```

Alternative if the site is being optimized specifically for backend/systems roles:

```text
Software Engineer — Backend & High-Performance Systems
```

### Supporting copy

Recommended:

```text
I build high-performance backend systems and scientific software,
with a background spanning production engineering, numerical computing,
and computational physics.
```

Keep this to 2–3 rendered lines on desktop.

### Primary actions

```text
View my work
Résumé
```

Behavior:

- `View my work` scrolls to `#featured-work` or routes to `/work`.
- `Résumé` routes to `/resume`.

### Secondary links

Show directly in or below the hero:

```text
GitHub · LinkedIn · Email
```

Use recognizable text labels or accessible icons with labels/tooltips.

### Technical focus line

Optional compact line:

```text
Rust · C++ · Python · Julia · Backend Systems · Scientific Computing
```

Do not turn this into a large technology cloud.

---

# Hero Visual

## Preferred

Use a technical visual derived from actual work.

Good candidates:
- spectral criticality simulation,
- animated matrix/eigenvalue visualization,
- subtle phase-transition visualization,
- interactive particle/lattice visualization.

## Requirements

The hero visual should:
- support the narrative,
- not compete with the headline,
- degrade gracefully,
- not block page rendering,
- respect `prefers-reduced-motion`,
- remain optional on mobile.

## Avoid

- generic code screenshots,
- stock illustrations,
- fake terminal windows,
- abstract gradient-only artwork,
- giant technology logos,
- decorative visuals unrelated to actual work.

---

# 2. ProofStrip

## Goal

Provide immediate credibility without forcing the user to read the résumé.

## Layout

Desktop:

```text
[Nelogica] [Ph.D.] [5 Publications] [Rust / C++ / Python / Julia]
```

Mobile:
- 2×2 grid, or
- horizontally scrollable row if implemented carefully.

Prefer the 2×2 grid for accessibility and predictability.

## Recommended Items

### Item 1

Title:

```text
Software Engineer @ Nelogica
```

Subtitle:

```text
Production backend systems
```

### Item 2

Title:

```text
Ph.D. Computational Physics
```

Subtitle:

```text
UFRGS
```

### Item 3

Title:

```text
5 peer-reviewed publications
```

Subtitle:

```text
Complex systems & stochastic optimization
```

### Item 4

Title:

```text
Rust · C++ · Python · Julia
```

Subtitle:

```text
Systems + scientific computing
```

## Visual Style

This should be compact.

Do not use oversized cards.

Recommended:
- thin separators,
- low visual weight,
- muted subtitles,
- strong title typography.

---

# 3. FeaturedWork

Set:

```html
id="featured-work"
```

## Goal

This is the core of the homepage.

Show only three flagship projects.

Recommended order:

1. Spectral Signatures of Criticality
2. Sternhalma
3. Simulated Annealing / TSP

## Layout

Desktop:

```text
┌──────────────────────────────────────────────┐
│ Flagship project                            │
│ Spectral Criticality            [visual]    │
└──────────────────────────────────────────────┘

┌──────────────────────┐ ┌────────────────────┐
│ Sternhalma           │ │ Simulated Annealing│
│ [visual]             │ │ [visual]           │
└──────────────────────┘ └────────────────────┘
```

Mobile:
- one column,
- flagship card first,
- all visuals above or beside text depending on width.

Do not render all three with identical visual prominence.

---

# Featured Project Data Model

Prefer adding homepage metadata to the existing project data source.

Suggested schema:

```yaml
projects:
  - id: spectral-criticality
    title: Spectral Signatures of Criticality
    featured: true
    featured_rank: 1
    featured_size: large
    featured_summary: >
      Detecting phase transitions from the spectral properties
      of short time-series correlation matrices using the same
      computational code developed for my Ph.D. research.
    tags:
      - Rust
      - WebAssembly
      - Random Matrix Theory
    image: /images/projects/spectral-criticality.webp
    links:
      demo: /simulations/spectral-criticality/
      source: https://github.com/...
      research: /research/...
```

Additional projects:

```yaml
  - id: sternhalma
    featured: true
    featured_rank: 2
    featured_size: standard
```

```yaml
  - id: tsp-sa
    featured: true
    featured_rank: 3
    featured_size: standard
```

## Validation

At build time, fail or warn if:
- multiple projects share the same `featured_rank`,
- a featured project has no summary,
- a featured project has no visual,
- a featured project has no valid CTA.

---

# Featured Project 1: Spectral Criticality

## Title

```text
Spectral Signatures of Criticality
```

## Tags

```text
Rust · WebAssembly · Random Matrix Theory
```

## Summary

```text
Detecting phase transitions from the spectral properties of
short time-series correlation matrices, using the same Rust
computational code developed for my Ph.D. research.
```

## CTAs

Preferred:

```text
Live simulation
Research
Source
```

## Visual

Use:
- actual simulation output,
- compact animated preview,
- screenshot of the real interactive visualization.

Do not use a GitHub screenshot as the primary visual.

---

# Featured Project 2: Sternhalma

## Title

```text
Sternhalma — Multiplayer Systems & AI
```

## Tags

```text
Rust · Tokio · WebSockets · Python · PyTorch
```

## Summary

```text
Multiplayer game platform combining an asynchronous Rust server
with an AlphaZero-inspired self-play agent.
```

## CTAs

```text
Architecture
Server
Agent
```

If no architecture page exists yet:

```text
Source
Agent
```

## Main signals to emphasize

- asynchronous Rust,
- networking,
- actor-style architecture,
- WebSockets,
- binary protocols,
- MCTS,
- neural-network evaluation.

Do not overload the card with all of these as text.

---

# Featured Project 3: Simulated Annealing / TSP

## Title

```text
High-Performance Stochastic Optimization
```

## Tags

```text
C++ · Python · Algorithms
```

## Summary

```text
Reusable simulated-annealing software developed during my M.Sc.,
applied to NP-hard Traveling Salesman Problem instances and
generalized annealing methods.
```

## CTAs

```text
Explore simulation
Source
Publication
```

## Main signals

- reusable algorithm design,
- C++,
- optimization,
- performance,
- research-grade implementation,
- automated analysis.

---

# ProjectCard Component

Suggested interface:

```text
ProjectCard
- title
- summary
- tags[]
- image
- image_alt
- links[]
- featured_size
```

Optional:

```text
- eyebrow
- metric
- publication
```

## Interaction

- Whole card may be hover-reactive, but do not make the entire card one ambiguous link if it contains multiple CTAs.
- Primary CTA must be obvious.
- Keyboard focus states must be visible.
- Avoid excessive movement.

---

# 4. ProfessionalSnapshot

## Heading

Preferred:

```text
From Computational Research to Production Systems
```

## Goal

Explain the career path without duplicating `/resume`.

## Layout

Desktop:
- two columns.

Mobile:
- stacked cards.

Recommended blocks:

1. Nelogica
2. Ph.D. Computational Statistical Physics

---

# Nelogica Snapshot

## Heading

```text
Software Engineer — Nelogica
```

## Content

Keep to two short paragraphs or two compact bullet groups.

### Production Engineering

```text
Building low-latency backend services for financial software
used by thousands of daily users, including mission-critical
systems running across cloud and colocated infrastructure.
```

### Engineering Operations

```text
Automating internal workflows and shipping production systems
through CI/CD across AWS, Azure, and Equinix.
```

## CTA

```text
Full experience →
```

Link:

```text
/resume#experience
```

if anchors are available.

---

# Ph.D. Snapshot

## Heading

```text
Ph.D. Computational Statistical Physics
```

## Content

### Computational Research

```text
Built high-performance Rust simulations and Julia analysis
pipelines to study critical phenomena using random-matrix methods.
```

### Research Output

```text
5 peer-reviewed publications spanning phase transitions,
random matrices, complex systems, and stochastic optimization.
```

## CTA

```text
Research & publications →
```

Link to:
- `/resume#research`, or
- a dedicated `/research` route.

---

# 5. EngineeringFocus

## Goal

Replace the generic `Skills` block with capability-oriented groupings.

## Heading

```text
Engineering Focus
```

## Layout

Three columns on desktop.

Stack on mobile.

## Column 1

### Backend & Systems

```text
Rust
C++
Delphi
Tokio
PostgreSQL
Network services
Concurrency
```

## Column 2

### Scientific Computing

```text
Python
Julia
Rust
Numerical methods
Simulation
Time series
Optimization
```

## Column 3

### Infrastructure & Delivery

```text
Nix
Docker
GitHub Actions
GitLab CI
AWS
Azure
Cloudflare
```

## Presentation

Do not make this a wall of badges.

Prefer:
- short text list,
- restrained chips,
- or compact groups with one-sentence descriptions.

Example:

```text
Backend & Systems
Low-latency services, concurrency, networking, and data systems.

Rust · C++ · Tokio · PostgreSQL
```

This is stronger than a flat list.

---

# 6. ResearchHighlight

## Goal

Preserve the research differentiator without turning the homepage into an academic CV.

## Heading

```text
Research
```

## Main stat

```text
5 peer-reviewed publications
```

## Featured paper

Select one paper that:
- is first-author if possible,
- connects directly to an interactive project,
- demonstrates the research-to-software story.

## Narrative

The main visual concept should be:

```text
Published Research
      ↓
Rust Research Crate
      ↓
WebAssembly
      ↓
Interactive Browser Demo
```

## Implementation

Could be:
- a horizontal process diagram on desktop,
- vertical timeline on mobile.

## CTA

```text
View publications →
```

or:

```text
Read the research →
```

---

# 7. SiteArchitecture

## Heading

Preferred:

```text
This Site Is Part of the Portfolio
```

## Supporting statement

```text
One source of truth. Reproducible builds. Automated deployment.
```

## Goal

Turn the site's implementation into evidence of engineering capability.

## Diagram 1: Content

```text
resume/content.yml
        ↓
   ┌───────────┐
   │           │
  Zola       Typst
   │           │
 Website    Résumé PDF
```

If GitHub README is also generated from the same source, include it:

```text
resume/content.yml
   ├── Zola → Website
   ├── Typst → Résumé PDF
   └── Template → GitHub README
```

## Diagram 2: Simulations

```text
Rust
 ↓
wasm32
 ↓
wasm-bindgen
 ↓
wasm-opt
 ↓
Browser
```

## Diagram 3: Delivery

```text
Nix
 ↓
GitHub Actions
 ↓
Cloudflare Pages
```

## Technology line

```text
Nix · Rust/WASM · Zola · Typst · GitHub Actions · Cloudflare
```

## CTA

```text
See how it works →
```

Link to:
- repository README,
- architecture write-up,
- or dedicated `/work/site`.

---

# 8. ContactCTA

## Heading

```text
Interested in working together?
```

## Supporting text

```text
I'm a software engineer with a background in high-performance
computing and computational science.
```

## Links

```text
Email
GitHub
LinkedIn
Résumé
```

Do not add a contact form unless there is a concrete reason.

---

# Navigation

Recommended:

```text
[Eliseu]  Work  Simulations  Résumé  Notes  GitHub
```

## Rules

- Hide `Notes` until there is meaningful content.
- `Eliseu` or logo links to `/`.
- Keep GitHub external.
- Do not crowd the nav with every résumé section.

Alternative:

```text
[Eliseu]  Work  Research  Résumé  GitHub
```

Prefer whichever matches the routes actually available.

---

# Content Removed From Homepage

Move the following to `/resume`:

- full employment bullet lists,
- exact employment chronology,
- complete education history,
- France / exchange-program details,
- undergraduate research,
- complete skills inventory,
- full publication bibliography,
- complete project list,
- scholarships,
- GPA,
- language proficiency,
- every framework/library.

The homepage should link to detail, not duplicate it.

---

# Resume Page Requirements

The new `/resume` route should be the canonical full professional profile.

Recommended sections:

```text
Summary
Experience
Selected Projects
Education
Research / Publications
Technical Skills
Languages
```

Optional:
- downloadable PDF,
- print-friendly stylesheet.

The HTML résumé should be readable independently from the PDF.

---

# Content Source Strategy

Prefer maintaining a single structured content source.

The homepage should be generated from the same source data wherever practical.

Suggested additions:

```yaml
homepage:
  hero:
    title: Software Engineer & Computational Scientist
    summary: >
      I build high-performance backend systems and scientific software,
      with a background spanning production engineering, numerical computing,
      and computational physics.

  proof:
    - label: Software Engineer @ Nelogica
      detail: Production backend systems

    - label: Ph.D. Computational Physics
      detail: UFRGS
```

Projects:

```yaml
projects:
  - id: spectral-criticality
    homepage:
      featured: true
      rank: 1
      size: large
      title: Spectral Signatures of Criticality
      summary: ...
      image: ...
```

Experience:

```yaml
experience:
  - company: Nelogica
    homepage:
      visible: true
      summary: ...
```

Publications:

```yaml
publications:
  - id: ...
    homepage:
      featured: true
```

Avoid copying full textual blocks into page templates.

---

# Responsive Behavior

## Breakpoints

Use the site's existing breakpoints if already established.

Do not introduce arbitrary new breakpoints unless necessary.

General behavior:

### Desktop
- hero: two columns,
- proof strip: four columns,
- featured projects: 1 large + 2 smaller,
- experience: two columns,
- engineering focus: three columns,
- research flow: horizontal,
- architecture flow: horizontal or grouped diagrams.

### Tablet
- hero can remain two columns if space permits,
- featured project cards may stack,
- proof strip becomes 2×2,
- engineering focus can become 2+1 or stacked.

### Mobile
- single column,
- hero visual optional or moved below copy,
- primary CTAs remain visible without scrolling excessively,
- proof strip 2×2,
- all project cards stacked,
- research and architecture diagrams become vertical.

---

# Typography

Prioritize readability and hierarchy.

Recommended hierarchy:

```text
Hero H1      very prominent
Section H2   strong but restrained
Card H3      clear
Body         compact, readable
Metadata     muted
Tags         small
```

Avoid:
- excessive monospace use,
- terminal-style typography for all text,
- tiny metadata,
- very long line lengths.

Target body line length:

```text
60–75 characters
```

for large text blocks.

---

# Motion

Use motion only when it reinforces actual project content.

Allowed:
- subtle simulation previews,
- small hover elevation,
- small image transforms,
- restrained section reveal.

Avoid:
- parallax,
- decorative particle systems unrelated to work,
- large cursor effects,
- scroll-jacking,
- aggressive card movement.

Always respect:

```css
@media (prefers-reduced-motion: reduce)
```

Animated simulations should pause or simplify when reduced motion is requested.

---

# Accessibility

Required:

- semantic heading order,
- keyboard-accessible navigation,
- visible focus states,
- sufficient contrast,
- meaningful alt text,
- no information conveyed only by color,
- accessible labels for icon-only links,
- reduced-motion support,
- no auto-playing animation that cannot be disabled if distracting,
- sensible DOM order matching visual order.

Project images should have descriptive alt text.

Bad:

```text
Project screenshot
```

Good:

```text
Interactive spectral-density visualization used to detect a phase transition.
```

---

# Performance

The homepage should feel fast.

Targets:

- avoid shipping heavy JS for static content,
- lazy-load below-the-fold media,
- optimize screenshots/animations,
- use responsive image sizes,
- prefer WebP/AVIF where supported,
- avoid loading full simulation runtimes in cards unless necessary.

For project previews, prefer:
- prerendered image,
- lightweight animation,
- or deferred interactive preview.

Do not load every WASM simulation on homepage load.

---

# SEO

## Title

Recommended:

```text
Eliseu Venites Filho — Software Engineer & Computational Scientist
```

## Meta Description

Recommended:

```text
Software engineer and computational physicist building high-performance
backend systems, scientific software, and interactive simulations in
Rust, C++, Python, and Julia.
```

## Open Graph

Provide:
- title,
- description,
- canonical URL,
- custom preview image.

Use a professional preview image featuring:
- name,
- role,
- one technical visual.

## Structured Data

Add `Person` structured data if not already present.

Possible fields:
- name,
- url,
- jobTitle,
- sameAs,
- alumniOf,
- knowsAbout.

Do not overstuff.

---

# Analytics

If analytics are used, track only useful interaction events.

Recommended events:

```text
hero_view_work_click
hero_resume_click
project_demo_click
project_source_click
resume_nav_click
github_click
linkedin_click
email_click
```

Avoid tracking meaningless micro-interactions.

The main question is:

> Which proof points lead visitors into deeper content?

---

# Implementation Components

Suggested component tree:

```text
HomePage
├── SiteHeader
├── Hero
│   ├── HeroCopy
│   ├── HeroActions
│   └── HeroVisual
├── ProofStrip
│   └── ProofItem[]
├── FeaturedWork
│   └── ProjectCard[]
├── ProfessionalSnapshot
│   └── ExperienceSnapshot[]
├── EngineeringFocus
│   └── FocusArea[]
├── ResearchHighlight
│   ├── FeaturedPublication
│   └── ResearchFlow
├── SiteArchitecture
│   ├── ContentFlow
│   ├── WasmFlow
│   └── DeployFlow
├── ContactCTA
└── SiteFooter
```

If Zola templates are currently monolithic, this redesign is a good opportunity to extract reusable partials.

---

# Suggested Template Files

Example only; adapt to current repository structure.

```text
templates/
├── index.html
├── resume.html
├── partials/
│   ├── header.html
│   ├── hero.html
│   ├── proof-strip.html
│   ├── featured-work.html
│   ├── project-card.html
│   ├── professional-snapshot.html
│   ├── engineering-focus.html
│   ├── research-highlight.html
│   ├── site-architecture.html
│   ├── contact-cta.html
│   └── footer.html
```

Styles:

```text
sass/
├── _home.scss
├── _hero.scss
├── _projects.scss
├── _resume.scss
└── ...
```

Reuse the current design system rather than rebuilding everything from scratch.

---

# Suggested Section IDs

Use stable anchors:

```text
#work
#experience
#focus
#research
#architecture
#contact
```

Recommended:

```text
<section id="work">
<section id="experience">
<section id="focus">
<section id="research">
<section id="architecture">
<section id="contact">
```

These should be linkable directly.

---

# Visual Priority

Use this priority order when allocating page space:

```text
1. Hero identity
2. Flagship project
3. Production engineering
4. Other featured projects
5. Research differentiator
6. Engineering focus
7. Site architecture
8. Contact
```

The site architecture section is valuable but should not visually outrank professional experience or flagship work.

---

# Content Editing Rules

Homepage copy should follow these constraints:

## Headlines
Maximum:
- 8–10 words where practical.

## Project summaries
Target:
- 25–45 words.

## Professional summaries
Target:
- 30–50 words per block.

## Tags
Maximum:
- 3–5 per project card.

## CTAs
Maximum:
- 3 per project card.

Avoid:
- full résumé bullets,
- academic prose,
- generic adjectives,
- claims without evidence.

Prefer:
- scope,
- systems,
- algorithms,
- architecture,
- measurable scale,
- research output.

---

# Recruiter-Facing Tone

The homepage should communicate confidence through evidence.

Prefer:

```text
Built...
Designed...
Implemented...
Operated...
Published...
Automated...
```

Avoid:

```text
Passionate about...
Enthusiastic...
Hard-working...
Problem solver...
Team player...
```

Do not add a soft-skills section.

Show collaboration, ownership, and communication through concrete work on the résumé page.

---

# Acceptance Criteria

The redesign is complete when all of the following are true.

## Positioning

- [ ] The hero clearly identifies Eliseu as a software engineer.
- [ ] Computational science appears as a differentiator, not a competing identity.
- [ ] The primary role is understandable without scrolling.

## Navigation

- [ ] Full résumé is available at `/resume`.
- [ ] Homepage does not duplicate the full résumé.
- [ ] GitHub, LinkedIn, email, and résumé are easy to reach.
- [ ] Empty sections such as Notes are hidden from navigation.

## Featured Work

- [ ] Exactly three flagship projects appear on the homepage.
- [ ] Spectral Criticality receives the strongest visual priority.
- [ ] Each project has at least one concrete CTA.
- [ ] Each project uses an actual project visual.
- [ ] No project card is dominated by a technology list.

## Experience

- [ ] Nelogica is visible before the midpoint of the page.
- [ ] Production-scale work is mentioned.
- [ ] Full experience details remain on `/resume`.

## Research

- [ ] Ph.D. is visible as a credibility signal.
- [ ] Homepage shows the `5 peer-reviewed publications` signal.
- [ ] Only selected research is shown.
- [ ] At least one project visibly connects research to implementation.

## Skills

- [ ] The old broad skills inventory is removed from the homepage.
- [ ] Skills are reorganized into capability areas.
- [ ] Homepage skills emphasize the primary stack.

## Site Engineering

- [ ] The homepage explains that the site itself is engineered.
- [ ] Nix/build automation is surfaced.
- [ ] Rust/WASM simulation build flow is surfaced.
- [ ] CI/deployment flow is surfaced.
- [ ] This section remains visually secondary to project and experience content.

## Mobile

- [ ] Homepage works cleanly in a single-column layout.
- [ ] CTAs remain easy to tap.
- [ ] Project visuals do not overflow.
- [ ] Diagrams reflow vertically.
- [ ] Hero remains understandable without its visual.

## Accessibility

- [ ] Keyboard navigation works.
- [ ] Focus states are visible.
- [ ] Heading order is valid.
- [ ] Project images have useful alt text.
- [ ] Reduced-motion preference is respected.
- [ ] Contrast meets accessibility requirements.

## Performance

- [ ] Heavy WASM simulations are not eagerly loaded on homepage.
- [ ] Below-the-fold images are lazy-loaded.
- [ ] Project images are optimized.
- [ ] No large decorative JS bundle is introduced.

## SEO

- [ ] Page title reflects the new positioning.
- [ ] Meta description is set.
- [ ] Canonical URL is present.
- [ ] Open Graph metadata is present.
- [ ] Social preview image is intentional.

---

# Recommended Implementation Order

## Phase 1 — Information Architecture

1. Create `/resume`.
2. Move the existing full résumé content there.
3. Reduce `/` to the new section skeleton.
4. Update navigation.

## Phase 2 — Hero and Proof

1. Implement Hero.
2. Implement ProofStrip.
3. Add GitHub, LinkedIn, email, and résumé CTAs.
4. Verify mobile behavior.

## Phase 3 — Featured Projects

1. Add homepage metadata to project data.
2. Build reusable `ProjectCard`.
3. Add actual project visuals.
4. Implement the 1-large + 2-small layout.

## Phase 4 — Career Story

1. Add ProfessionalSnapshot.
2. Add EngineeringFocus.
3. Rewrite academic text into engineering-oriented copy.

## Phase 5 — Research and Architecture

1. Implement ResearchHighlight.
2. Implement the research → Rust → WASM flow.
3. Implement SiteArchitecture.
4. Link architecture section to source or write-up.

## Phase 6 — Polish

1. Accessibility audit.
2. Responsive audit.
3. Performance audit.
4. SEO metadata.
5. Social preview.
6. Remove dead/empty navigation items.

---

# Non-Goals

Do not include in this redesign:

- a chatbot,
- a large blog system,
- elaborate page transitions,
- a contact form,
- skill progress bars,
- animated percentage meters,
- a full GitHub activity feed,
- all repositories,
- all publications,
- every technology ever used,
- generic testimonials,
- decorative résumé timelines.

These add complexity without materially improving recruiter conversion.

---

# Final Product Principle

The homepage should not communicate:

> Here is everything I have done.

It should communicate:

> **I am a software engineer with unusually deep computational experience. Here are the strongest pieces of evidence.**

The résumé provides completeness.

The homepage provides:
- positioning,
- proof,
- hierarchy,
- curiosity,
- clear next actions.
