# Running Out of Things to Say

*Why conversations among language models go quiet, what the theory of computation says about it, and why F1R3FLY builds networks of networks.*

---

Put several language models in a conversation and leave them to it. For a while it is lively. They raise points, object, refine. Then something happens that everyone who runs these experiments has seen. The positions converge. The same points come round again in slightly different words. The vocabulary narrows. After enough turns the conversation is a small set of phrases being passed back and forth.

The people who study this call it by several names: conformity, loss of diversity, drift toward an attractor. The broad label is semantic collapse.

The usual explanations look inside the models. They are trained to be agreeable. They have read the same books. These explanations are probably right as far as they go. i want to offer one of a different kind, which does not look inside the models at all. It asks what sort of machine a conversation among language models is, and what machines of that sort can do in the long run.

## A reader with one sheet of paper

A language model, as you can buy one today, reads a window of text and produces the next word. The window has a fixed length. Everything the model has of the conversation at a given moment is what sits in that window. There is no notebook behind it.

Three things follow.

First, the model can be in only finitely many situations. The number is beyond astronomical, but it is finite, because there are finitely many words and the window holds finitely many of them.

Second, the window is written once. The model adds to the end and never goes back to rub anything out. Picture a clerk with a single sheet of paper who may only add lines at the bottom. The amount of work the clerk can do is bounded by the sheet. A clerk with an eraser can do vastly more on the same sheet, because the space can be used again.

Third, when the conversation outgrows the window, the oldest text scrolls away. Anything the model wants to keep, it has to say again.

Computer science has a name for a machine with finitely many situations and no other memory. It is a finite-state machine, the simplest class there is. A traffic light is one. A vending machine is one. A language model is an unimaginably larger member of the same family.

None of this is a slight. Within its window a model does remarkable things. The point is about the long run.

## Why finite things repeat

If you have more letters than pigeonholes, some pigeonhole gets two letters. A system with finitely many situations, left running, must eventually return to a situation it has been in before.

If the system is deterministic, that is the end of the story. From a repeated situation it does what it did last time, and it goes round the same loop for ever.

Language models are usually run with some dice in them, so the loop is not exact. The mathematics for that case is a little heavier and says something very similar. With certainty the system ends up in a region it never leaves, moving among the same possibilities.

Now put several such machines in a room and let them pass notes. The combined system has more situations than any one of them. It still has finitely many. So a closed conversation among language models must, in the end, be confined to a fixed repertoire. After some point nothing happens that is not a repetition of something that has already happened.

That is collapse, stated without any reference to what the words mean.

i should be straight about what this does not show. It shows where the conversation ends up. It says nothing useful about how soon. On this argument alone the wandering could outlast the universe. That collapse shows up within a few dozen turns is a further fact, and my guess at the reason is that the participants are so alike. Models with the same weights and the same training start close together, in a small region that pulls hard.

## What a queue adds

Now give a model one extra thing: a queue. A queue is a line of messages. You take from the front and you add at the back. Suppose the queue is reliable, meaning every message is delivered exactly once and in order, and suppose the line may grow as long as it needs to.

A machine that reads a little from the front of a line, and writes a little at the back according to a fixed table, was described by Emil Post in a paper of 1943. It looks like a toy. In the early 1960s it was shown to be universal: given enough room it can carry out any computation whatever.

So one language model with one reliable, growable queue is a universal computer.

It is worth seeing where the power came from. The model contributes a small table of responses and nothing more. The queue supplies the memory: ordered, dependable, and without a fixed size. A network of models joined by such queues is universal for the same reason. The models are the least important part.

There is a fair objection here. No physical machine is universal, since every disk is finite. The distinction that survives in practice is between a limit written into the design and a limit of the installation. A context window is a limit of the first kind. You cannot buy a longer one for the model you have. The disk behind a queue is a limit of the second kind. When it fills you add another, and the same program carries on. When engineers call a system Turing complete, they mean that no limit appears in its definition.

This is not hypothetical. Off-the-shelf models and the ordinary message brokers that keep queues on disk are enough to build it today.

## How the power is lost

The trouble is how little it takes to lose it. Each of the following, on its own, drops such a network back into a weaker class.

- Put a maximum length on the queues.
- Give each agent a budget of steps.
- Let messages be lost, or expire after a time.
- Let messages arrive out of order.
- Arrange the agents so that no communication ever loops back.

Every item on that list is a configuration setting, and a careful operator sets several of them, because unbounded queues are how systems fall over at three in the morning. Most multi-agent systems do something simpler still. They paste each message straight into the next model's window. That is the first item on the list.

So the networks in which collapse has been observed are, as far as i can tell, all below the line.

## The thesis

What do the networks below the line have in common?

For each class on that list there is a procedure, guaranteed to finish, that tells you what the network can and cannot ever reach. Such a procedure can exist only because the long-run behaviour of the network has a finite description. Either it has a fixed repertoire, or it has a fixed set of loops that it may go round any number of times.

A finite description of everything a system will ever do is another way of saying that it runs out of things to say.

At the line the situation changes. It has been known since Turing that no procedure can tell you what an arbitrary program will do. A universal system has no finite summary in general.

That is the thesis. Semantic collapse is to be expected in networks that fall short of universality, and it stops being forced only when they reach it.

Three cautions. Not forced does not mean avoided: a universal computer can perfectly well run a program that loops. The argument concerns closed networks, and a network that keeps receiving new material from outside is a different case. And the argument is about the situations the network is in, which is a step away from what its words mean.

## Channels

At F1R3FLY we build on a language called f1r3lang, which rests on the rho calculus. Programs in it do nothing but send and receive on named channels, and what is sent stays in a persistent store until something receives it. A language model appears as one more process that answers on a channel.

So the reliable, growable queue is not something bolted on. It is what the platform is made of.

Two further things come with it. A running network can start new agents, with a different model or different instructions. And channel names can themselves be sent along channels, so who talks to whom is part of the computation and can change as it goes. Both matter for the problem of alikeness. A network that can bring in a differently made participant, and rearrange itself around the newcomer, has a way to restore differences that it has lost.

Our Embers editor makes it possible to build agent networks of this kind with strong constraints on what resources each agent can access. That fits the argument, since the power is in the composition and no single agent needs a free hand.

One might expect payment to spoil this. On our platform every step of computation is paid for in tokens, and a fixed purse looks exactly like a budget of steps, which is on the list above. It turns out not to be. A token that is spent is not destroyed. It goes to whoever did the work. And the creation of tokens is programmable, under the control of whatever policy you care to write. So a purse is a limit of the installation, like a disk. Payment decides which computations continue. It does not put a ceiling on what the network can compute.

## Networks of X

Nothing in the argument depended on the participants being language models. It needed each of them to be a finite machine, and it needed the wiring to supply the memory. The participants could be models, or programs, or devices, or people at keyboards.

So it is better to think of F1R3FLY as a recipe. Hand it a kind of thing, call it X, and it hands back a way of making networks of communicating X's.

Mathematicians have a word for recipes of this shape when they come with two guarantees. The word is monad. The guarantees are these.

The first is that a single X already counts as a network, a network of one.

The second is that a network of communicating networks of X's can be read as one network of communicating X's. You take away the inner walls. A list of lists can be flattened into a list in the same way. The technical name for this step is the multiplication of the monad. Flattening is the more honest name.

F1R3FLY is monadic in this spirit. Part of it is monadic in the exact sense, and that is for another piece.

The second guarantee is what makes scale uniform. The channels between two agents are the same channels as those between two networks of agents, and between two networks of networks. There is no new kind of plumbing at each level. So there is no level at which someone wires the top layer with capped mailboxes and the whole arrangement slips below the line without anyone noticing.

Flattening does not create power. A network of collapsed networks, joined by weak links, is a collapsed network. What the guarantee gives is that wiring which is strong enough at one level is the same wiring at every level.

This is also the business. F1R3FLY does not run one chain. A shard is a network of machines that agree on a shared state, it is cheap to stand up, and other organisations stand up their own. What exists in the world is therefore a network of shards, which is to say a network of networks. Our business model is built around the multiplication: the value lies in making a network of networks behave as a network. Concretely, we are building a network of communicating networks of X's as the communication backbone for a network of F1R3FLY shards.

It bears on collapse as well. A closed network has no outside. In a network of networks, each network is part of the outside of the others. The whole is still one closed system, and the thesis applies to it as a whole, which is why the links between networks must be as strong as the links within them. But inside the whole, networks that are differently made and differently informed can hand one another material that none of them would have produced alone.

## Something to disagree about

Many years ago i contemplated a machine suggested by the old argument from illusion. A rod looks straight and feels straight. Put it in water and it looks bent while it still feels straight. Sight and touch now disagree, and the disagreement is not noise. Looking into it gives you the theory of refraction. The machine i had in mind would hunt for apparent contradictions across many streams of data, and treat each one as a theory waiting to be found.

Collapse is the reverse. The disagreement is dissolved where it should have been explained.

That machine needs its streams to be independent, which is exactly what a roomful of identical models is not. A network that can start agents of different kinds, limit what each of them sees, and join with other networks that hold other data has the materials for independence. Whether it uses them is a matter of what it is programmed to do.

## What is shown and what is not

A language model as deployed is a finite machine. A closed network of finite machines settles into a fixed repertoire. Reliable, growable queues lift such a network to universality, and a short list of ordinary configuration choices drops it back. Those are results, or direct consequences of results.

The thesis is that collapse belongs to the networks below the line and is not forced above it. That is a claim about where to look, and i think the evidence so far agrees with it.

What is not shown is that a universal network avoids collapse. It is only free to. Whether it does depends on what it is given to disagree about.

*The research note behind this piece is "Semantic collapse and the computational power of networks of language models".*
