# GCL-COGNITION-001 • local calculus 0.1

## Syntax and contract

A program is a finite acyclic set of named rules. Each rule has an ordered premise list, a total decidable verifier and a claim label. A label includes its subject through the contract scope. Parallel composition of disjoint graphs takes their union. Sequential composition adds ordered edges from designated outputs to named inputs of the next graph. Reject missing premises, identifier conflicts and cycles. Parallel here permits either serial order or concurrent execution. It does not assert independent errors or simultaneous progress. The host supplies a common attempt ceiling B and an allowlist A mapping each principal to rule names. Restriction intersects each allowlist with a requested subset and takes the minimum ceiling before instantiation. No mid-run policy migration is defined.

State is a contract identifier and an ordered SQLite log. The identifier binds the version, graph, reference values, grants, budget, scope and custom verifier names and source text. For custom rules the trusted host must change scope whenever verifier semantics change. The source-v2 reader requires inspectable Python function definitions. Source text alone cannot identify closure state or helper dependencies. A fresh database is required for a new contract. Use JSON trees with string object keys, finite numbers and stable Python JSON encoding. Receipt IDs are nonempty strings local to the run. @host is reserved.

## Transition relation

Write T[r]=(a,k,P) for a ticket with actor a, rule k, ordered parent receipts P. R[r] is a single returned witness. W is the set of withdrawn tickets. Initially all are empty. Define Live by induction in return order.

    r ∈ Live iff r ∈ dom R and r ∉ W
                 and every p in T[r].P is live
                 and V_k(R[r], R[P]) = true.

Default V compares stable JSON encodings against the reference. Custom V receives decoded value and ordered parent values. Only the boolean True admits. Trusted predicates must terminate and handle every allowed input. Failed evidence remains recorded. A rule is open iff no live receipt proves it. Completion means no open rules. It is a snapshot, revocable by subsequent withdrawal.

* Start(r,a,k,P) requires fresh r, k ∈ A(a), |T| < B and live P with exactly the prescribed sequence of labels. Append T[r]. Charge once even if a crash follows.
* Return(r,a,w) requires an outstanding ticket owned by a, unwithdrawn with live parents. Append R[r]=w. Derive eligibility by Live, never by worker declaration.
* Withdraw(r) requires host and known ticket. Add r to W. Never refund. Re-evaluate descendants. An alternate receipt can support a new derivation only through explicit edges.
* Exact repeats of recorded events are inert even after withdrawal. Conflicting reuse fails. Rejected transitions leave the log unchanged. Ordinary read returns a snapshot. An unfinished ticket with a dead parent is stale. A lost worker may be replaced by withdrawing and reserving anew.
* Restart opens the same contract and folds committed events. Uncommitted transactions are outside the trace. Resume uses pending and missing sets. A pending ticket is not evidence of whether an external call ran. Reconcile uncertain calls externally before repeating them.

## Invariants and limits

Induction on log length gives |T| ≤ B because only a guarded fresh start increases it. Each new ticket has a permitted label and all dependencies have earlier returns. Thus return order is topological. Induction along that order establishes the live-support condition and exclusion of all descendants of withdrawn receipts. With deterministic verifiers and fixed inputs the same committed prefix gives the same view. These are paper arguments, not machine-checked proofs.

Two fresh enabled starts with distinct IDs and two free slots commute up to log order. With one remaining slot their order can decide which succeeds. Thus unrestricted parallel composition does not preserve local feasibility. Within a trusted host BEGIN IMMEDIATE serializes decisions. An actor string is a host assertion, not authentication. The budget counts ticket starts only. It bounds neither CPU nor money nor repeated external use of one ticket. No sandbox, distributed fencing, log tamper protection, confidentiality enforcement or external effect protocol is supplied. Full replay costs linear work in the log plus edges and verifier costs per read, hence potentially quadratic total work. No production scaling claim.
