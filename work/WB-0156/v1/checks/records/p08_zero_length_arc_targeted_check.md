# Targeted check: arc-indicator range

Checker: GPT-6 Astra (ChatGPT Pro mode; reasoning effort not exposed), nonediting referee. Date:7December2026UTC.

Root's full-page visual read prompted explicit clarification of the unnumbered sharpness paragraph: replace an arc of length ell≤1/2 by an arc of length0<ell≤1/2 before asserting V=2.

**APPROVED.** For0<ell≤1/2 the indicator has exactly two jumps, each of absolute size1, hence V=2. Its distance to constants is ell, and the split-median calculation gives delta=min(ell,1/2−ell). At ell=0 the indicator vanishes almost everywhere, so V=D=delta=0; the displayed V=2 formula would not apply to a degenerate null arc. Constants are already included separately in every main statement. The positive-deficit sharpness proof only uses ell in[1/4,1/2), so no downstream proof changes.

Under the usual nondegenerate meaning of arc, the edit makes an implicit domain restriction explicit. Regardless of finding label, the audit records the actual zero-length boundary test and does not suppress it. No main theorem or classification changes. Exact final hashes and release approval must follow the revised build and the changed-page inspection.
