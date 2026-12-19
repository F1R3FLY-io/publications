# The Proof Is the Protocol

*On agreeing without a boss, how a proof that an agreement is sound can be made to hand over the program that does the agreeing, and why the program it hands over has to be a race.*

---

## Two artefacts

A committee meets by post. Some members are slow. Some letters are lost. One or two members may be lying, and nobody knows which. The committee still has to decide things, and once it has decided, it must never turn out to have decided two different things.

That is the consensus problem, and every blockchain, every replicated database and every flight computer with three redundant processors solves some version of it.

The algorithms that solve it are famous for being hard to get right. Lamport's Paxos was published, misunderstood, republished as "Paxos Made Simple," and is still misimplemented. The usual practice is to produce two artefacts. One is a proof, on paper or in a proof assistant, about an idealised description of the algorithm. The other is the code that runs. They are written by different hands, often years apart, and the only thing connecting them is the belief of the engineers that one describes the other.

At F1R3FLY we want shards to be free to choose the consensus mechanism that suits their domain. That freedom is dangerous if every choice brings a new pair of artefacts held together by belief. So the question i have been working on is whether the two can be made one. Can the proof of correctness be the thing from which the running protocol is derived?

## Coalitions without counting

The starting point is the work of Murdoch Gabbay and his collaborators.

Most descriptions of consensus count. A decision needs more than half the votes, or more than two thirds. Gabbay's observation is that the counting is incidental. What matters is which groups of participants are entitled to act together. Call such a group a coalition. He asks only that if two groups are each entitled to act, then so is their union. He does not ask that their overlap be entitled to act, and that omission is the whole point. Two majorities of a committee overlap, but the overlap is generally not a majority. A structure of this kind is called a semitopology, and it covers majorities, weighted stake, "two from each department," and arrangements in which every participant has its own idea of whom it trusts.

On top of this he builds a logic. Its characteristic statement has the form

*there is a coalition, every member of which says φ.*

Its dual says that every coalition contains somebody who says φ. The logic has three truth values, true, false, and a middle one for the participant who has crashed or will not give a straight answer. With these ingredients he and Luca Zanolini have written Paxos down as a short list of axioms, and he has done the same for Bracha's broadcast protocol.

It is a beautiful specification language. A specification is not yet a program.

## Ben's nudge

In the spring of 2026 Ben Goertzel suggested we take Gabbay's coalition logic more seriously as part of the pluggable consensus vision at F1R3FLY. By April i had a proposal on the table, in the form of a research note, ["From Coalition Logic to Rho Calculus"](https://github.com/F1R3FLY-io/publications/blob/main/consensus-types/consensus-types.pdf).

The proposal rests on an idea that logicians call the Curry-Howard correspondence. In certain well-behaved logics a proof is a program. A proof of "A and B" is a pair, a proof of A alongside a proof of B. A proof of "if A then B" is a function that turns proofs of A into proofs of B. Checking the proof and type-checking the program are the same act. The program is called a witness for the statement, and when the correspondence holds you can write the proof and take delivery of the program.

For forty years the programs on offer have been functions, terms of the lambda calculus. Functions are the wrong shape for a committee meeting by post. So the proposal was to use the rho calculus, which i introduced with Matthias Radestock in 2005, and in which a program does nothing but send and receive messages on named channels. The slogan is short. Rho terms are witnesses for coalition logic formulae. A proof that a consensus algorithm is correct, carried out in the right proof system, derives a rho term. The rho term compiles to Rust and plugs into the node. And the house rule follows: we only accept consensus mechanisms that arrive with a proof certificate.

The April note was a sketch. It said what the proof system would have to look like and did not supply one.

## The join

Before saying what has changed, here is the one construction on which everything hangs.

What would a witness for "there is a coalition, every member of which says φ" have to be? Two things. It must name the coalition. And for each member it must hold that member's evidence. Logicians call this a dependent pair: a choice, together with a family of things that depend on the choice.

The rho calculus has an instruction that builds exactly this object. It is called a join, and it waits on several channels at once:

`for( y1 <- x1 & y2 <- x2 & y3 <- x3 ){ k!( pack( Q, y1, y2, y3 ) ) }`

Read it as follows. Listen on the reply channels of three participants. Do nothing until all three have answered. Then, in one step, take the three answers, pack them up with the name of the coalition Q, and send the package onward.

Nothing in that step is partial. The join either fires with everything or does not fire. So the package it emits is a witness of the coalition statement by construction, and the rule of the logic that introduces a coalition is the rule of the language that introduces a join. The synchronisation a quorum requires is not something the proof talks about from a distance. It is the computational content of the proof.

## What the new draft adds

Over the past weeks i have taken the proposal considerably farther, in collaboration with ChatGPT Astra. The result is a draft, ["Proof-Carrying Consensus for F1R3FLY"](https://github.com/F1R3FLY-io/publications/blob/main/consensus-types/F1R3FLY_Proof_Carrying_Consensus_Proposal.pdf), and it is the first version in which the core construction is written out. Five things in it are worth describing.

**A proof system.** The April note asked for one. The draft gives one, and the trick that makes it manageable is to stop treating three truth values as three separate worlds. Ask two yes-or-no questions of every statement: is it at least not false, and is it definitely true? The second implies the first, and never the other way round. Every rule of the three-valued logic then becomes a pair of ordinary rules, and the place where carelessness would creep in, promoting "not false" to "true," is a single rule that the system does not have.

**Evidence is not truth.** In April i guessed that the three truth values would line up with three states of a process: running, blocked, dead. That guess was wrong, and the draft says so. A blocked process may be about to succeed. A dishonest process may run to completion while asserting something false. A timeout tells you nothing about what is true of the participant who failed to answer. So the witness does not carry truth. It carries evidence: a signed vote, a fact written durably to disk, a check that has been carried out. The coalition statement is interpreted as a type of such evidence, and not every true statement has evidence that can be collected.

**Overlap is not enough.** Take five participants and let any three form a coalition. Two coalitions must share at least one member. Now suppose that one shared member is the liar. He tells the first coalition one thing and the second another, and the committee has decided twice. The textbook remedy is a larger quorum, and the draft makes the reason a rule of the proof system: what is required is an overlap that survives the removal of every permitted set of liars. The proof never finds out who the honest member of the overlap is. That part of the argument is ghost evidence. It constrains what the program may do and is erased before the program runs. The proof term has two kinds of parts, the parts that execute and the parts that only vouch.

**Safety and progress are different theorems.** A join that is correctly typed can wait for ever. The draft keeps the promise that nothing bad happens, which holds on every execution, strictly apart from the promise that something good eventually happens, which holds only under named assumptions about the network and the scheduler. It does not pretend that a typing derivation is a liveness proof.

**The missing implication.** This is the one i most want readers to take away. A proof that a specification implies agreement tells you nothing about whether a given program meets the specification. A correct theorem could be stapled to unrelated code. So the certificate we ask for is itself a pair: the program, together with a proof that this program, in this declared environment, realises each axiom the argument used. And at the door of the shard there is a second check, which binds the certificate to the exact executable, the exact configuration and the exact membership. A signature on a package tells you who wrote it. It does not tell you that it is right.

The draft then carries the construction through two examples. Single-decree Paxos, under crash faults, is taken from its quorum conditions through the join-built certificates for the promise and accept phases to a proof of agreement. Bracha's broadcast shows the dual modality at work, where f+1 messages are enough because that many participants meet every quorum. There is also a small sanity check that anyone can run. A model of Paxos with three acceptors, two ballots and two values has 3,776 reachable states, and in none of them do conflicting decisions appear. Remove the rule that makes a proposer adopt the highest value previously reported, and a conflict turns up after 4,527 states. A method that cannot fail a broken protocol is not checking anything, so it matters that this one does.

## The witness is a race

Now look closely at the join, because there is something in it that the lambda calculus cannot give you.

The join above names its coalition in advance. In practice that is a poor design. If one of the three named participants has crashed, the join waits for ever, even though some other coalition is ready and willing. So the realistic witness is a collector. It listens to everybody, keeps what it hears, and fires as soon as the participants it has heard from include a coalition entitled to act.

Which coalition is that? The proof does not say. It cannot say. It depends on which messages arrive first, and that is settled by the world and not by the program. The statement being witnessed is "there is a coalition." The witness is a process that leaves the choice of coalition open until a race among the participants has been run.

This is the position i have been espousing for some time, and here it is in an engineering setting where a good deal of money and safety rides on it.

A proof term in Lean, or in any assistant built on the lambda calculus, is a function. Evaluate it in whatever order you like and you arrive at the same value. That property is prized, and rightly. It also means that such a term has no branching structure of its own. It can state that a race has a certain outcome. It can prove theorems about a mathematical model of a race, and Gabbay's group has done exactly that, formalising correctness proofs for these protocols in Lean 4. Those formalisations are valuable and our draft leans on them. But the Lean term is not the thing that runs on the validator, and between the model it reasons about and the machine that races there is a gap which the proof assistant has no means to inspect. The "missing implication" above is that gap, given a name and an obligation.

A language model is in the same position for a different reason. It is trained on finished runs. A transcript of a race records who won. It does not contain the race.

Neither a language model nor a Lean proof term can be a witness for branching behaviour. A rho term can, because a rho term can be a race. Consensus is as clean an example as i know of why that matters: the object you need to certify is one whose whole job is to be correct however the race comes out.

i should meet the obvious objection. The draft itself proposes to check its certificates with a conventional proof kernel. That is no embarrassment. The kernel checks. The witness runs. What the kernel cannot do is be the witness, and what this construction adds is that the thing which runs is a projection of the thing which was checked, with a stated obligation covering everything in between.

## Agents

So far i have talked about validators. The application nobody has quite said aloud is the coordination of agentic AI.

A group of agents working on a complex task faces the committee's problem in a harsher form. Which of them must concur before a change is merged, a payment released, a conclusion reported? What happens when one of them is confidently wrong? Today the answer is usually whatever the orchestration script happens to do, and nobody has proved anything about it.

Deriving consensus on complex tasks is not easy. It becomes a great deal easier if consensus algorithms can be synthesised to order. Write down the coalitions that matter for the task at hand: the two reviewers and the test runner, any three of the five planners, the agent holding the budget together with one human. State what agreement means. Prove it. Take delivery of the coordination protocol, together with a certificate that says what it guarantees and under which assumptions.

Because Gabbay's coalitions were never tied to counting, the same machinery covers arrangements no off-the-shelf protocol was designed for. A domain-specific consensus algorithm stops being a research project and becomes something you derive.

## Searching the space

There is a second consequence of having the construction explicit.

Once protocols are terms derived from proofs, the space of protocols is a space you can search. Machine learning and evolutionary methods can propose candidates: variations on a quorum structure, a different phase discipline, a new way of collecting evidence. Ordinarily that would be reckless, since a mutated consensus algorithm is the last thing you want near production. Here the checker stands between the search and the shard. A candidate that arrives without a valid certificate is rejected, whoever or whatever proposed it. The draft is blunt on the point. A heuristic or an AI may generate derivations, and it may not certify its own.

So we can look for new forms of coordination without giving up correctness. And we do not give up explanation either, since whatever the search finds arrives with the proof of why it works. The trusted part is small and fixed. The inventive part can be as wild as you please.

## What is shown and what is not

The draft is a proposal. It has to be read as one.

The two-question treatment of three truth values is argued mathematically, and so are the conditions on overlapping coalitions. The join rule has a preservation argument for a restricted fragment of the language. Agreement for single-decree Paxos is proved at the level of abstract transitions under stated assumptions, and the bounded check agrees with it. Bracha's consistency is argued in the same manner.

None of this has yet been mechanised. The theorem that a derived program realises its specification is stated as a target. The compiler to Rust, the refinement proof that connects the Rust to the rho, and the admission gate are designs. The April note hoped to use cyclic proofs for recursive services. Unrestricted, those are unsound, and the draft puts them aside until the right discipline is found. Membership is fixed. Nothing in the draft licenses a production consensus plugin, and it says so before its table of contents.

The claim about witnesses is not a theorem of the draft either. The draft is an example of it, and a pointed one. The separation result belongs to another line of work.

There is also a way the title of this piece overstates. The proof is not quite the protocol. The proof has ghost parts that never run, and the protocol has obligations to its environment that no proof discharges. What the construction gives is that the protocol is the executable part of the proof, with every remaining gap written down as something to be checked.

## Next

Mike Stay has agreed to champion this line of work, and he is currently applying it to Casanova. That is the right first stress. The worked examples in the draft were chosen because they are well understood. Casanova was not designed with this framework in view, and it is the mechanism we expect to suit high-speed trading.

With a draft of the core construction in hand we can also test it against Cordial Miners and Avalanche. Each presses on a different part. In Cordial Miners the votes are not separate messages. They are read off the shape of a shared graph of blocks, so the evidence a join collects has to be found in that structure. Avalanche reaches its decisions by repeated random sampling, and its guarantee is a probability. That will tell us whether the crisp certificate described here and the graded reading of the same logic, which i set out in "Quorum as a Where-Clause," are really two halves of one thing.

If the construction survives those three it has earned its mechanisation. If it does not, we will know where it broke, which is the other reason to write the construction down.

---

*The technical material is in the consensus-types directory of the F1R3FLY publications repository: the April 2026 note "From Coalition Logic to Rho Calculus," the August 2026 note "Quorum as a Where-Clause," and the December 2026 draft "Proof-Carrying Consensus for F1R3FLY," developed in collaboration with ChatGPT Astra. The argument about witnesses of branching behaviour is made at length in "Inhabiting Choice."*
