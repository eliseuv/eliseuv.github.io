# Personal website + resume — task runner
# Run `just` or `just --list` to see all recipes.

default:
    @just --list

# --- Development ---------------------------------------------------------

# Serve the Zola site locally with live reload.
dev:
    zola serve

# Copy course notes from a local checkout instead of the pinned flake input,
# e.g. `just notes-local category-theory ~/Projects/learning/category-theory`;
# then `just dev-drafts` to see unpublished pages.
notes-local slug path:
    nix run .#notes -- "{{slug}}={{path}}"

# Serve with draft pages included.
dev-drafts:
    zola serve --drafts

# Validate internal/external links and structure without building output.
check:
    zola check

# --- Building -------------------------------------------------------------

# Build everything: WASM simulations, resume PDF, then the Zola site.
build:
    nix run .#default

# Build only the WASM simulations into static/wasm.
build-simulations:
    nix run .#simulations

# Build only the resume PDF into static/resume.pdf.
build-resume:
    nix run .#resume

# Render the GitHub profile README into public/README.md.
build-readme:
    nix run .#readme

# Copy every course's notes from the pinned flake inputs into content/notes.
build-notes:
    nix run .#notes

# Build only the Zola site (expects simulations/resume already built); syncs notes first.
build-zola:
    nix run .#zola

# Live-preview the resume PDF as you edit the Typst source.
watch-resume:
    typst watch --root . resume/resume.typ static/resume.pdf

# Regenerate the precomputed spectral reference scans (native, ~40 min on 16 threads).
generate-spectral-reference:
    cd simulations && cargo run --profile generate --features generate -p spectral_criticality --bin gen_reference -- ../static/data/spectral

# --- Deploying --------------------------------------------------------------

# Upload the built public/ to Cloudflare Pages (run `wrangler login` first, or export CLOUDFLARE_API_TOKEN/CLOUDFLARE_ACCOUNT_ID).
deploy:
    nix run .#deploy

# --- Formatting & linting --------------------------------------------------

# Format Rust and Typst sources.
fmt:
    cd simulations && cargo fmt
    typstyle -i resume/*.typ

# Check formatting without writing changes.
fmt-check:
    cd simulations && cargo fmt --check
    typstyle --check resume/*.typ

# Lint the Rust simulation crate.
clippy:
    cd simulations && cargo clippy --target wasm32-unknown-unknown -- -D warnings

# --- Cleaning ---------------------------------------------------------------

# Remove all build outputs.
clean:
    rm -rf public
    rm -rf static/wasm
    rm -f static/resume.pdf
    cd simulations && cargo clean
