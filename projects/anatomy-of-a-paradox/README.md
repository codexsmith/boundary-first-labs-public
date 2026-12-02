# The Anatomy of a Paradox

**Boundary First Labs | Public research and education program plan | v0.1.0 | 2026-12-01**

*Mathematical reference experiments in boundaries, representation, transformation and invariance.*

## 1. Purpose

A paradox is an opportunity to inspect the relationship between what a system actually does, what a representation permits us to infer, and what we expected to remain invariant. Some apparently contradictory results are consistent mathematics. Others expose inconsistent assumptions, underspecified procedures, genuine impossibility theorems, or mismatches between models and physical observations. We must not assume in advance that every paradox is merely a misunderstanding or that one explanatory method resolves every case.

The program will assemble a public, progressively developed suite of classical mathematical and interdisciplinary examples. It has two distinct goals:

- **Public education:** make familiar paradoxes inspectable through explicit constructions, derivations, and counterexamples.
- **Research calibration:** use established results and independently assessable witnesses to test whether a boundary-first diagnostic correctly distinguishes the mechanisms underlying apparent contradictions, actual inconsistencies, and formal or empirical limitations.

Calibration of the Abstract Boundary Framework is a proposed research objective, not a claim that the framework has passed this suite. The program exposes no confidential implementation or proof-checking machinery.

## 2. Case 00: the worked example

Begin with [Gabriel's Horn: A Boundary-First Examination of the Painter's Paradox](../gabriels-horn/README.md), v0.1.0. The [original published snapshot](https://github.com/codexsmith/boundary-first-labs-public/blob/81aebfb28b49d3ca4c89871b94ff75bd7dcdbf2e/projects/gabriels-horn/README.md) is immutable by reference to its commit.

Gabriel's Horn has finite three-dimensional volume and infinite lateral surface area. The reference note establishes these results, compares dyadic contributions, specifies a saturated radial interior coating separately from an exterior fixed-thickness coating, and generalizes the convergence thresholds.

The result is not an inconsistency in calculus. It illustrates why finiteness does not automatically transfer between measures of different dimension and why a thin-layer approximation cannot be used uniformly on an unbounded horn. Area measurement, surface contact, deposition and filling must be specified separately.

This is the initial **worked educational case**, not independent evidence validating the entire proposed diagnostic framework. Its existing analytic claim register, provenance and review limitations remain under its own public project owner.

## 3. Repeatable case procedure

Every subsequent case should be investigated in the native language of its domain before it is mapped into a common explanatory representation.

1. **State the apparent contradiction.** Preserve the strongest recognizable conventional formulation and cite its source. Distinguish historical versions and modern textbook variants.
2. **Construct the object and assumptions.** Specify domains, state spaces, measures, axioms, reference frames, physical or economic constraints, and the relevant interpretation.
3. **Derive the native result.** Supply an analytic argument, counterexample, explicit finite construction, executable witness, or a sourced theorem with its hypotheses. Record which type of evidence is available.
4. **Identify the transformations.** Separate sampling, measurement, aggregation, reindexing, approximation, limiting, reassembly, state evolution and logical inference rather than treating them as interchangeable.
5. **Audit the expected invariants.** State exactly which quantities or properties were assumed to survive and whether the assumptions justify this.
6. **Locate the boundary.** Identify information or assumptions lost, introduced or altered across the relevant operation. Where possible, exhibit the failing implication, noncommuting operations, incompatible constraints or explicit counterexample.
7. **Test and generalize carefully.** Try nearby cases, changed assumptions, controls where the purported invariant does hold, and alternatives to the proposed diagnosis. If the method fails, record that failure.
8. **Classify the outcome.** Distinguish a consistent counterintuitive result, representational ambiguity, invalid inference, inconsistent specification, genuine impossibility result, model–world mismatch, or an unresolved case. More than one category may be appropriate.
9. **Release a bounded note.** Include source and wording provenance, claim status, evidence and counterevidence, assumptions, limitations, correction path, version and release review. Distinguish inherited mathematics from the lab's explanatory contribution.

A useful common prompt is: What is the object? What is observed or measured? What operation takes place? Which property is expected to survive? Under what hypotheses is that expectation justified? What evidence shows preservation or failure?

## 4. Research questions and proposed diagnostic taxonomy

The following labels are provisional, not exhaustive, disjoint or validated:

| ID | Candidate diagnostic | Question to ask |
| --- | --- | --- |
| D01 | Measurement incompatibility | Are different measures, dimensions, units or observables being conflated? |
| D02 | Noncommuting transformations | Does changing the order of two specified operations change the result? |
| D03 | Limit or approximation failure | Do convergence, continuity, uniformity or interchange assumptions actually hold? |
| D04 | Information loss through aggregation | Which distinctions or dependencies are erased by a projection or partition? |
| D05 | Underspecified operation or protocol | Are multiple admissible constructions being given one name? |
| D06 | Internal vs. external representation | Is an object or witness available inside the relevant model or only from outside it? |
| D07 | Self-reference or semantic closure | Are truth, membership, evaluation and metalanguage being used consistently? |
| D08 | Incompatible construction or decision requirements | Can the declared constraints all be satisfied? |
| D09 | Model–world or agency boundary | Is a conclusion being transported beyond the model's empirical or operational assumptions? |
| D10 | Nonlocal dependencies and equilibrium | Do interactions or feedback alter the consequences of a locally favorable change? |

Case 00 illustrates D01, D03 and D05. Other case mappings in the [candidate inventory](cases.md) are starting questions only; they are not adjudicated findings.

The central research hypothesis is that explicitly recording state, observation, transformation, assumptions and intended invariant will make important sources of apparent contradiction easier to identify and compare. An alternative hypothesis is that this adds little beyond domain-native explanations, or that the proposed vocabulary conceals rather than clarifies relevant distinctions. Both outcomes are admissible.

## 5. Proposed execution sequence

The [candidate inventory](cases.md) contains 52 proposed subjects in six families, in addition to Case 00. There is no claim that they exhaust paradoxes or even that every subject is literally a paradox. Theorems, constructions and counterexamples are included as calibration instruments.

**Stage A — establish the reference suite:** Ross–Littlewood; Zeno's dichotomy, Achilles and arrow; Koch snowflake; Schwarz lantern; Thomson's lamp; Hilbert's Hotel. Compare limits, observables, recurrence, cardinality and execution semantics against Case 00.

**Stage B — stress mathematical foundations:** Banach–Tarski, Vitali, Cantor, Peano, Bertrand and Borel–Kolmogorov; then Russell, Skolem, Curry, halting and incompleteness. Work through the actual hypotheses; treat impossibility and inconsistency results as controls, not things that must disappear.

**Stage C — widen to information and natural systems:** aggregation, conditioning, reference-frame, entropy and model-validity cases. Require domain-native verification and separate empirical from mathematical conclusions.

**Stage D — consequential systems:** collective choice, network equilibria, allocation and institutional examples. Distinguish model-specific deductions from claims about actual institutions or policy outcomes; apply appropriate specialist review when required.

The order is proposed for methodological reasons, not a fixed deadline, resource commitment or publication schedule. Each case remains subject to its own review and release authorization. Independent readers may suggest better cases, counterexamples or sequencing.

## 6. Proposed next case: Ross–Littlewood

A concrete formulation inserts ten successively numbered balls and removes the smallest remaining ball at each step. After stage n the set is {n+1,...,10n}. Its size is 9n, yet every fixed positive integer is eventually absent. Pointwise convergence of membership indicators gives the empty set, whereas the finite-stage cardinalities grow without bound.

The next note should rigorously specify the initial state, update order, topology or convergence notion, time indexing if used, and the observable (cardinality). It should show explicitly why taking cardinality need not commute with the pointwise limit. Alternative removal protocols can serve as comparisons. No conclusion about what a physical container does at a finite-time accumulation point follows solely from this abstract definition.

This is a proposed next investigation with a short motivating example, not a completed released case.

## 7. Calibration and falsification

For each completed case, preserve the conventional explanation alongside the proposed boundary-first account. Prefer published domain references and independent checks. Compare the accounts on mathematical correctness, specificity of the failing assumption, adequacy of the witness, usefulness of the explanation, explicit scope, and treatment of negative evidence.

Include positive controls where an expected invariant does survive, such as absolutely convergent series under rearrangement, legitimate finite additive decompositions, or appropriately conditioned observations. Include negative controls where an impossibility theorem or contradiction is real, such as unrestricted comprehension in Russell's paradox. An account which classifies every example as an apparent paradox has failed to distinguish the outcomes.

A public case record should report pass, fail, unresolved or not tested for each relevant criterion; a failed or ambiguous diagnosis is retained and may motivate a revised taxonomy. Seek independent native-domain review before making stronger validation claims. No aggregate numerical score, certification, automated proof capability, or demonstrated cross-domain equivalence is claimed at this stage.

## 8. Public release boundary

Only the program plan and the existing worked note are presently published. The inventory is a proposed research agenda; it is neither a completed corpus nor authorization to publish future technical content, code or confidential machinery.

Follow the lab's [publication policy](../../PUBLICATION_POLICY.md) and [licensing policy](../../LICENSING.md). Cite inherited work in each eventual case, and do not infer novelty from a new explanation. Submit corrections or competing accounts through [public issues](https://github.com/codexsmith/boundary-first-labs-public/issues). See [claim and status register](claims.md), [provenance](provenance.md), and [release manifest](release.yaml).
