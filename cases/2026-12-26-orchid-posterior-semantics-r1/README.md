# ORCHID × pycalphad R1 — joint posterior semantics

[Download replay ZIP](archive.zip) · SHA-256 `77f8ffefecdef5ed2803e590b285c949e46115fab40191a2dcc061ab864b69c2` (40,818 bytes). See REPORT_zh-TW.md and REPLAY.md within archive.

Original source: Raymundo Arróyave, [ORCHID posterior v0.1.0](https://github.com/orchid-calphad/orchid-posterior/releases/tag/v0.1.0), [pinned commit](https://github.com/orchid-calphad/orchid-posterior/tree/45f3c41854f3e0da1b5df253de9c354ac0d77cdc), DOI [10.5281/zenodo.25260085](https://doi.org/10.5281/zenodo.25260085), [pycalphad v0.12.1](https://github.com/pycalphad/pycalphad/releases/tag/0.12.1). ORCHID Python MIT, specification/schema/docs/synthetic data CC BY 4.0; retain attribution and upstream license. No upstream modifications.

**PASS (bounded)**: 512 source vectors regenerated with published f64 SHA, native 5 tests passed, 122/122 published rows rendered, 1,000 support-preserving samples, all 17 artificial two-phase equilibria independently checked. Same marginal distributions and covariance, yet BETA probability 5/36 vs 3/36 (5.56 pp). Synthetic, not a real material prediction. Released compact and shuffled product differ; at 1800 K P(L<0) = 9.96%, 10.77%, 25.59% (source, compact, independent marginals). This is interaction coefficient sign, not actual phase probability. Negative controls retained and clean ZIP replay compared.
**HOLD** real materials, fitted posterior, pycalphad main, new-event generalization, experimental proof.
