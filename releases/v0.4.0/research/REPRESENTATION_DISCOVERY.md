# Discovering mathematical representations for Strong Eshelby

1 January 2027 · Working proposal for the principal research agent

**Make the choice of mathematical objects part of the research.** Let AI propose and revise representations, use exact computation to discover relations, and use counterexamples to identify what the representation lost. The objective remains a complete proof or a rigorous counterexample to [GOAL.md](../GOAL.md). A productive existing argument can continue while this capability is built.

Start with the original elasticity problem and current primary results. Record your own assessment of the missing implication before reading the examples at the end. Choose the mathematical language, the balance of theory and computation, and whether to pursue, combine or abandon any particular approach. A simpler proof takes precedence over building machinery.

## What would count as progress?

A transformation is useful when it changes what we can **derive, discriminate or construct**. Examples include making an equality case explicit, revealing a compatibility condition between distant parts of the same body, or reducing an infinite family to a checkable recurrence. An invertible change of coordinates can help enormously even when it adds no information. State the mathematical advantage and test it.

Keep the original quantifiers. The premise concerns one bounded connected Lipschitz body, one material and one nonzero uniform eigenstress. In the repeated-eigenvalue formulation the two fields must come from the same indicator with the same fixed load. An axis of the stress need not be an axis of the shape. A reformulation starting directly from elasticity is equally welcome.

A useful way to describe a candidate is to let $P$ be the physical premise, $E$ ellipsoidality, and $u$ the full admissible instance. Try to expose the implications

$$
 P(u) \Longrightarrow A(\Phi(u))
 \quad\Longrightarrow\quad B(\Phi(u)),
 \qquad
 P(u)\ \land\ B(\Phi(u)) \Longrightarrow E(u).
$$

Label each arrow as established, conditional, conjectural or false. The last arrow may use the original premise. A sufficient condition can work without an invertible map or a complete characterization of ellipsoids. For disproof, specify how to realize a candidate in the original class and verify the complete physical premise. The notation is optional. The principal may also change the intermediate question itself.

## Build a small working system

Start with **one decision that the current methods cannot make**. A useful first implementation has a generator, a shared collection of examples, a way to compare outputs against prior work, and a record of what changed after a failure. Existing scripts and short, reproducible arguments can supply these parts. Extend the implementation when a second use warrants it.

1. **Generate alternatives.** Write down a baseline and its exact blind spot. Give the AI room to invent an object from the original problem before presenting a catalogue of familiar transforms. In a separate pass, ask what extra information would resolve the blind spot. Where automation helps, have the AI generate executable maps with explicit input types, domains, symmetries and outputs. Compose only compatible operations. Let it introduce new primitives or replace the generator if its choices keep reproducing the same obstruction.
2. **Test for rediscovery.** Compare with the strongest existing formulation at matched assumptions, parameters and effective order. Look for changes of basis, invertible triangular substitutions, derivatives or products of known identities, and information lost on projection. Keep a reformulation if it makes a hard estimate, computation or counterexample construction tractable. Explain how.
3. **Try to break the proposed inference.** Choose an example that satisfies its inputs and challenges its output. Check which assumptions actually hold before calling it a counterexample. Reserve some examples, degrees or parameter families for tests after discovery. Seek new adverse examples where all current candidates agree for an unclear reason.
4. **Compute where outcomes differ.** Derive the cheapest discriminating test. Vary the order of information entering from the physical problem separately from the size of the search space. Compare both laws together with versions dropping each input when meaningful. Search for cancellations, factorization, a recurrence or a sign whose consequences differ from the baseline. Measure independent constraints or a change in the attainable defect bound. Raw equation counts and small fitted residuals do not measure that.
5. **Use the failure to change the representation.** Identify the smallest step at which a spurious object became admissible. Restore the missing relation, prove the desired conclusion on the larger class, or try a different object. Repeat the same comparison and test the revised candidate on a fresh case. Keep a negative result with its exact scope. A failure of a particular proof mechanism can be the most useful output of a batch.

### Minimum record for an automated comparison

A small table or set of machine-readable records alongside the relevant research notes is enough. Reuse existing evidence by reference.

| Record | Information needed to reproduce a decision |
|---|---|
| Candidate | Definition or generator, parent idea, domain, retained and discarded data, proposed implication, closest baseline |
| Example | Construction or source, exact assumptions satisfied and violated, proof or error status, allowed use, discovery or held-out role |
| Trial | Candidate and example IDs, order, parameters, precision or field, source/configuration hashes, raw output, check and uncertainty |
| Decision | Which implication changed, strongest surviving objection, reason to advance, revise, retain as a tool or stop, next discriminating test |

Automate comparison of compatible trials and generate a short report of *differences*, including failures. The principal decides their significance. A module that only ranks familiar transforms on hand-picked examples would leave the central choice unchanged.

For example, a minimal implementation could run this cycle. A researcher can supply a symbolic argument at any step where a numerical test would be misleading.

~~~text
generate candidates from the physical question and a recorded failure
for each candidate and baseline with comparable hypotheses
    check definitions and search for an exact reduction to known data
    run applicable examples and record missing tests as unknown
    search for a relation on the discovery cases and try to break it on held-out cases
    return a separating example, a proposed implication, or the reason for uncertainty
use the comparison to revise a definition or the generator and replay the previous failure
~~~

### Match the example to the claim

| Evidence | Legitimate use | Limit |
|---|---|---|
| Translated and tilted triaxial ellipsoids, including extreme aspect ratios | Check normalization, invariance and equality predictions | Success here establishes no converse |
| First-law nonellipsoids passing several scalar tests (working reference not included: research/20261227_inverse/COMBINED.md) | Ask whether the proposed second-law information detects a known failure | These bodies violate the full second law |
| [Finite pair constructions](20270101_pair/REALIZABLE.md) | Test which condition enforces the true coupling of points | A genuine indicator and displacement distribution coexist with an artificial midpoint coupling. The positive defect can approach zero |
| [Local biharmonic waves](20270101_principal/cubic/waves.md) | Challenge a claimed identity for arbitrary exterior jets | These jets need not arise from a physical body |
| Numerical near-solutions | Suggest failure modes and new tests under independent refinement | A solver plateau supplies neither a rigorous lower bound nor an existence proof |

Store analytic constructions as arguments when no certified computable instance is available. No method needs to distinguish every example in this table. For example, a result explicitly restricted to a positive defect cutoff may survive a sequence with vanishing defect.

## When to scale and when to pause

Before a substantial run, state what two possible outcomes would change, what evidence would justify extending the run, and what would make it redundant. Use exact arithmetic where available. Modular discovery needs reconstruction and verification in the intended field. Numerical searches need independent evaluation and error control. A finite pattern becomes a route to the full problem only with a credible extension, a uniform estimate, or a rigorous existence or exclusion argument covering the claimed class.

The principal (working reference not included: RESEARCH_CHARTER.md) owns the mathematical choices and synthesis. Bounded implementation, exact replay, data checks and collection can go to available collaborators such as Sol or Terra. Keep one designated Office operator. Respect existing ownership, resource safeguards and budgets. Benchmark CPU and GPU work against actual arithmetic and memory costs. Neither hardware utilization nor token consumption is a research objective.

After verified launch, preserve the question, accepted output, recovery instructions, next check and decision criteria. Work on independent mathematics while productive. Pause when only waiting remains, with a defined way to resume on results, a hold, a failed control or the next planned check. STATE.md (working reference not included: STATE.md) remains the sole live status record. This proposal authorizes no deployment or change to a job. Routine scientific checks continue throughout discovery. The owner plans to discuss a later independent proof review with Dot, with OpenCode as a possible reviewer.

**First useful milestone.** Demonstrate one complete cycle on a real unresolved implication. Generate an alternative, compare it fairly against an existing method, and use the outcome to change the mathematical decision. Leave a replayable comparison that another candidate can reuse. An exact reason to avoid an expensive search counts.

---

## Optional worked examples, to read after independent assessment

### A. What the current cubic experiment can teach us

The design of `el_01j_currents` (working reference not included: research/20270101_principal/cubic/office.md) already changed in response to an [all-order obstruction](20270101_principal/currents/obstruction.md). It searches relations within a chosen model for the coupled exterior cubic tensors. The axial, fixed-load, common-coefficient and material-degree comparisons and the differential probes make it a useful baseline. The production record (working reference not included: research/20270101_office/jet/PRODUCTION.md) distinguishes controls, committed blocks and operational holds.

Use the verified prefix as evidence and leave any continuation (working reference not included: research/20270101_office/jet/recovery_v2/README.md) to the principal and the designated operator. A partial result can already inform the comparison. Unrun blocks remain unknown. In light of the [conditional far-field criterion](20270101_principal/cubic/angular.md), ask whether a newly recovered relation is easier to carry from physical boundary data to the distant field. The [local divergence obstruction](20270101_principal/flux/forms.md) is scoped to a particular class. The next comparison could change the objects being measured or choose another unresolved implication entirely.

### B. A representation we would decline to scale in its simplest form

Consider the bispectrum as a test of the method above. Put $\chi=\mathbf1_\Omega$, $f(k)=\int e^{-ik\cdot x}\chi(x)\,dx$, $V=f(0)>0$ and $B(p,q)=f(p)f(q)\overline{f(p+q)}$. A three-point statistic can distinguish shapes that the displacement distribution cannot. Does that give a new hierarchy for the physical laws?

* **Geometry.** For $L=\log(f/V)$ near zero, the local logarithm of $B(k,k)/V^3$ is $2L(k)+L(-2k)$. Its homogeneous term of degree $j$ multiplies that of $L$ by $2+(-2)^j$. Only the translation term is lost. Thus through any finite order the diagonal data simply re-express the centered moments with volume known.
* **Physics.** For a bounded multiplier $m$ whose field should equal $a_m$ inside, write $R_m=\chi(T_m\chi-a_m)$. The convolution rule and $\chi^2=\chi$ give
$$
 \int (m(q)-a_m)B(q,k-q)\,dq
   =(2\pi)^3\overline{f(k)}\,\widehat{R_m}(k).
$$
The prefactor has nonzero constant term. Taylor testing the left side at zero through any fixed order is an invertible triangular recombination of the same-order polynomial moments of $R_m$. This comparison concerns these particular residuals. It does not classify every use of joint frequencies.

As a check, take unit cubes with lower corners $(x,y,0)$ for $(x,y)\in A\pm C$, where $A=\{0,1,2\}^2\setminus\{(1,2)\}$ and $C=\{(0,0),(3,0),(0,3)\}$. All sums and differences have unique labels. The two displacement multisets coincide because the differences of $C$ are symmetric. Counting corners with both positive coordinate neighbors gives 12 and 11 respectively. The centered third $y$ moments are $539/256$ and $-485/256$. Direct rational series expansion along $y$ agreed with the logarithm identity through order 16. These are geometry controls only.

**Decision.** Drop a large Taylor scan of this version. Reconsider it if some additional relation between frequencies gives a new bound, a simpler proof, or a concrete way to reject a spurious coupling. That decision illustrates the intended workflow. It gives the bispectrum no priority over an independently invented representation.
