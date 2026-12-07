# A Name That Is Not There

*On what a square root and a secret have in common, why hard to guess is a different thing from impossible to write, and what a fresh name does when you run it.*

---

## The diagonal

Draw a square one pace on a side and walk the diagonal. You have walked a definite distance. It is right there on the ground.

Now try to write that distance as a fraction. The Greeks tried, and the story goes that the man who proved it could not be done was drowned for saying so. No fraction, squared, gives two. The length exists and the number does not, if by number you mean the ones you already had.

What mathematicians eventually did about this is so familiar that it is easy to miss how bold it was. They did not go looking for the missing number. They declared one. Let there be a new thing, call it r, about which we know exactly one fact: r times r is two. Everything else we will ever say about r has to be worked out from that. Add it to the fractions, allow the usual arithmetic, and you have a bigger system of numbers in which the diagonal has a length.

The new number is not found. It is adjoined.

## Twins

A young Frenchman named Évariste Galois, who died after a duel in 1832 at the age of twenty, noticed what follows from doing things this way.

If the only fact about r is that it squares to two, then there are two things it could be. We write them as the positive and the negative square root, but those words come from the number line, and the fractions know nothing of the number line's far corners. From where the fractions stand, the two roots are twins. Take any true statement built from fractions and one of the roots. Swap in the other root. The statement is still true.

So the roots are different from each other, and nothing in the old system can say which is which. Galois saw that this is a symmetry, and that the symmetries of an extended system tell you its structure. Here is the part i find most beautiful. If a number in the bigger system does not change when you swap the twins, then it never depended on them: it was a fraction all along. What a thing depends on can be read off from what leaves it alone.

Hold on to three ideas from this. A root is adjoined, with no property except its equation. Roots of one equation are twins. And symmetry measures dependence.

i noticed many years ago that the same three ideas apply to something that looks nothing like arithmetic, namely the problem of making a secret. i never wrote it down. This is the writing down.

## What a fresh name is for

Programs that talk to each other need private places to talk. When your browser opens a session with your bank, the two of them need a channel that nobody else is on. When a program creates a new record and hands you a reference to it, that reference had better not collide with one somebody else already holds.

The mathematics of communicating programs has had a word for this since the late 1980s. In the pi-calculus of Milner, Parrow and Walker, the word is new. Writing "new x" means: here is a name, x, that is different from every name anybody else has, and that nobody can have unless i send it to them.

That sentence makes two promises. The name is distinct, and the name is unforgeable. The question i want to press on is what the second promise means.

There are two quite different things it could mean.

The first is that the name is hard to guess. Picture a hat holding more slips of paper than there are atoms in the galaxy, and a name drawn from it at random. An eavesdropper who wants the name can keep drawing. The slip is in the hat. The odds are simply hopeless.

The second is that the slip is not in the hat. There is nothing to draw, however long you keep at it, because the name is not among the things the eavesdropper's world contains.

Engineering lives on the first reading, and it works. Every secure connection you made today rests on it. But the first reading is a statement about odds and effort, and the second is a statement about what exists. They are not the same promise.

## A language where every name can be written

To see the difference sharply it helps to work in a setting where the question has teeth.

In most accounts of computing, names are just given. There is a bag of them, they have no insides, and you take a fresh one when you need it. The rho calculus, which i introduced with Matthias Radestock in 2005, refuses the bag. In it a name is a program in quotation marks. To get a name you take a program, any program, and quote it. To use a name as a program again, you unquote it and it runs.

This buys a great deal. Code can be sent as data. A program can inspect and build other programs. Channels have structure, so they can be organised into addresses and namespaces without anything extra.

It also has a consequence that looks, at first, fatal for secrets. If every name is the quotation of a program, and programs are finite pieces of text, then every name can be written down by anyone with enough patience. The hat contains every slip there could ever be. In such a language, it seems, a name can be hard to guess and can never be anything more.

That is where the diagonal comes in.

## An equation with no solution

Here is an equation about names in the rho calculus. i will write it once and then say it in words.

`x = @( @0!( *x ) )`

The at-sign quotes a program to make a name. The star does the opposite and runs a name. The exclamation mark sends: the program `c!(P)` sends the program P along the channel c. And `@0` is the plainest name there is, the quotation of the program that does nothing. Think of it as the public square.

So the equation asks for a name x that is the quotation of a program, and the program is: announce, in the public square, the program that x names.

No name does this. The reason is the same reason a book cannot contain itself as one of its chapters. A name is a finite piece of text, and this equation would make x a proper part of its own text. Whatever name you try for x, the right-hand side comes out longer than it by the length of the wrapper, and no text is longer than itself.

The equation has no solution among the names the language can write. It is the square root of two, in a world of programs.

## Adjoining a name

So do what was done for the diagonal. Declare a new name. Give it one fact: it satisfies the equation. Then let the grammar run with this name included, and you have a bigger calculus in which the equation has a solution.

There are two ways to carry this out, and the difference between them turns out to be the whole story.

The first way is to unfold. Replace x on the right by the whole right-hand side, then do it again, for ever. You get an infinite text, a program that announces a program that announces a program without end. There is exactly one such infinite text. So on this reading the equation has one solution, and anyone who writes the equation has written that solution. This is a perfectly good notion, and it is the right one when you want a circular definition to have a single definite meaning. For secrets it is useless. A name that anyone can produce by writing down a public equation is not a secret.

The second way is the one algebra uses. Declare a new name, impose the equation, and decline to assume anything more. In particular, do not assume that two names declared this way are the same name just because they satisfy the same equation. Nothing forces them to be equal. You could only show them equal by an argument that runs for ever, comparing the unfoldings step by step to the end of time, and a finite proof never gets there.

So they are not equal. They are twins.

For numbers the two ways cannot come apart, because an equation of a given degree has only so many roots. For names they come apart completely, and it is the second way that does what a secret needs.

## What the symmetry says

Suppose we adjoin a supply of these twins, as many as we like, all roots of the one equation. Now swap two of them everywhere they occur.

Every program that mentioned neither is untouched. Every true statement about the calculus stays true. Every computation that could happen before can happen after, with the twins exchanged. The swap is a symmetry, and the original calculus is exactly the part that no swap disturbs.

Anyone who has programmed knows a small rule: it does not matter what you call a local variable, as long as you are consistent. Rename it throughout and the program is the same program. That rule is usually presented as a convention about notation. Here it is the Galois symmetry. Renaming a fresh name is swapping one twin for another, and the program does not change because twins cannot be told apart from below.

The other laws of the word new fall out the same way, and none has to be assumed. Two fresh names can be declared in either order, because adjoining one root and then another gives the same extension as doing it the other way round. A fresh name's scope can be widened to take in a program that never mentions it, because that program already lives, unchanged, in the bigger calculus. And a fresh name nobody uses can be thrown away.

Galois's deepest observation survives too. Take any finite collection of the adjoined names and look at the symmetries that leave each of them in place. The programs untouched by all of those symmetries are exactly the programs written with those names and no others. So what a program depends on, which is to say which secrets it is in on, can be read off from what leaves it alone.

## What unforgeability computes

Now return to the second promise of new and ask what it has become.

A program in the original calculus cannot contain an adjoined name. The reason is not that the name is hard to find. The name is not something the grammar of that calculus produces, any more than a fraction can square to two. And programs cannot stumble on one by running, either. A computation can build new names out of the ones it has, by quoting, and it cannot build one of these. An adjoined name reaches you in one way, which is that somebody who holds it sends it to you.

Suppose the adversary is smarter than that. It knows the equation. It knows the recipe for adjoining. It adjoins a root of its own. What it gets is a twin, and a twin is a different name. Knowing how fresh names are made gives no purchase on any particular one.

This is what i mean by recovering the computational content of unforgeability. The promise has stopped being about odds. It is a statement about what programs over the current names are able to compute, and it holds against every such program, however long it runs.

And there is a third thing, which surprised me when i saw it. In a language where names are quoted programs, a name can be run. So an adjoined name must do something when run, and the natural answer is that it runs the body of its equation. The equation is the fresh name's code.

Look again at the equation i wrote above. Run a name that satisfies it and it announces itself in the public square. Under that equation a fresh name is secret only until somebody runs it. Choose a different equation, say one whose body listens on the name itself and discards what it hears, and you get a fresh name that keeps quiet. The equation was never a formality. It says what kind of thing a fresh name is.

The pi-calculus cannot even pose this question, because its names have no insides. In a reflective setting it cannot be avoided, and adjoining turns it into a dial.

## Two readings of new, weighed

i do not want to sell the second reading by running down the first. The first has real virtues and i have spent a good deal of effort on it.

You can decode new entirely inside the rho calculus, with no supply of names from outside. Fresh names are built by communication, a layer of quotation at a time, and arranged so that the names made at different places can never collide. The result is a faithful rendering of the pi-calculus, and it honours the reason the rho calculus was built the way it was, which is that nothing should be taken as given. It is also what you can implement. A real machine has no way to adjoin a root. It has random numbers and long addresses, and with care those are enough.

The price is in who the guarantee covers. Names built inside the calculus are names the calculus can write. So the faithful rendering holds against observers who play by the pi-calculus's rules, and an observer using the full power of the language can tell things apart that ought to look the same. The names are unguessable. They are not unreachable.

Adjoining pays the opposite price. It does posit a supply, and so it extends the calculus where the other approach lives within it. In return you can say things the first reading has no words for:

- that a name is out of reach of every program over the current names, with no clause about effort or luck;
- that the laws of new are theorems about a symmetry, with nothing assumed;
- that what a program knows is the set of twins it is not symmetric in;
- that fresh names come in kinds, one for each equation, distinguished by what they do when run.

These are gains in what can be expressed, and i think they are worth having even by someone who will only ever build the first kind of system. The reason is the relation between the two. Adjoining says what a fresh name is: a root with no property but its equation. The construction inside the calculus says how to manufacture names that behave like roots for the observers that matter. One is the specification and the other is an implementation, and you cannot say whether an implementation is good without a specification to hold it against.

## Where the likeness stops

It would be dishonest to leave the picture this tidy.

An equation among numbers has at most as many roots as its degree. An equation among names has as many twins as you care to adjoin. So the symmetry here is never the small finite group of the textbook examples. It is the endless shuffling of an endless supply, which makes the situation resemble adding fresh unknowns more than adding the square root of two.

In arithmetic, a combination of the roots that treats them all alike falls back into the old system: add the two square roots of two and you get zero, a fraction. For programs this fails. A program that uses two twins even-handedly is still a program that uses twins. What brings it back down is binding the names with new. A bound program stands for all the ways of choosing its twins at once, and that whole family is what no symmetry can move.

And there is a great deal i have not proved. i believe, and have not shown, that equality of names stays decidable in the extended calculus under the second reading. i suspect that with adjoined names the pi-calculus is rendered faithfully against every observer, and i do not know for which equations. The laws of new are established for programs at the top level, and carrying them under a guard is work still to do.

Computer scientists found the symmetry of fresh names on their own around the turn of this century, in the theory called nominal sets, where names are given as featureless atoms and permuted. What the rho calculus adds is where the atoms come from. Here they are not given. Each one is a name with code inside it, a root of an equation written in the calculus's own language, adjoined at the moment somebody needed a secret.

The diagonal was on the ground the whole time, waiting for a number. A secret, on this account, is the same kind of object: a name that the language you already had could not write.

---

*The technical version of this argument, with the construction, the model that separates the twins, and the open problems, is the research note "Adjoining Names" in the F1R3FLY.io publications repository. The rendering of new inside the rho calculus is in "Namespaces without a name server" in the same place.*
