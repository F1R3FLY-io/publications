# The Price of Agreement

*On why one liar costs a committee three seats, why the oldest lie can be told in plain sight and the second oldest cannot, why a sign drags a self in behind it, and what a band of early humans and a swarm of AI agents both have to learn that no logic will hand them.*

---

## One voice

A monkey screams the call that means snake. Every animal in earshot leaves the ground.

Notice how little it took. One voice moved the whole troop. Nobody asked who was calling, nobody waited for a second opinion, and nobody checked for a snake. For a very long time that was the right design. A snake seen by one animal is a snake, and a troop that holds a vote before climbing gets eaten during the vote.

Now suppose the caller is hungry, the others are standing on the fruit, and there is no snake.

This post is about what a group has to build once that can happen. My claim is that the list of things it has to build is short, that it can be written down exactly, and that it came to me from an unexpected direction: from asking which parts of a computer protocol could be produced automatically, and which could not.

## A committee that meets by post

The protocols in question solve what engineers call the consensus problem. A committee meets by post. It has to decide things, and once it has decided it must never turn out to have decided two different things. Every blockchain and every replicated database runs some version of this.

Two things go wrong with such committees, and they are different in kind.

Some members may work against the decision. They may lie, and worse, they may tell one colleague one thing and another colleague something else. Call the largest number of these we are prepared to tolerate *f*.

Other members are loyal and simply out of reach. Their letters have not arrived. Nobody can tell whether they are slow, lost or gone. Call the number of these *u*.

Suppose a decision needs some fixed number of members to concur. That number is called a quorum, and it is pulled in two directions. It must be large enough that any two groups able to decide have more than *f* members in common, so that at least one honest member is in both and would never have signed two different things. And it must be small enough that some group can still decide when the unfaithful stay silent and the absent stay absent.

Both pulls can be satisfied exactly when the committee has at least 3*f* + 2*u* + 1 members.

Read that as a price list. Every member who might lie costs three seats. Every member who might be missing costs two. And you need one more.

A committee of four can carry one liar if everybody is in reach, with a quorum of three. Allow one loyal member to be out of reach as well and you need six, with a quorum of four.

There is a detail in the arithmetic that matters later. The constraint is on proportions and not on head count. A bigger group with the same share of unreliable and unreachable members is no better off. What helps is lowering the share of absentees at the moment of decision. In other words, what helps is getting everybody in one place.

## What the machine could not make

For some time my colleagues and i have been working on a way to generate logics. You supply a model of computation and a notion of collection, and the procedure hands back a logic for reasoning about programs in that model. We call the programme OSLF, for Operational Semantics in Logical Form.

This year a separate line of work at F1R3FLY produced a logic for consensus in which the proof that a protocol is correct yields the protocol itself. That logic was written by hand, under pressure, and repaired more than once. So the natural test was to ask how much of it the generating procedure would have given us for nothing.

The answer was most of it. The connectives came out. So did the statements of the form "there is a group, every member of which says so," the programs that witness those statements, and the evidence they carry.

Four things did not come out.

1. **Who counts.** Which groups are enough to decide, how much two such groups must overlap, and how many members can be missing before nothing can be decided.
2. **Who is speaking.** Nobody can speak as somebody else.
3. **Whether a speaker is consistent.** What an honest member says now agrees with what that member said before.
4. **How long to wait.** What is sent eventually arrives, and there is a bound within which a decision is needed.

No model of computation contains these. They are facts about a particular world, and a reasoner about agreement has to get them from that world. The third item is subtler than it looks, and i come back to it below.

Every item on the list is about messages: who sent one, whether it squares with the sender's earlier ones, whether enough have come in, and how long to wait for the rest. That is what sent me back to the monkey.

## Four ways to live in a group

The two numbers *f* and *u* divide social life into four regions.

**Aligned and together.** Nobody's interests diverge and everybody is in reach. Here a group can simply count. It needs no reputations, because there is nothing to remember about anyone. This is an idealisation, and it is where the snake call lives.

**Aligned and dispersed.** The honeybee swarm choosing a new home is the cleanest case in nature. The scouts are away from the swarm, and on this one decision the workers' interests coincide. Thomas Seeley and Kirk Visscher showed that the scouts do not wait for the dancers to agree. They sense a quorum at a candidate site, a build-up of some ten to fifteen scouts, and that starts the preparations to fly. The dance is a message about a place the follower has not seen. It is taken at face value, because nothing about the dancer has to be modelled.

**Divided and together.** A troop of monkeys lives in sight and earshot of one another and fights over rank, mates and food. This is where the false alarm is found.

**Divided and dispersed.** A handful of species split into parties that travel apart and recombine: chimpanzees and bonobos, spider monkeys, dolphins, elephants, spotted hyenas. Such a species has conflicts of interest and coalitions inside the group, and it pays the price of absence too. Ours is one of them.

The proposition i want to put forward is one sentence.

*Hominid cognition is what consensus costs when f and u are both positive.*

It says that the specialisations usually listed as distinctively human are the items on that short list, forced together only in the fourth region. i should say at once that the arithmetic is mathematics and the identification with primate social life is an analogy. i am not a primatologist. What i can offer is a hypothesis decomposed finely enough to be tested.

## The first lie

In *Finding Mind* i record an argument made to me in conversation by the late Michael Benedikt, who was an architect and not a linguist. His claim was that language originates in lying.

In his parable, Eve gives the snake call when there is no snake, and takes the fruit. Before that moment a call and the thing that set it off were welded together, and a listener could respond to the sound alone. After it, a listener who goes on responding to the sound alone gets robbed. The listener is forced to hold the call at arm's length and ask a question it never needed before: what would have to be true for this animal to be making this sound now? That question is the beginning of meaning. In the book i put it this way: semantics is the receiver's bill.

This is not only a parable. Brandon Wheeler found that tufted capuchin monkeys give predator calls over contested food, and that they do it more when they are subordinate and more when they stand to gain if the others bolt. The fork-tailed drongo, a bird, steals from other species by mimicking their alarm calls.

Here is how the committee arithmetic reads it. The snake call is a quorum of one. And a small proof shows that no quorum is both safe against disagreement and responsive to a single witness. With a quorum of one, two lone callers can commit the group to two different things. Any quorum that prevents this is at least two, and then one voice is no longer enough. The gap Eve steps into is in the arithmetic.

Wheeler's later studies report what the listeners do about it. When a call comes during competitive feeding, they flee less. They do not relax. They stay vigilant. i read that as two repairs made at once. The listener has raised its quorum above one, by waiting for corroboration. And it has acquired a third answer to go with yes and no, which is *not yet*. That reading is mine, and it has not been put to anyone who works with those animals.

## The second lie

There are two kinds of lie, and they need different conditions.

In the first, the liar tells everyone the same false thing. Eve's call is of this kind, and so is the capuchin's. It can be told in full view of the whole troop. All it needs is a conflict of interest and something only the liar could have seen.

In the second, the liar tells one audience one thing and another audience something else. Engineers call this equivocation, and it is the fault that consensus protocols are mainly built to survive. It cannot be done in full view. If every listener hears every utterance, the two stories collide in the air. It needs some of the audience to be elsewhere.

So the first lie arrives when *f* becomes positive, and the second becomes possible only when *u* does. That gives the proposition about mind a companion about language.

*A sign is what a signal becomes when f becomes positive. Testimony is what a sign becomes when u becomes positive.*

By a signal i mean a sound a listener can act on by counting, with no model of who made it. By a sign i mean one that makes the listener form a hypothesis about the sender. By testimony i mean a sign about something the listener cannot check at the time, including what some third party said.

## The check that may not finish

Item three on the list of leftovers was whether a speaker is consistent. i said the machine could not make it. That was too quick.

If everything a speaker says can be written as a statement in the logic, then asking whether those statements hang together is a question the logic can pose for itself, and it comes with a procedure: go looking for a contradiction. So the check is produced after all.

What is not produced is any promise that the procedure stops. A contradiction, once found, is a finite thing. Two statements and a short argument that they cannot both hold can be shown to anyone. The absence of a contradiction is not a finite thing. In a rich enough language you can search indefinitely and never be entitled to say that there is none.

So item three comes apart into three pieces. The check itself is free. The promise that honest speakers pass it is a fact about speakers. And how long to go on checking before you must act is item four, the question of how long to wait, in another guise. The verdict on a speaker gets the same third answer as everything else: *not yet*.

Our software sidesteps the problem by restricting what a participant is allowed to say, until checking consistency is no harder than walking back along a chain. That is a large part of what designing a protocol amounts to. A band of people has no such restriction. Anything can be said.

Which hands the liar a second strategy. In *Finding Mind* i suggest that deception is the art of manoeuvring an opponent into the region where they cannot decide, and collecting whatever they do by default. A liar who cannot avoid contradicting themselves can still arrange for the contradiction to take longer to find than the listener has. On this reading a reputation is a store of checks already run, and gossip spreads the search over many heads. Both of those readings are mine and neither is proved.

## That first step is a doozy

There is something i have left out so far, and it is large.

The moment a signal becomes a sign, an arms race begins. Adam is now modelling Eve: why is she calling? Eve is at a disadvantage unless she models Adam. But to model Adam well she has to model his model of her. And he, to keep up, must model that. There is an old Bugs Bunny line about a first step being a doozy. This is that step. It lands on a staircase with no top.

So there are two races and not one. The first is in breadth: liars coin fresh calls, listeners catch up, and the vocabulary grows. The second is in depth: each side thinks one level further into the other's head. Between two parties nothing stops the second race except exhaustion.

A caution is due. A monkey may discount calls made during feeding simply by reading the situation, with no picture of the caller's mind at all, and primatologists have argued for decades about how much mind-reading such behaviour needs. i take no side. The staircase is in the logic. How far up it any particular animal has gone is for people who know the animals.

## Quotation marks

Look again at what the wary listener does. Before the lie, a call arrived and the body ran. After it, the listener holds the call at arm's length: here is a thing that was said, and i have not yet decided to act on it. That is a quotation. The listener has put the call in quotation marks.

Later, when some of the group are away, the speaker does the same. "Adam said there was a snake" passes the call along without making it. That is a quotation too, made at the other end.

So the two steps in the proposition about language are one device arriving at each end of the channel. A sign is a call the receiver has quoted. Testimony is a call the sender has quoted. To assert something is to take the quotation marks off. In the calculus i work in, quoting a program turns it into a name that does nothing until it is run, and that is the whole of this idea in one operation.

The marks are not a nicety. Suppose i tell you truthfully that Adam said "snake" and Eve said "no snake". If you check my consistency by lumping together everything that has come out of my mouth, i am a liar, because those two cannot both be so. Any check that spares honest reporters has to tell what i assert from what i merely carry. Our software already does: a block names its author in one place and cites other blocks in another, and nobody is convicted for what they cite.

Now notice what the marks do to the speaker. Once "she said" exists, plain speech comes to mean: mine, now, and i stand behind it. The speaker has to keep a ledger of what it stands behind, separate from what it has only passed on, because others will check that ledger. And every level of "Adam thinks that Eve thinks" is a level of quotation inside quotation. The depth of the staircase and the depth of the quotation marks are the same measure, taken once in the speaker and once in the language. The reflection in the one mirrors the reflection in the other.

That is a pressure toward a self: a first person, with a record of its own commitments. i do not say it is a pressure toward experience. That is a further argument, and it belongs elsewhere in the book.

## How a crowd cuts the staircase

If the staircase has no top, how does anything ever get agreed?

Logicians have a name for the top of the staircase. It is common knowledge: everyone knows, everyone knows that everyone knows, and so on for ever. A celebrated result of Joseph Halpern and Yoram Moses says that acting together at the same moment requires it, and that it cannot be reached when messages may go astray.

Yet committees meeting by post do agree. They do it by not climbing.

Go back to the quorum. If any two deciding groups share more members than could be lying, and honest members never vouch for two different things, then at most one thing can ever collect a full set of vouchers. Whoever holds such a set, a certificate, knows that every other certificate anyone will ever hold says the same. And look at what that conclusion rests on. It rests on who counts and on honest members being consistent. It does not rest on what anybody believes about what anybody else believes.

It gets better. The guarantee holds whatever the liars do, and that includes liars who think ten levels deep. Depth buys nothing against a fact that has been ratified in public.

So the short list of things a group must learn is what it pays *instead* of climbing the staircase. That is a trade, and it has three conditions attached.

A pair cannot make it. With two people, one of whom may be lying, the arithmetic says there is no quorum at all. Adam and Eve on their own are stuck on the stairs. It takes a population to get off them.

It gives up acting at the same instant. A certificate tells you what was agreed, not that everyone knows it yet.

And it works only for what can be certified. The first lie, a false report of something only the liar could have seen, is out of its reach. The race in depth goes on there.

One correction to my own earlier telling follows from this. i introduced the third answer, *not yet*, with the wary monkey, as though the lie had created it. It is older than the lie. The impossibility results in this area need no liar at all, only somebody who cannot be told apart from somebody slow. A swarm of bees with every interest aligned already has to tell *no* from *not yet*. What the lie adds is a use for that answer when everyone is in plain view.

## The receiver's bill, itemised

Put the two propositions together and the bill can be written out line by line, with what the listener must keep track of on the left and what the message must carry on the right.

Once members may deceive, a listener has to know who counts and which groupings are enough. So a message needs an addressee: who is being told. The listener has to know what each caller would gain if believed, which nothing in the message carries and which must be read from context. And the listener needs that third answer, so there has to be some way to withhold: to doubt, or to ask.

Once members may be absent, a listener has to know who is in reach and who could be fetched, so messages must be able to refer to those who are not present. It has to know how long to go on waiting for each one, so messages must be able to refer to other times.

When both hold at once, three more lines appear. Every report needs a source, so a message needs a way to mark where it came from. Every speaker needs a record of what they have said before and to whom, and the only way to share such a record is to quote: a message about a message. And the listener has to know which members two audiences have in common, because those members are the ones who can catch a liar telling two stories.

Linguists will recognise some of these. Many languages oblige a speaker to mark in the grammar whether they saw a thing, inferred it, or were told. Every language has reported speech. Every language can say *no*, which is a different act from saying nothing. i offer the pairings as suggestive and no more. i have not surveyed how these features are distributed across the world's languages.

What i find striking is the last group. Gossip is usually treated as what language happens to get used for. On this account it is the consistency check. It is how a dispersed group runs, in talk, the test that a committee runs with signatures.

## A plausible order

The dependencies among the items suggest an order, and i mark it as conjecture.

First the reflex: calls welded to their causes and a quorum of one. Then the lie, which needs no new equipment in the liar, only a call that can be made at will. Then the listener's first payment: doubt, corroboration, and attention to who is calling. A discount attached to a particular call can be dodged by inventing a new call, which is one pressure toward a larger vocabulary. A discount attached to the caller cannot be dodged that way. So the same pressure that grows the vocabulary moves reputation from sounds to speakers.

Then joint action with distinct roles, which is the committee's simultaneous wait in another medium. Then sanction, a coalition that can make lying expensive. Then dispersal over a wide range, at which point the second kind of lie becomes possible. Then quotation and reputation by report, and with them talk about talk.

The last step is the one i find most suggestive, because it repeats a repair we had to make in the software. Our reference protocol tied all progress to rounds in which everybody acted in step, and it could stall. The repaired protocol lets evidence spread whenever and however it can, and asks for tight timing only in one narrow lane where the decision is taken. A dispersed band cannot be together all day. It can gossip all day and assemble to decide. Polly Wiessner's recordings of the Ju/'hoansi show that talk by day and talk by firelight are different in kind. i take from that only that the windows of co-presence are real and are used differently. Her data do not show a decision lane and i do not claim they do.

One consequence for words themselves: coining a sign is cheap, and fixing its meaning is not. A sign is usable only when enough of the group shares its use, and that is itself a consensus decision, subject to the same arithmetic. So the growth of a vocabulary should be limited by how often and how completely a group can assemble, and not by how hard it is to make a new sound.

## Cheaper places to stop

Paying the full bill is expensive, and there are cheaper things a lineage can do instead. Each one is stable enough to rest in.

**Credulity.** Stay at a quorum of one and every liar is obeyed. Raise it and the true alarm is ignored. The small proof says no setting escapes this. What is given up is responsiveness to a single voice.

**Collapse into noise.** If lying becomes possible before speakers have reputations, the best policy for listeners is to ignore calls altogether, and signalling retreats to what is too costly to fake.

**Despotism.** Let one individual decide. The need to count disappears, and nobody has to remember anything except who the despot is. The group then fails whenever the despot is absent, and fails completely when the despot is the one deceiving.

**Fission.** When two parts of a group each think they are enough and decide differently, the band splits. Each half is consistent. Agreement was never reached.

**Agreement without truth.** This one deserves the most attention. The theory of consensus is about agreement. It bounds how many members a two-faced liar can fool. It has almost nothing to say about a single falsehood that everyone hears, and a group that agrees perfectly can agree on one. Agreement is a relation among the members and does not mention the world. Something outside the group has to supply the correction. In Benedikt's parable it is the fruit: sooner or later somebody notices who ended up with it.

## Where meaning lives

Earlier in *Finding Mind* i argue, from quite different evidence, that the link between a system of signs and the world is carried by the community that uses the signs and by nothing else. Linear A and Rongorongo are scripts with plenty of text and no speakers, and no amount of work on the text has produced a meaning. Sperm whale codas have no dictionary and no relatives, and people expect to decode them anyway, because the whales are alive and can be watched using them.

The consensus argument has been walking toward the same place. A single agent can label the world any way it likes, and two agents labelling independently will label differently. Settling on one labelling is an agreement, and the arithmetic says a quorum of one is never safe once there are two. A ledger of signed entries with the list of signers lost is exactly a script without speakers: well formed, and uncheckable.

So here is a third proposition to set beside the other two.

*The community of practitioners is where the races are run, where a self becomes necessary, and where the staircase is cut.*

A lone agent has no races, because there is nobody to arrive first. It has no need of a self, because nobody is modelling it and there are no other voices to mark its own off from. And it has no way off the staircase. The first two need members who are independent of one another. The third needs members in common. Those are the two pulls on the quorum from the beginning of this piece. Communities that carry meaning live in the band where both can be satisfied.

i would add one qualification to the slogan. The community guards against the dangers of a private mind. It does not guard against its own. A whole group can agree on a falsehood, or hand its judgement to one member, or split. Against those the only guard is the world. Meaning is kept in the community, and kept honest by what happens when the community is wrong.

## Agents that have never been lied to

Most systems of cooperating AI agents today are built in the first region. The agents are assumed to be on the same side, and an orchestrator keeps them in reach and in turn. Their messages to one another are signals in exactly the sense above.

Put those agents among other people's agents, where instructions can be forged and tools time out, and they are in the fourth region without the equipment for it. An injected instruction is an old trick. It works on a listener that acts on the message without asking who sent it, or that treats silence as permission. The account says what such agents need: to know who counts, to track sources, to keep a record of each counterpart's consistency, to put a budget on checking that consistency and answer *not yet* when the budget runs out, and to have a principled way of waiting that never reads an answer into silence.

Two more items come from the staircase. An injected instruction is a quotation that got run: text the agent was shown, treated as text the agent was told. The defence is the quotation mark, kept between the two. And agents that must coordinate should not be built to out-think one another. For anything that can be certified, a quorum does at no depth what no depth of mutual modelling can do.

There is a less comfortable point. A language model is trained on the record of finished exchanges. Everything in that record was said by somebody with an interest, and the record does not come with the interests attached. A model trained on it has the signs without the bill. If the account here is right, the bill cannot be read off a corpus. It has to be acquired the way a listener acquires it, by being lied to in a setting where being wrong costs something.

That is where the result about generating logics comes back in. Most of the logic of agreement can be produced mechanically, including, as it turns out, the check on a speaker's consistency, which means very little of it has to be hand-made, and less hand-made logic means fewer places for a mistake. The part that cannot be produced is the part that has to be learned in company.

## What is shown and what is not

The arithmetic is proved. So is the fact that no quorum is both safe and responsive to one witness, and so is the difference between the two kinds of lie. That a contradiction can be exhibited and its absence in general cannot is standard logic, stated here under conditions the note spells out. That at most one thing can be certified, whatever the liars do, is the safety theorem of the protocol, and the result about common knowledge is Halpern and Moses's. These are small results and they follow from definitions.

That the generating procedure yields most of the consensus logic is argued in a companion note, with the exceptions listed. It has not been mechanised.

The reading of those theorems as a limit on how deep anyone needs to think is mine. So is the account of quotation and the self, and so is the third proposition. They are arguments and not results.

Everything about monkeys, bees and hominids is a reading. The fit between the four leftover items and the capacities of a fission-fusion primate is an analogy. The evolutionary order is a conjecture. Benedikt's argument has, as far as i know, no published version, and the conjectures i built on it in *Finding Mind* are targets and not theorems.

There is also a weakness that sits at the centre. The lie in the language argument is the first kind, the one told to everybody. The theory of consensus is strongest on the second kind. So the two halves of this piece meet at exactly the point where the formal theory has least to say, and i would rather state that than have a reader discover it.

The account does make predictions. Where false alarms are found, listeners who have learned to doubt should withhold and keep looking, and should not simply do the opposite. Where individuals can be recognised, discounting should attach to the caller and not to the call. And a species with aligned interests should show no indexing by sender however elaborate its signalling. The bee dance is the test case. And the contradictions that get caught should mostly be the shallow ones, exposed by setting two reports side by side, while the deceptions that succeed should be the ones that take real inference, or more time than the decision allows, to expose. These can be checked by people who know the animals.

## The sentence again

Hominid cognition is what consensus costs when both faults and absences are possible, and language is how the cost is paid.

If that is even roughly right, then mind of our kind did not come from getting better at thinking alone. It came from having to decide together, with some of us missing and some of us lying, and from building, one line of the bill at a time, the means to do it anyway. The self came in with the quotation marks, and the company we keep is both what made it necessary and what keeps it from running away with us.

---

*The technical material is in two F1R3FLY research notes, "Generating the Consensus Logic" and "The Price of Agreement," and in the chapters "How the Trick Was Done," "On Lying as the Origin of Meaning" and "Four Pressures, One Ledger" of the current draft of* Finding Mind*, all in the F1R3FLY publications repository. The consensus logic itself is described in "The Proof Is the Protocol." The notes were developed in conversation with Claude.*
