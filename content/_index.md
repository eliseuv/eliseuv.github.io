+++
title = "Eliseu Venites Filho — Software Engineer & Computational Scientist"
description = "Software engineer and computational physicist building backend systems, scientific software, and interactive simulations in Rust, C++, Python, and Julia."
sort_by = "date"
template = "index.html"

[extra]
research_flow = "Published research → Rust computational model → WebAssembly → interactive browser simulation"
contact_intro = "Software engineer with a background in high-performance computing and computational science."
build_intro = "One information source and one research-grade scientific library. Reproducible builds. Automated deployment."
build_notes = """
My experience, skills, projects, and publications live in [one YAML file](https://github.com/eliseuv/eliseuv.github.io/blob/main/resume/content.yml). Zola uses it for the [web résumé](/resume/), Typst produces the [résumé PDF](/resume.pdf), and minijinja generates the profile README published on [GitHub](https://github.com/eliseuv/eliseuv) and mirrored on [GitLab](https://gitlab.com/eliseuv).

The lattice simulations share the [artificial-systems research crate](https://github.com/eliseuv/artificial-systems). Cargo and wasm-bindgen compile the simulations to WebAssembly for the site. [Nix pins the build tools](https://github.com/eliseuv/eliseuv.github.io/blob/main/flake.lock) so local builds and CI use the same toolchain. [GitHub Actions](https://github.com/eliseuv/eliseuv.github.io/actions) builds the outputs on pushes to [main](https://github.com/eliseuv/eliseuv.github.io/tree/main), deploys the site with Wrangler to Cloudflare Pages, and publishes the profile README.
"""

[[extra.featured]]
page = "simulations/spectral_criticality.md"
alt = "Correlation-matrix eigenvalue histogram against the Marchenko–Pastur law and temperature scans across the critical point."

[[extra.featured]]
page = "simulations/chiarella.md"
alt = "Phase portrait of mispricing and the trend signal, alongside price, fundamental value, returns, and a mispricing histogram."

[[extra.featured]]
page = "simulations/tsp_annealing.md"
alt = "A tour through randomly placed cities during cooling, with plots of cost and acceptance rate."
use_project_description = true
+++

I build high-performance backend systems and scientific software, with a background spanning production engineering, numerical simulation, and computational physics.
