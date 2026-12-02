# Indonesian CS / AI / Robotics Academic Writing Rule

When drafting, editing, reviewing, or translating Indonesian academic or technical documents (reports, proposals, theses, papers) in Computer Science, AI/ML, Control, or Robotics:

1. **Activate `scientific-id-style`** before writing prose or performing a language/terminology audit, and follow its `references/style-constitution.md` and `references/universal-lexicon.json`.
2. **Avoid raw English-to-Indonesian calques** for CS/AI/Robotics terms: keep metrics, algorithms, optimization/loss terms, ML paradigms, and tech-stack/sensor/ROS 2/PyTorch identifiers in English (*italic*), unless the term is an established Indonesian technical convention listed in the style constitution.
3. **Never use ambiguous translations**: do not render ML *offline/online* as *luring/daring*, *real-time* as *waktu nyata*, *differentiable* as *terdiferensiasi*, *pretrained* as *pralatih*, or *loss* as *kerugian*.
4. **Enforce first-occurrence glossing** (`tanpa peta (map-free)`, `kebijakan (policy)`) on first mention only when specified, then maintain strict terminology parity across front matter, tables, figures, and body text.
5. **For audits**, apply the two-pass workflow (deterministic CLI scan + fresh-context semantic sweep) and report structured revision codes (`T`, `I`, `K`, `F`) paired with a highlighted PDF copy when a PDF is available.
