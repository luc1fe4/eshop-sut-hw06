---
name: api-test-generator
description: Generate source-grounded API test designs and Postman drafts from selected EShop features, with explicit uncertainty and human audit evidence.
---

Read selected API spec and SRS before source. Apply academic requirements from supplied assignment PDF. Keep selected feature groups explicit; dependencies are fixtures, not additional assigned features.

For each feature save separate intermediate outputs: A input/output identification, B equivalence classes, C sourced boundaries, D state sequences, E security applicability, F schema analysis. Only then consolidate G structured cases. Use >=35 meaningful cases per feature when the assignment requires it; do not pad with duplicates. Distinguish SPECIFIED, IMPLEMENTATION_ONLY, UNSPECIFIED and CONFLICTING. Unknown expected behavior becomes BLOCKED or exploratory, never a passing business test.

Use the case contract in ../../tests/cases.original.json and workflow rationale in ../../docs/generator-design.md. Preserve original content; corrections and human approval are separate records. Never mark human approval or student authorship based on execution. Keep five student extension slots blank per feature until actually authored. Require student ID on every HTTP request. Never run original EShop database.js: it drops tables on import. Copy unmodified server/database source into a disposable isolated directory.

Export with ../../scripts/build-collection.cjs only after validating the selected contract. Execute with ../../scripts/run-suite.cjs on loopback fixtures. Existing generation replay validation: ../../scripts/generator-demo.py. For changed source hashes reanalyze, do not bypass source drift. Preserve real command output and separate requests/assertions/case counts. Do not generate the student's self-drawn diagram or publish issues/push without authorization.
