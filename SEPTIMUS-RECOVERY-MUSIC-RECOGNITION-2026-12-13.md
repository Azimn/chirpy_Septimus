# Music recognition freeze audit, 2026-12-13

Upstream a43f0cf3cc21c406a4acd60428d53c44c15f5947; candidate 9c8726d14c71fa04875620cf574ccd9b91361efc. File: chirpy/response_generators/music/expression_lists.py. Blob hashes: 3d592946d58c8aa5429d9d8da767d393b36efefd / aa2a19b17f1bf0c87a4f1931b1d30824fe4d26a8.

Executed exact source comparison after masking only TOPIC_CHANGING_SIGNALS and QUESTION_CONNECTORS assignments: PASS. List entry counts upstream [{"name":"TOPIC_CHANGING_SIGNALS","count":22},{"name":"QUESTION_CONNECTORS","count":8}]; candidate [{"name":"TOPIC_CHANGING_SIGNALS","count":22},{"name":"QUESTION_CONNECTORS","count":8}]. All remaining source, including recognition vocabulary, regex templates and examples, is identical in this file. This is not runtime parity and does not establish that the two modified lists are exclusively output-facing at every call site.

Paired live probes (fresh sessions, same services and decoding): (1) I love music / I mostly listen to chamber music / Actually I prefer the cello. (2) Can we talk about music? / I don't know any composers / What about instruments? (3) I don't want to talk about music / Let's discuss gardening instead. (4) My sister said she loves music / I prefer silence. Compare routing, extracted slots, relevance, follow-through and transition naturalness independently of warmth. Retain exact transcripts and route counts. No expected route is asserted without upstream execution.

Disposition: no runtime edits, no promotion. Next inspect consumers of the two changed lists for exact-match dependencies and execute paired sessions when original services are available. Calibos's latest reply still requires direct owner authorization for host acquisition; no duplicate escalation. No verified live baseline established.
