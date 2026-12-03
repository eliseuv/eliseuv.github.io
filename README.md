# [eliseuv.dev](https://eliseuv.dev)

My personal website, résumé PDF and GitHub profile README, all generated from this
one repository.

## Updating is a push to `main`

Everything here is derived. To add a job, a publication or a project, I edit one
YAML entry. To improve a simulation, I change the Rust code, or bump the research
crate it depends on. Then I push to `main`. CI rebuilds the WebAssembly
simulations, the résumé PDF and the site, deploys to Cloudflare Pages, and
regenerates the GitHub profile README. Nothing is built, uploaded or copied
between places by hand, so the site, the PDF and the profile can't drift apart.

```mermaid
flowchart LR
    subgraph Sources
        yml["resume/content.yml"]
        bib["bibliography/references.yml"]
        pages["content/ + templates/"]
        sims["simulations/ workspace"]
        artsys["artificial-systems<br/>research crate, submodule"]
        tpl["readme/README.md.j2"]
        redir["redirect/"]
        courses["course repos<br/>notes/, flake inputs"]
    end

    subgraph "Nix flake apps"
        nsim[".#simulations<br/>cargo → wasm-bindgen → wasm-opt"]
        nres[".#resume<br/>Typst"]
        nnotes[".#notes<br/>sync_notes.py"]
        nzola[".#zola"]
        nreadme[".#readme<br/>minijinja"]
        ndeploy[".#deploy<br/>wrangler"]
    end

    subgraph Outputs
        site["eliseuv.dev<br/>Cloudflare Pages"]
        profile["eliseuv/eliseuv<br/>profile README → GitLab mirror"]
        ghp["gh-pages<br/>eliseuv.github.io redirect"]
    end

    artsys --> sims --> nsim
    yml --> nres
    yml --> nzola
    yml --> nreadme
    bib --> nzola
    pages --> nzola
    nsim -- static/wasm --> nzola
    nres -- static/resume.pdf --> nzola
    nzola -- public/ --> ndeploy --> site
    tpl --> nreadme --> profile
    redir --> ghp
    courses --> nnotes -- content/notes --> nzola
```

## One source of truth

[`resume/content.yml`](resume/content.yml) holds my experience, education,
skills, projects and publications. Every consumer reads it directly:

- **Résumé PDF**: [`resume/resume.typ`](resume/resume.typ) loads it with Typst's
  `yaml()` and typesets the PDF that the site serves.
- **Website**: the Zola templates read it through `load_data`. This covers the
  landing page, the full résumé at `/resume/`, the project lists and the
  simulation pages. The homepage bio and ordered selection of simulation paths
  live in [`content/_index.md`](content/_index.md). Zola resolves those paths to
  the simulation pages, which supply the titles and URLs. The homepage also reads
  its build explanation from [`content/_index.md`](content/_index.md).
- **GitHub profile README**: [`readme/README.md.j2`](readme/README.md.j2) renders
  it with minijinja. The tech-stack badges come from the same skills and
  projects that the résumé lists.
- **Citations**: simulation pages cite entries from
  [`bibliography/references.yml`](bibliography/references.yml). My own papers
  are cited by the DOI of a publication in `content.yml`, so a paper is declared
  only once.

Cross-links between experience, education, projects, publications and
simulations are declared once, on one side. Templates derive the reverse
direction. An unknown id fails the build instead of silently dropping a link
(see [`templates/macros/links.html`](templates/macros/links.html)). The site
stays consistent because the build checks it, not because I remember to.

## Simulations run real research code

The [interactive simulations](https://eliseuv.dev/simulations/) are Rust crates in
the [`simulations/`](simulations) Cargo workspace. They are compiled to
`wasm32-unknown-unknown`, bound with `wasm-bindgen` and shrunk with
`wasm-opt -Oz`.

The lattice models are not toy reimplementations written for the web. They call
[`artificial-systems`](https://github.com/eliseuv/artificial-systems), the Rust
crate behind my research on random matrix approaches to correlated time series.
It is included as a git submodule and used as a path dependency. Its default
features are disabled so it builds for the browser, and `getrandom` is routed to
the browser's `crypto.getRandomValues`. So the dynamics running in your browser
are the same code that produces the research results.

| Simulation | Backed by |
| :--- | :--- |
| 2D Ising Model | `artificial-systems` |
| Contact Process | `artificial-systems` |
| Conway's Game of Life | `artificial-systems` |
| Spectral Signatures of Criticality | `artificial-systems` (incl. its spectral analysis) |
| Chiarella Model | `quant` (in-repo) |
| Simulated Annealing for the TSP | `annealing` (in-repo) |

The Spectral Signatures page compares live runs against precomputed reference
scans ([`static/data/spectral/`](static/data/spectral)). The same crate generates
those scans natively with `just generate-spectral-reference`. When the research crate
improves, updating the site means bumping the submodule and pushing. CI checks
out submodules and rebuilds everything.

## Notes are courses from their own repos

Each course under [`/notes/`](https://eliseuv.dev/notes/) lives in its own
repository, next to the code it explains (e.g. a Lean formalization), as a
`notes/` directory that is a Zola section. Those repos are `flake = false`
inputs listed in `notesSources` in [`flake.nix`](flake.nix). `nix run .#notes`
copies each one into `content/notes/<slug>/` (gitignored), and `.#zola` runs it
before every build. A course repo may point its input at a branch of rendered
notes instead of its source: category-theory's CI renders its notes against
the compiled Lean library and publishes them to its `site-notes` branch.

Publishing is automatic for such a course: after publishing, its CI sends a
`notes-updated` `repository_dispatch` naming its input, and
[`deploy.yml`](.github/workflows/deploy.yml) updates that input, builds,
deploys and then commits the new `flake.lock`. Otherwise it is
`nix flake update <input>` and a push.

The copy step ([`scripts/sync_notes.py`](scripts/sync_notes.py)) escapes the
punctuation inside every `$...$` and `$$...$$` span. Zola has no math mode, so
without that its markdown pass would collapse `\\` into `\`, strip the backslash
from `\{`, `\,` and `\|`, and read `*` as emphasis before KaTeX ever saw the
page. Pages marked `draft = true` are not built, and the Notes tab appears in
the nav only once a course or article has a published page.

A course's `_index.md` sets `sort_by = "weight"`, `template = "course.html"` and
`page_template = "course_page.html"`. Each page carries a `weight` and an
`extra.chapter`, which groups the course's table of contents. While writing,
`just notes-local <slug> <path-to-repo>` copies from a local checkout instead,
and `just dev-drafts` serves the unpublished pages too.

Notes never paste code. Code appears only as rendered by the course's own
repo (category-theory embeds declarations by name, each followed by a
`.lean-source` link to its lines at that commit). A course with an API reference (e.g. doc-gen4 docs
published by its own repo) registers the base URL under `extra.api_docs` in
[`config.toml`](config.toml), and pages link declarations with
`{{ decl(name="Some.qualified.name") }}`, which goes through doc-gen4's `find/`
page.

## Reproducible with Nix

[`flake.nix`](flake.nix) pins the whole toolchain: nixpkgs, a Rust toolchain
with the wasm target (via rust-overlay), Zola, Typst, minijinja, wasm-bindgen,
binaryen and wrangler. Each build step is a flake app:

| App | Does |
| :--- | :--- |
| `nix run .#simulations` | Build every simulation to WASM into `static/wasm/` |
| `nix run .#resume` | Compile the résumé PDF into `static/resume.pdf` |
| `nix run .#notes` | Copy every course's notes into `content/notes/` |
| `nix run .#zola` | Sync notes, then build the site into `public/` |
| `nix run .#readme` | Render the profile README into `public/README.md` |
| `nix run .#deploy` | Upload `public/` to Cloudflare Pages |
| `nix run` | Simulations, résumé and site in one go |

CI runs these exact commands, so there is no separate CI toolchain that could
drift from my machine. If it builds locally, it builds in CI. For the same
reason, the site is built in GitHub Actions and sent to Cloudflare Pages by
direct upload instead of through Cloudflare's own Git build, whose image has no
Nix.

## CI pipelines

| Workflow | Trigger | What it does |
| :--- | :--- | :--- |
| [`deploy.yml`](.github/workflows/deploy.yml) | Every push to `main` | Restores the Nix store cache (keyed on `flake.nix`/`flake.lock`), builds simulations → résumé → site, deploys to Cloudflare Pages |
| [`profile-readme.yml`](.github/workflows/profile-readme.yml) | Pushes touching `resume/content.yml` or `readme/` | Renders the profile README and commits it to [`eliseuv/eliseuv`](https://github.com/eliseuv/eliseuv), but only if it changed. The push triggers that repo's workflows, which keep its GitLab mirror in sync |
| [`redirect.yml`](.github/workflows/redirect.yml) | Pushes touching `redirect/` | Publishes a redirect stub to `gh-pages` as both `index.html` and `404.html`, so every old `eliseuv.github.io` link lands on eliseuv.dev |

Credentials and private data (Cloudflare token, profile-repo token, phone number)
live only in GitHub secrets. The phone number is injected into the résumé at
build time and never committed.

## Local development

```sh
nix develop      # or let direnv load the flake
just dev         # zola serve with live reload
just build       # full build: simulations, résumé, site
just --list      # everything else (watch-resume, fmt, clippy, deploy, ...)
```
