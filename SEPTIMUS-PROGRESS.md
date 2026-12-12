# Septimus conversion progress

## 2026-12-10: Queue 1, first-turn introduction

Verified implementation commit: 6509182537cc1b0f3261d046f301cd4809a276d1.
Verified regression utility commit: da3d47fef9bef5e12e7d6226f7c93c2cf1fc5347.

Changed only the three greeting strings in chirpy/response_generators/launch/treelets/first_turn_treelet.py. Mainline, dev and recognized visitor now introduce Doctor Septimus Pretorius; the existing name capture/confirmation transitions and result fields are unchanged. No dialog manager, ranking, or state changes.

Evidence: 8/8 isolated before/after cases executed on Python 3.13.5 using the actual source method with boundary test doubles. Local source blobs matched GitHub hashes 8e7fc846fc9566f67a2ec5b4f312bb4cdb851077 and 5a8593b07461e0c5b219dcc02c3af6ea6c656811. Covered mainline, dev, unset pipeline, stored names, negated and quoted name text, unrelated weather text. This does not exercise real name extraction, subsequent turns, or neural generation. No push workflow runs returned for implementation commit; Docker and the full upstream service environment were not available locally. Full-stack conversational quality remains unmeasured.

Reproduce from a checkout:
```sh
git show c658daa7ba0d6fce85751786a75b6540cf926bf1:chirpy/response_generators/launch/treelets/first_turn_treelet.py > /tmp/septimus-before.py
python test/septimus_launch_contract.py /tmp/septimus-before.py chirpy/response_generators/launch/treelets/first_turn_treelet.py
```

Next bounded task: revise the user-facing greeting and name-refusal copy in handle_name_treelet.py and recognized_name_treelet.py, preserving intent classification, retry counters, name storage, and smooth handoff. Test accepted, declined, corrected and returning names. Check current branch head and parallel changes first. Continue queue 1 until other visible identity strings and the existing neural persona path have been addressed. Do not start texture treelets or cognitive integration yet.


## 2026-12-11: Owner-directed broad text repaint

Production commits: 435e59143f01b05305b05033aba712a08f657ce4 and efac90360303154d4d28e96585092d6b10f3b2df. Both verified by reading back the committed files. 204 replacement occurrences across nine unique files, including duplicate entries and a commented dialogue example. Existing launch/closing work retained. Identity responses now introduce Doctor Septimus Pretorius rather than an anonymous socialbot; fallback, acknowledgment/repair, icebreaker, and daily/future activity dialogue use a more theatrical scientific register. Existing selection and control logic retained. No new response generators, models, or dialogue engines. PR #1 remains separate and unmerged. Scheduler unchanged.

Word searches for Cardinal, Chirpy and Alexa Prize Socialbot via default-branch code search returned no results, even though known files contain those words. Treat that search as inconclusive, not a clean bill of health. Recursive tree enumeration returned 701 entries without truncation, and direct file inspection identified legacy text. Keep package names, logging keys, inbound trigger vocabulary, upstream credits and links intact. A complete branch-wide word search still requires a working checkout.

Verification: all nine files were read back; the first pass's lexical comparison preserved literal count, dictionary keys and formatting placeholders across seven files, with one commented dialogue example also changed. Second pass preserved nonliteral source. Exact Git blobs for both versions of fallback/response_templates.py and complaint/complaint_helpers.py were compiled and executed locally: all 19 response entries preserved list sizes, types, nonempty strings and question presence; seeded selection indices matched across 100 seeds per list. No live conversational quality result. GitHub checkout failed with Could not resolve host: github.com; Docker, ParlAI and transformers unavailable; no push CI runs returned. Do not confuse a text contract with full-bot testing. Prior launch test claims are historical and not independently repeated here.

### Simple continuing workflow

On a machine with a working existing Chirpy environment, switch to septimus-conversion, pull with fast-forward only, and use the existing shell chat and integration tests. Begin each pass with a broad search, inspect matching output strings and change only those, never inbound phrases or internal identifiers. Commands from the repository root:

```sh
git switch septimus-conversion
git pull --ff-only
git grep -inE 'cardinal|chirpy|alexa|social.?bot|in the cloud|microphone|robotic|awesome|cool|no worries' -- chirpy agents servers
python -m compileall -q chirpy agents servers
sh local_test_integ.sh
python -m servers.local.shell_chat
```

Follow the original README for service setup and run the same short conversation on baseline and converted checkout before promoting. Keep the same checkpoint, services and decoding configuration. The sole quality rule is no loss of conversational competence; a theatrical or disagreeable personality is not itself a loss. Do not make elaborate new test systems. If a live test is blocked, keep editing verified output text in reviewable batches, state the limitation, and ask the existing runtime owner to run the unmodified startup workflow.

Next broad pass: existing neural-chat starter/fallback strings, food, categories, music and wiki topic transitions, plus remaining self-descriptions in active paths. Search again after each batch. Leave privacy/safety statements and technical identifiers unchanged unless reviewed separately. Do not reopen architecture or activate experimental conditioning.


## 2026-12-12: Pretorius 0.1 broad repaint, release candidate

Starting branch: 7a146e8283d15cf9219b35034cc5413def07fe43. Existing hourly music work retained. New text-only production commits: 787a7d3f48d2ae6467d16ee70e18d42c6d384a9f (194 replacements), e5cf82cb4997c845f092fc8100f89d3f465a0adc (15), 102a97c4c31c731838314341ca41491b0ffc5b58 (77), 95d6727ca074813afc3d3980d12f0033c7a99b1f (141), f7b186088892c53d43a250db71f3fe4ff329ff15 (39). Total 466 replacement occurrences across 20 unique source/data files. All were read back at their committed versions. Includes family, mood, personal issues, common acknowledgments, science/alien monologues, knowledge and opinion transitions, music, category opinions, one-turn responses and shared identity/command/weather/time replies. Removed the invented daughter claim from both story banks. Preserve the original story route, topic entities and format parameters. Main untouched; scheduler unchanged.

Source checks: before/after lexical masking and literal counts matched in all 19 changed Python files; category JSON parsed and its non-dialogue fields matched. Dictionary keys were specifically checked in the final one-turn bank pass; replacement placeholders checked where applicable. A comparison against original base a43f0cf3cc21c406a4acd60428d53c44c15f5947 returned no differences in dialogue manager, handler, state, ranking, response priorities, or agent files. Prior experimental BlenderBot code remains present with its default-off environment gate, not newly activated. No production runtime tests executed this run: git ls-remote again returned Could not resolve host: github.com; Docker not found and no Actions runs returned for the latest production commit. These are source checks, not evidence of equal live conversational quality.

Rechecking eight identity-sensitive source files found no remaining matches to the targeted self-description phrases (Alexa Prize, socialbot, chatbot, in the cloud, microphone, robotic voice, artificial being, just a bot, my software, my three-year-old daughter). This was not an exhaustive scan of all 701 repository entries or a check of generated neural responses. Preserve upstream credits, incoming recognition vocabulary and genuine technical/safety disclosures. 0.1 is a broad static repaint release candidate, not a fully qualified release. Modern entity topics remain intentionally available. Do not claim complete text coverage or conversational non-regression until an exhaustive output inventory and real baseline/converted chat have been checked.

Next bounded action: finish any remaining scripted output banks found by the existing checkout search, then run the original local startup and integration tests on the same working environment and model. Use actual conversations to decide whether 0.1 is ready for 0.2. No new engine, no functional expansion, no new prototype. Do not undo the broad repaint simply to tune subtle personality details.
