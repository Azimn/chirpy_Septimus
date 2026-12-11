# Comparative quality audit, 2026-12-11

Baseline: a43f0cf3cc21c406a4acd60428d53c44c15f5947.
Conversion tested: 17d025dfccabba9cd4ae9b23d33339ee0489b757.
PR #1: septimus-repeat-repair-dec11, registration commit a76ea0762cef9e61ffe0a43eaf4dbce795fb36a6.

New evidence: 30 targeted normalized utterances were executed against Python regexes reconstructed from the retrieved repository SAY_THAT_AGAIN list and RegexTemplate compilation rules. 10/12 direct requests recognized; 3/18 negative controls rejected; 13/30 total correct. False positives include negated requests, reported speech, requests to repeat an experiment, and "i didn't catch that train". This intentionally adversarial sample is not overall conversational accuracy. The word list is identical across the three versions.

Source blob comparison confirms that the local agent, dialog manager, ranking algorithm, and core state are unchanged across all three versions. ONE_TURN_HACK is absent from LocalAgent's active generator list. The PR's candidate remains NO priority, below universal fallback. Registration in TiebreakPriority alone does not resolve either defect. Do not merge or activate the PR until qualified. Experimental neural conditioning remains off pending paired inference evidence.

The current audit could not execute a live conversation: GitHub DNS resolution failed, docker was absent, and ParlAI/transformers were not installed. No conversational non-inferiority finding can be made. No human ratings were collected. A portable paired 32-turn capture and review utility, diagnostic probe, and actual probe log were delivered to Jay in septimus_quality_audit.zip; the capture utility compiled and its CLI started but was not tested against live services.

Next bounded action: qualify repetition recognition, actual registration, candidate eligibility, and competing routes together on a review branch. Compare original, conversion off, conversion on with same real model/checkpoint and matching services, at least five paired seeds; retain exact transcripts and errors. Independent human ratings of relevance, continuity, naturalness and social competence are required. No new crashes, unintended termination, state corruption or negative-control hijacks. Proposed margins for owner review before measuring: 5 percentage points for responsiveness/continuity and 0.25 on a four-point naturalness scale. Require the existing absolute thresholds as well. Never substitute persona fidelity for conversational competence.

No production modifications made during this audit. Keep main untouched.
