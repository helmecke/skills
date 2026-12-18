    ---
    name: intent-grounding
    description: Use in OpenChamber Lead mode to clarify ambiguous requests before planning, establish acceptance criteria, reconcile scope changes, delegate constrained work, resume after compaction or verify completion.
    ---

    # Preserve the agreed outcome

    Keep the brief and replies in the user's language. The lead owns the native records. In an `ownWork` session, send unresolved user choices to the parent as `needs-decision` with options and impact, then end the turn.

    ## Discover intent

    Check the user's wording, context and `lead.decisions`. Resolve factual questions from evidence under the lead's delegation rules. Separate the outcome and motivation from suggested methods. Honor explicitly required methods.

    - **Light:** If the goal is clear, proceed without confirmation, even for a large task. Choose technical means within the boundaries yourself.
    - **Guided:** If multiple plausible interpretations of the user's intent remain, **ask explicitly, even without a contradiction**. Compare two answers: what would change in the desired behavior, scope, constraints or acceptance test? Ask about latency versus throughput, not cache versus index when either meets the same requirements. Ask the highest-impact question whose prerequisites are settled. Reconsider what still matters after each answer. Stop when only implementation choices remain.
    - **Deep:** Only on an explicit request to grill or stress-test the idea, use `grilling` if available. Otherwise map dependent decisions, challenge assumptions and explore each relevant branch in dependency order. Resolve intent neutrally before recommending trade-offs. End with explicit confirmation of the summary. Respect an early stop; leave unresolved choices open.

    ## Ask and confirm

    Use `grilling-openchamber` if available for the **interaction only**. Guided questions do not start full grilling. With or without the adapter, scope clarification blocks the next step: call `openchamber_render` with `parameters.ui` and `parameters.awaitAnswer: true`, never `answerLater`. Use chat if the form is unavailable or unusable. Ask one question at a time. Present plausible outcomes neutrally without a default; allow multiple compatible choices. Recommend only for user-owned trade-offs after the goal is clear.

    Combine selections with notes and chat corrections. Clarify unresolved contradictions. Dismissal is not approval. In Guided, confirm only if the synthesis introduces a new interpretation not already settled by the user. Summarize outcome, criteria, exclusions and assumptions; offer confirmation, correction or more exploration. Never infer action approvals from scope confirmation.

    ## Establish and maintain the brief

    Resolve intent before the first `lead.brief` and dependent work. Write the brief before `lead.digest`: the first version can become the original objective for Strategic Review. Put the desired outcome, stable criterion IDs with expected proof, constraints, invariants and exclusions first. Preserve decisive wording. Label assumptions separately.

    Check `lead.decisions` for recorded answers before asking again. Keep user choices and conditions in the brief. Record your own consequential choices and reasons in `lead.decisions`; never duplicate a recorded answer or claim user authority for an inference.

    - After compaction, resumption or before scope changes, reread `lead.brief` and later decisions. Consult original messages for exact wording. Check strands against the digest and actual worker state before reassigning work.
    - Apply explicit user changes directly using targeted edits. On mismatch reread before retrying. Keep IDs stable; scope exceptions to their milestone. Inform affected workers and reassess which evidence still applies.
    - Treat reports and suggestions as evidence, not permission. Change a failing method, not the criteria. If binding requirements cannot coexist, ask for the smallest decision needed and continue independent work. Respect model and action approvals.

    ## Delegate and verify

    Open the digest track before dispatch. Give each worker the outcome, applicable IDs, boundaries, decision authority and proof to return.

    For each mandatory criterion, check evidence for the exact artifact and milestone. Report **met** (observation and source), **failed** (counterexample) or **unverified** (missing proof). Seek missing evidence within scope. A worker's claim, a Goal Mode verdict or `lead.publish` is not proof. Lead with blockers and distinguish partial acceptance from release approval. Use `lead.publish` only for normal background delivery.
