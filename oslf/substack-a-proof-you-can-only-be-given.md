# A Proof You Can Only Be Given

*On a sentence that says it can be proved, why a definition may lean on itself if it waits one step, and what a theorem from 1955 has to do with keeping a secret.*

---

## The sentence that vouches for itself

In 1931 Kurt Gödel built a sentence of arithmetic that says, of itself, "i cannot be proved." If it could be proved it would be false, and arithmetic would be proving falsehoods. So it cannot be proved, which is what it says, and so it is true. A true sentence with no proof. That is the famous one.

Twenty years later the logician Leon Henkin asked about its mirror image. Build the sentence that says "i can be proved." Is it true?

Take a moment with it, because both answers look fine. If it is provable, then what it says is so, and it is true. If it is not provable, then what it says is not so, and it is false, and there is nothing wrong with a false sentence having no proof. The sentence vouches for itself, and it seems you may believe it or not as you please.

Martin Löb settled the matter in 1955. The sentence is true. It can be proved.

What he showed was more general, and it is one of the strangest facts in logic. Suppose that for some statement A you manage to prove this much: *if A can be proved, then A.* You have not proved A. You have only shown that a proof of A, should one turn up, could be trusted. Löb's theorem says you are finished anyway. From a proof that a proof would be enough, you get the proof.

Henkin's sentence is the case where "if i can be proved, then i hold" is true by the sentence's own meaning.

## Why this is not a swindle

It sounds like pulling yourself up by your bootlaces, and it is worth seeing why it is not.

Read the theorem backwards. If A has no proof, then neither does "if A can be proved, then A." Now put a plain falsehood in for A, say that zero equals one. "If zero equals one can be proved, then zero equals one" is just a careful way of saying "i never prove that zero equals one," which is to say, "i am consistent." So the theorem says a consistent system cannot prove its own consistency. That is Gödel's second theorem, and Löb's contains it.

The lesson is that a system of reasoning cannot hand itself a general licence to trust its own proofs. It may trust them one statement at a time, and the price of trusting them about A is that it must already be able to prove A.

Keep two things from this. A statement may lean on its own provability and come out proved. And trust in your own proofs cannot be had for nothing.

In the last piece i wrote here, "A Name That Is Not There," i described an old observation of mine about names and square roots. This piece is about what that observation looks like from the side of logic. It turns out to be Löb's theorem.

## The name that is not there, briefly

In the rho calculus, which i introduced with Matthias Radestock in 2005, a name is a program in quotation marks. Quote any program and you have a name. Unquote a name and it runs.

Since programs are finite pieces of text, some equations about names have no solution. The example was

`x = @( @0!( *x ) )`

where the at-sign quotes, the star unquotes, and the exclamation mark sends. It asks for a name that quotes a program that announces, in the public square, the program that this very name quotes. No name does that, for the reason a book cannot contain itself as a chapter.

So you adjoin one, as the square root of two is adjoined to the fractions. And there were two ways to do it. You can unfold the equation for ever, which gives one infinite text and so one solution that anybody can write. Or you can declare a new name, impose the equation, and assume nothing further, in which case two names declared this way are twins: different from each other, and impossible to tell apart from below. The second way is the one that makes a secret.

## A name as a statement

Now change what the words mean.

Call a name a statement. Call the program inside the quotation marks its proof. A name is then a statement that carries its proof with it, and to quote a program is to say what it proves. Unquoting a name fetches its proof.

Look at the equation again in that light. Its right-hand side is a program that mentions `*x`, the proof of x. So the equation offers a proof of x that makes use of the proof of x. It is a provisional definition: here is what x is, on the understanding that x is already something.

That is exactly a proof of "if x can be proved, then x."

Löb's theorem says such a thing can be discharged. You may drop the "if." And the object that discharges it is the adjoined name. The root of the equation is the proof that the hypothesis was never needed.

In the original calculus this fails, and it fails for the reason given last time: the equation has no solution there. In the calculus completed with recursive names it holds. So the first answer is short. Adjoining a recursive name is an application of Löb's theorem, and the language that has all such names is the one in which the theorem is true.

## One level up

That is a little too short, because a name has only one proof, and between names there is no "if." To get a theorem worth the name you have to go up a level, from names to descriptions.

There is a programme i have been pursuing for some time, which now goes by the title Operational Semantics in Logical Form. The idea is that a logic should not be handed down. It should be generated from a programming language by a procedure. Each way the language has of building a program gives you a way of describing one: a program that is two things side by side, a program that sends such-and-such on a channel of such-and-such a kind. Each way a program can act gives you a way of saying what it does. A formula of the generated logic is a description, and the programs that fit it are its witnesses.

So let a statement be a description, and let a proof of it be a program that fits. A statement is provable when something fits it.

The rho calculus then hands you the rest. Quoting is one of its ways of building, so the logic can describe a name by describing the program it quotes. Given a description, the names that quote programs fitting it form a collection, which i have long called its namespace. A name in that namespace is a proof in quotation marks. The namespace is therefore the statement "this description has a proof," and its witnesses are the proofs in code.

Provability comes with the language. Nobody had to arithmetize anything.

## Later

There is a trap here, and it is the bootlace worry come back.

If "if A can be proved then A" is read in the ordinary true-or-false way, Löb's theorem is simply false in this setting. Take A to be a description nothing fits. "Nothing fits A" is true, so "if A has a proof then A" is true for the dullest of reasons, and A still has no proof. A logic that can truly state its own consistency cannot obey Löb's theorem on that reading.

So the "if" has to be earned. It must be witnessed by an actual procedure: a program with a slot, such that when you put the code of a proof of A in the slot, what comes out is a proof of A.

And one thing more, which is the heart of it. The procedure has to put what it is given underneath something. It has to wrap it. In the equation above, the proof of x appears as the thing being sent, beneath a send. Because of the wrapper, if the proof you put in is good to a depth of five layers, the proof that comes out is good to six.

The effect is that the hypothesis is not available now. It is available one step later. You may lean on your own conclusion provided you only lean on it after you have built one more layer than it rests on.

With that, the theorem has a proof you can do on a napkin. Take the root, the name that quotes the procedure applied to itself. Is the result good to depth zero? Everything is. If it is good to depth five, put it in the slot, which you may, since the root is its own code. Out it comes good to depth six. But what comes out is the same thing you put in. So it is good to every depth, and that is what it means to be good.

Logicians who work on recursion will recognise this. It is the "later" modality that Hiroshi Nakano introduced in 2000, and the argument is the standard one. What the rho calculus supplies is the thing the argument turns on, a name that is its own code.

## What the old system can and cannot do

Go back to the calculus before anything was adjoined and ask what such a procedure gets you there.

Quite a lot, as it happens. Start with the program that does nothing. Put its code in the slot. Take what comes out and put that in the slot. After five rounds you hold a program good to depth five; after a thousand, to depth a thousand. Every finite approximation of the statement has a proof.

The statement itself has none. Each round's proof is a different program, and no single one of them is good all the way down.

This is the diagonal of the square again. The fractions 1.4, 1.41, 1.414 come as close to its length as you like, each one a perfectly good fraction, and none of them is the length. The old numbers approximate the new one without limit and never contain it. Here the old programs prove the statement to any depth you name and never prove it. Adjoining the root replaces the endless sequence with the one thing it was closing in on.

For equations built from sends, the match is exact in both directions. Each such equation has a description that says, layer by layer, "i am what this equation unfolds to." The equation has a root in a language precisely when that description has a witness there. So the two operations, adjoining a root and applying Löb's theorem, are one operation seen twice. And the two failures, of the equation to have a solution and of the theorem to hold, are one failure.

## Unquoting is not a wrapper

Recall the second thing to keep from Löb: trust cannot be had for nothing. It shows up here in a way i find satisfying.

In the last piece i mentioned, almost in passing, that not every equation will do. The equation that says "x is the quotation of the unquotation of x" is satisfied by every name there is. Quote and unquote cancel. An equation has to pass through a real wrapper, such as a send, before it picks out anything new.

Read as logic, unquoting is the step from the code of a proof to the proof. It is exactly "if A can be proved, then A," offered for every A at once. It is the general licence. If it counted as a wrapper, Löb's theorem would apply to it, and every description whatever would have a witness, including the ones nothing fits.

So the small technical condition from the earlier piece was the line between Löb's theorem and nonsense. And Henkin's question has a slightly comic answer in this world. The name that says "my proof is my own unquotation" is every name.

## Twins again

Here is where the secret comes back in.

The logic of provability has a theorem about self-reference in two halves. A statement that refers to itself only through its own provability has a solution. And the solution is unique: any two are provably the same.

Now recall the two ways to adjoin. Unfold for ever and you get one root. Declare, impose and assume nothing more, and you get twins.

Existence holds either way. The napkin proof asked only for a name that is its own code, and each twin is that.

Uniqueness holds only under the first way. And the first way, you will remember, is the one that is useless for secrets, because a name anybody can write by copying down a public equation is no secret at all.

So here is what a fresh name is, said in the language of proof. There is a public statement: the description that goes with the fresh-name equation. Everyone can read it. By Löb's theorem everyone can know it is provable, and anyone can produce a proof by adjoining a root of their own. A fresh name is a proof of that statement. Yours and mine are different proofs of the same thing, and no description can tell them apart.

What an adversary cannot do is produce *your* proof. It can prove the theorem again as often as it likes. Each time it gets a twin. Your proof reaches it in one way only, which is that somebody who has it sends it.

This also shows why the move to descriptions was needed. When a name was a statement, there was no room for twins, since a statement is whatever it is. Once a name is a proof, there is room. And notice that ordinary logic has no such room either. Add the same axiom to a theory twice and you have added it once. Adjoin a second root of the same equation and you have a second thing. Secrets need proofs to count as objects.

Set this beside the other kind of secret, the one all of working cryptography rests on. An unguessable name is one the adversary's own language can write. In the present terms, its proof already sits in the adversary's system, and all the security lies in how long it would take to find. That is a statement about the length of a search. An unforgeable name is a proof the adversary's system does not contain at all, of a statement the adversary can read and can see to be provable. It stands where a theory stands before a sentence it can state and cannot prove, and its only way forward is the theory's way, which is to extend itself. When it does, it gets a twin.

## Where the likeness stops

The picture is not as finished as that makes it sound.

What i have is a rule, and a real logic of provability is more than a rule. It lets you nest "provable" inside "provable" and reason about the result. To do that here needs an "if" that lives inside the logic. There is a candidate, the description of a program that waits to receive a name, and i have not worked it through.

The descriptions i used have no "not." Depth-by-depth truth only ever narrows, and negation does not behave under it. They also describe how a program is built and are silent on what it does. Opening a layer is, in the full construction, a step of observation, so i expect the theorem to extend to behaviour with steps taking the place of layers. That is an expectation.

The exact match between equations and descriptions is proved in one direction and sketched in the other, and only for equations built from sends.

And the likeness to arithmetic is looser than i have let on. Gödel's self-reference produces a sentence equivalent to a statement about its own code. The rho calculus could already do that much; it is how it expresses a program that repeats for ever. What is adjoined here is stronger and stranger, a name that is literally its own code and not merely equivalent to it.

## What i do not understand yet

Löb's theorem sits at the joint between the two kinds of secret. It is the principle by which a fresh name is made, since the fresh-name equation is a statement leaning on its own provability and the fresh name is what discharges it. And its companion, the uniqueness of the solution, is the principle a secret has to refuse.

Unforgeability lives in the gap between the half of a theorem that holds on both readings and the half that holds on one. i find that intriguing, and i do not think it is understood. A few of the questions it raises:

- Which logic of provability has Löb's theorem and many solutions where the classical one has a single solution? The classical one proves uniqueness, so it is not the logic of new.
- Knowing that a statement has a proof, while being unable to produce a particular one, is what a zero-knowledge protocol works hard to arrange. Here it is arranged with no appeal to hardness. Is that a coincidence?
- There are versions of Löb's theorem for reasoners with limited time. Do they stand to unguessable names as the plain theorem stands to unforgeable ones?
- Turing studied ladders of theories, each adding the consistency of the one before. The tower of adjoined names has that shape. The twins do not, and i would like to know what ladder they belong to.

The earlier piece ended by saying that a secret is a name the language you had could not write. i can now say it a second way. A secret is a proof of something everybody knows to be provable, which can be made again by anyone and can only be had from the one who holds it.

---

*The technical version, with the depth-indexed semantics, the theorem and its proof, and the open problems, is the research note "Löb's Theorem for Adjoined Names," a companion to "Adjoining Names." The construction of the logic is in "Operational Semantics in Logical Form." All three are F1R3FLY.io research notes.*
