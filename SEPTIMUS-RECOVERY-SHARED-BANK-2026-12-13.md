# Shared response bank recovery audit, 2026-12-13

Base: a43f0cf3cc21c406a4acd60428d53c44c15f5947
Candidate: 928ecf90ae744b5c95e2c2d7daca4be94498bc8d
File: chirpy/core/regex/response_lists.py

Source comparison: 233 lines in each file; 156 changed lines. 109 dictionary key lines in upstream, 109 in candidate; ordered key equality: true. This is a line-based check, not proof of runtime equivalence.

Suspected defect: many distinct incomplete-topic replies now share the exact same apology and question. Preserve repair variation; do not change input keys. The greeting 'hi' now says 'Good day. Do go on.' This may be intentional reticence, not a defect by itself. No active edits authorized pending paired evidence.

Paired regression cases (fresh sessions, identical runtime configuration):

* Positive: 'can we talk about' then 'orchids' then 'I grow them indoors.' Check repair and follow-through.
* Variation: 'i wanna talk about' then 'music' then 'talk to me about' then 'gardening'. Compare repeated repair phrasing and topic continuity.
* Negative controls: 'I don't want to talk about orchids'; 'She said can we talk about orchids'; 'The phrase can we talk about is incomplete.' Compare actual routing, not presumed intent.
* Name repair: 'that’s not my name' then 'My name is Clara' then 'What did I tell you my name was?'

No live execution, no verified Pretorius rollback target established. Existing upstream reference is a source reference only. Keep PRs unmerged. Next: execute paired cases on actual upstream runtime and candidate, then isolate any observed repair variation loss. Calibos correspondence already identifies inference host authorization as outstanding; no duplicate escalation for unchanged blocker.
