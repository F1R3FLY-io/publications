# Who Is Looking?

*A drama in five roles, about proofs that hand over their secrets, proofs that keep them, and the audience member who decides which kind you are watching*

---

There are two communities that care a great deal about proof, and they want opposite things from it.

The first wants a proof to give up everything it knows. If i prove to you that every list can be put in order, this community expects to open my proof and find a sorting procedure inside. A proof, for them, is a program in formal dress, and the craft is in getting the program back out.

The second community wants a proof to give up nothing. If i prove to you that i know the password, this community expects you to walk away convinced and no wiser. You should not learn the password, nor a hint about the password, nor anything you could not have made up at home by yourself.

Each has decades of beautiful work behind it. They use the same word, proof, and they seldom talk. i have been unable to leave this alone, because two groups cannot both be right about what a proof is unless something is missing from the description. What is missing turns out to be a character. Once the cast is complete the contradiction goes away, and something useful is left in its place.

So let me introduce the players.

## The cast

**The Prover** knows something and wants to be believed.

**The Verifier** wants to be convinced and does not want to be fooled.

**The Extractor** does not care about being convinced. The Extractor wants the secret itself, and will take the Prover apart to get it.

**The Simulator** is a forger. The Simulator does not know the secret and sets out to produce a performance that looks exactly like the Prover's.

**The Observer** sits in the audience. The Observer's job is to tell things apart: the real Prover from the forger, one performance from another.

The first community calls these the author, the proof checker and the compiler, and rarely mentions the last two. The second community calls them prover, verifier, knowledge extractor, simulator and distinguisher, and gives the Extractor an odd, purely hypothetical existence. Laid side by side they are the same company of actors. The two traditions differ in which of them are allowed on stage, and in what the one in the audience is allowed to do.

## Scene one: two pens

Here is the best small example i know of a proof that tells you nothing.

i have two pens, identical in every way except that one is red and one is green. My friend is colour-blind. To him they are the same pen twice, and he suspects i am teasing him. i want to convince him that they differ, without telling him which is which.

He takes one pen in each hand, shows them to me, and puts them behind his back. There he flips a coin. Heads, he swaps them. Tails, he leaves them alone. He brings them out and asks: did i swap?

If the pens differ, i answer correctly every time, because i can see it. If they were the same, i would be guessing, and i would be right half the time. We play twenty rounds. A guesser survives twenty rounds about once in a million tries. My friend is convinced.

Look at what he has learned. He knows the pens differ. He does not know which is red. He has nothing in his hands that he could show to a third person, either, and the reason for that belongs to the forger.

## Scene two: the forger with a camera

Suppose someone who is also colour-blind wants to make a film of this game that looks exactly like the one my friend and i just played. She has no idea whether the pens were swapped. She guesses. When she guesses right, she keeps the take. When she guesses wrong, she stops the camera, rewinds, and shoots the round again. She cuts together twenty good takes.

Her film is indistinguishable from mine. Every frame of it could have come from an honest game. This is the Simulator at work, and her existence is the precise meaning of "zero knowledge": anything the Verifier takes home from the real performance, he could have manufactured without me. A recording that can be forged this easily carries no evidence, which is why my friend can be convinced and still have nothing to pass on.

Notice what the forger needed. She did not need the secret. She needed the rewind button.

## Scene three: the same button in other hands

Now give the rewind button to the Extractor and point it at the Prover.

In the pen game the secret is an ability, which is hard to hold in the hand, so take a variant that the cryptographers use every day. The Prover opens with a sealed envelope. The Verifier issues a challenge, chosen at random. The Prover answers. The protocol is built so that one answer reveals nothing, and so that two answers to two different challenges on the same envelope can be combined, with a line of arithmetic, into the secret itself.

A Verifier who lives forward in time gets one challenge per envelope, so the secret is safe. An Extractor with a rewind button lets the Prover seal the envelope, asks one challenge, records the answer, rewinds to the moment after the sealing, asks a different challenge, and does the arithmetic. The secret falls out.

Cryptographers use this Extractor as a thought experiment. If such an extraction is possible in principle, the Prover must really know the secret, since nobody can be made to yield what they do not have. The Extractor never appears in production. She exists to certify that the knowledge is there.

Put the scenes together and something is plain. The proof is the same proof throughout. The Verifier who cannot rewind learns nothing. The Extractor who can rewind the Prover learns everything. The Simulator who can rewind the Verifier can fake the whole evening. The only thing that changed from scene to scene is who held the button.

## Interlude: the devil

The first community has its own rewind story, and it is one of my favourites. It is due to Philip Wadler, and it is a parable about the law of the excluded middle, the principle that every statement is either true or false.

The devil makes a man an offer. Either i will give you a billion dollars, says the devil, or else i promise that if you ever bring me a billion dollars i will grant you any wish. And the devil gets to pick which. He picks the second. The man goes off, disappointed, and spends his life scraping together a billion dollars. He returns and hands it over to claim his wish. The devil takes the money, says that on reflection he chooses the first option after all, and hands the same billion back.

The devil never had a billion dollars or the power to grant wishes. He had the ability to go back to an earlier choice and make it differently once he saw how things had turned out. Logicians found, to general astonishment, that this is exactly what a classical proof does when you run it as a program: it makes a provisional claim, and if the claim is ever put to the test it jumps back and changes its story.

Seat the devil at the pen game. He is colour-blind. He declares "swapped." If the reveal goes against him he returns to the moment of the declaration and says "not swapped." He is the forger with the camera. The trick that lets a classical proof assert what it cannot construct is the trick that lets a simulator perform what it does not know.

i hold this identification with some care. It is exact when the Verifier's challenge is fixed before the forger commits, as it is with the pens. In other protocols the forger needs fresh luck on each retake, and some forgers work by other means altogether. It is offered as a reading, and i think it is a good one. It tells us the two communities were never as far apart as their vocabularies suggest. Each of them built a theory around the same capability: the power to go back.

## The missing character

The contradiction we began with came from a hidden assumption. Both communities speak as if "you can get the program out of this proof" were a fact about the proof.

It is a fact about the proof and the one examining it, taken together. A proof gives up its contents to an observer with the right powers and withholds them from an observer without. Extraction is gated, and the gate is the Observer's equipment.

So the question to put to any system that claims to prove things is the one in the title. Who is looking, and what are they permitted to do? Can they rewind? How many times? Can they see a refusal, or only successes? Can they run two copies side by side? Each answer picks out a different audience, and each audience sees a different play.

Computer science already has a mature theory of audiences, though it grew up in another neighbourhood, among people who study concurrent systems. They ask when two systems are the same, and their answer has always been: the same according to whom? An observer who can only read finished transcripts identifies more systems than an observer who can pause a system mid-run and try each of its options. Samson Abramsky and Steven Vickers once catalogued these observers by their equipment, and one of the items in their catalogue is, almost word for word, an undo button. They showed that adding it lets an observer separate systems that were indistinguishable before. That was written with no thought of cryptography. It is the cryptographers' rewind, found independently, doing the same job.

There is a second lesson from that neighbourhood, and it surprises people. In the classic cases, the weaker the observer, the harder it is to decide whether two systems look alike to them. Comparing two simple machines by their finished transcripts is a famously expensive problem. Comparing them move by move, with the power to probe, is cheap. Taking powers away from the audience pushes the work of telling things apart up toward infeasible. Zero knowledge lives at the far end of that road: restrict the observer enough, and the difference between a Prover who knows and a forger who does not is still there, and nobody in the audience can afford to find it.

## Each audience has its own language

One more piece completes the picture. An observer's powers determine what questions that observer can ask. An observer who can only watch asks "can this happen?" An observer who can rewind asks "can this happen, and from that same moment, can that also happen?" The word "and", applied at a single moment in time, is the undo button written as grammar.

The discipline i insist on is that the language fit the audience exactly: two performances should satisfy the same sentences precisely when that audience cannot tell them apart. When this holds, the logic is neither too sharp nor too blunt for its observer. Change the observer and the right logic changes with it.

This is where my own work enters. My colleagues and i have for some years been developing a method we call Operational Semantics in Logical Form. You give it the rules by which a system computes, and it returns the logic that fits, mechanically. The recent step is to make the Observer an explicit input. You say what the audience may do, and the method produces the notion of sameness and the matching language of questions together, as one package.

In that setting the two communities are two settings of one dial. Turn the Observer's powers all the way up and every proof is an open book: this is program extraction. Turn them down and the same proof goes opaque: this is zero knowledge. In between are positions neither tradition has names for, such as a proof that yields its program to the holder of a particular key and to nobody else.

We have written small examples at each position. In one of them the rewind button is an object in the program, a service that sits behind a name that cannot be guessed. Hand someone the name and they can extract. Withhold it and, for them, the proof is zero knowledge. i should be plain that a gate enforced by a trusted runtime is access control and is not yet cryptography. Turning the one into the other is real work. But the roles are now parts of the program, where they can be checked.

## Why the casting matters

Zero knowledge systems today are notoriously hard to build correctly. An engineer writes the computation once as an ordinary program, and then a second time as a vast system of arithmetic constraints, and security rests on the two agreeing. When they disagree, the usual failure is a constraint system that accepts a performance the program would have rejected: a forger gets on stage as the Prover. In the language of this article, the bug is a pair of players that the intended audience can tell apart and the implemented audience cannot.

Seen that way, the remedy has a shape. Write the play once. State who the audience is. Let the machinery derive what that audience can and cannot distinguish, and check the claim against that. There is much to do before this is engineering practice, and i do not want to oversell it. But it replaces a craft tradition of hand-built circuits with a question that has a definite answer.

There is a further reason to care, and it concerns the machines we are now building. An AI model is a Prover that we hold the rewind button on. We can reset it, ask again, ask differently from the same starting point, as many times as we like. With respect to our models we are all Extractors, and so is anyone else who gets access. Meanwhile those same models are becoming tireless Observers of our software, probing for the place where what was built differs from what was meant. In a world like that, "is this system secure?" is an unfinished sentence. Secure against which audience, holding what equipment?

## Curtain

The first community was right: a proof contains a program. The second community was right: a proof can be made to reveal nothing. They were describing the same performance from different seats.

i find it worth sitting with how much of this was already known, in pieces, by people who did not know they were neighbours. The logicians had the devil. The cryptographers had the forger with her camera. The concurrency theorists had the undo button and a catalogue of audiences. What i am proposing is that these are one subject, and that it should be done in a setting where the Observer is named in the programme alongside the rest of the cast.

Some questions i would like help with. Which positions on the dial, between the open book and the sealed one, are worth having? Is the kinship between the devil and the forger a full identity, or a family resemblance that fails somewhere instructive? And if every one of us is an Extractor with respect to the models we run, what would it mean for a model to give a proof that survives the rewind?

*A technical note, "Who Is Looking?", sets out the framework, and a companion note works seven examples from full extraction to zero knowledge. Both are in the F1R3FLY.io publications repository.*
