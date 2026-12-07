# Build: E_SP_STABILITY

## Exact approved files

TeX SHA256: 72a74bc37d89c1efe19938f09c420037b6fa26605872efd9b4565b4d6d412feb  
PDF SHA256: c5e9c3faee66951d59fbee1876150ebbd93c0344a3900278359fadd95128f9d0

The document uses pdfLaTeX, with an embedded bibliography and no external source or image files. Run the following command three times from this directory:

```sh
pdflatex -interaction=nonstopmode -halt-on-error AUDIT_WAITING_PAPERS_20261206_E_SP_STABILITY.tex
```

In the audit runtime, the build used the same command with an explicit output directory and these environment values:

```sh
export TEXMF='{/usr/share/texlive/texmf-dist,/usr/share/texmf,/etc/texmf}'
export TEXMFVAR=/workspace/scratch/26bba572f9b0/tmp/tex_local
export TEXFORMATS=/workspace/scratch/26bba572f9b0/tmp/tex_local:
export TEXFONTMAPS=/workspace/scratch/26bba572f9b0/tmp/tex_local:
```

For literal reproduction, use the exact environment strings and complete command array in records/p08_final_build.json; the TEXMF brace value there has no spaces. The environment overrides locate this runtime's TeX installation and are unnecessary on a normal configured TeX Live installation.

## Verified output

Three passes exitedzero. The converged final log has no undefined reference/citation, no rerun warning and no overfull box. The PDF has9pages. All pages received actual visual inspection: root viewed every page before the final two-character positive-length clarification, then viewed the sole changed final page5; the other eight final PNGs matched byte for byte. Exact hashes and observations are in records/p08_final_visual_manifest.json and records/p08_final_visual_review.md.

The178-wordabstract matches DEPOSIT. The source has12formal assertions,9proof environments and4complete main statements in Section1;6defined/used bibliography keys occur10times. The author field is empty; original addresses andCC0are preserved. Allfourmain statements have frozen independent proofs and full post-freeze comparison, with the incidental later status-tool exposure explicitly recorded. Allreported exact finite computations have a clean-directory rerun; no formal or human verification is claimed.

The final nonediting release disposition is saved in records/REFEREE_E_SP_STABILITY_FINAL_RELEASE.md. The exact approved files were then assembled in posting_ready.
