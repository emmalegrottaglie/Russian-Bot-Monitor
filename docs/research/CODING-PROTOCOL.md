# Human double-coding protocol for precision tallies

The precision tallies in `precision-2026-11-16.json` were produced by AI subagents.
Before any of them are used in a published or headline claim, re-code them by hand:

1. Sample about 50 posts per term, drawn the same way as the original check.
2. Two human coders code each post as A (anti-trans use), P (pushback), N (neutral/news), O (other meaning) or ? (unclear), using the rule written down before coding starts.
3. Resolve disagreements by discussion and record the final rule.
4. Report observed agreement and Cohen's kappa.
5. Update the JSON only after both coders agree; set `human_verified: true` and `provisional: false`.
6. Keep the AI-coded file as a separate provisional copy for comparison.

Until this is done, the tallies stay provisional.