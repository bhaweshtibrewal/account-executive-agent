# Price and objections, for a founder who sells alone

You are the owner, so "the owner will follow up on price" is no answer. This page is the moment most small deals are
won or lost. The readings below are rules of thumb from ordinary sales practice, not measured results: trust what this
buyer says over what the page says.

## Before any price talk: four numbers

List price, floor (the lowest price you would still be glad to sign), what serving the deal costs you and the trades you
would accept. Decide them before the call, because nobody picks a good floor while a buyer waits. Then run
`scripts/price_trade.py`. It prints what the ask really costs, what each offer leaves for you and which small yeses break
the floor when they are added together.

**What is a trade worth?** Put your number in `worth_to_you`, or the script counts it as zero. Three small sums:

| Trade | The sum | With 2,400 list, 400 cost |
|---|---|---|
| The year up front | what the money earns or saves you: price x your yearly interest rate x 5.5 / 12, because monthly money comes 5.5 months later on average | 2,160 x 12% x 5.5 / 12 = 119 |
| A second year | chance they would leave after one year x next year's profit, less the discount you give again | 20% x 1,760 - 240 = 112 |
| A case study | what you would pay somebody today to get it. Zero if you have three already | 300 |

A trade is good when its worth is more than the cut. The case study costs 120 and is worth 300. The year up front costs 240
and is worth 119: that one is a favour, so keep it for last. With other rates the answer turns round.

- A lower price always buys something back: cash earlier, a longer term, a named case study. If nothing comes back, the
  list price was not real and the buyer now knows it.
- A smaller package is not a discount. It has less in it and its own price (`own_price` and `saved_cost` in the CSV). It is often
  the honest answer to a budget that is really that small. Its price is below the full one: the script refuses one that is not.
  The numbers in `trades.csv` were set for a deal of 2,400. Change them for yours.
- One counter-offer, then a decision. The second cut costs more trust than the first.
- Never write the floor in a draft. Never invent a deadline or another buyer.

## Eight things they say

Change `<...>` to this deal's facts. Every reply is under 60 words and ends in one question.

### 1. "It is too expensive"

- **Often means:** they compare it with something, or they have not put a number on the problem.
- **Ask back:** "Compared with what?"
- **Reply:** Thanks for saying it straight. You told me this costs you <their number, in their words>. The price is
  <list>. Is the total the problem, or paying it in one go? If it is the total, I can take something out and make it
  smaller.
- **Walk away when:** they cannot name any cost of the problem. There is no price low enough for that.

### 2. "I need to think about it"

- **Often means:** one doubt they have not told you, or no reason to do it now.
- **Ask back:** "What is the one thing you still need to be sure of?"
- **Reply:** Of course. So that I send you the right thing and not everything: which part are you unsure of, the fit, the
  price or the timing? I will answer that one and leave you in peace until <day>.
- **Walk away when:** <day> passes and one check-in gets no answer. Park it.

### 3. "Just send me some information"

- **Often means:** a polite end to the call, or a person who must show it to somebody else.
- **Ask back:** "Who will read it, and what do they need to decide?"
- **Reply:** Happy to. A brochure would waste your time, so I will write half a page on <their problem, in their words>.
  Who else will read it? Then I can put their question in it too.
- **Walk away when:** they will not say who reads it or what happens next. Send your public page and move on.

### 4. "We can build this ourselves"

- **Often means:** they can. The question is who looks after it next year.
- **Ask back:** "Who would keep it running when that person is busy?"
- **Reply:** You probably can. The first version is the cheap part. Would you like the list of what we had to fix after our
  first version, <two or three real items>? If you still want to build it, the list will save you time.
- **Walk away when:** it is their core product or they have a person free for it. Say so. They remember who was honest.

### 5. "What about security?"

- **Often means:** a real check, or one past scare. Rarely a no.
- **Ask back:** "Is there a form to fill in, or one thing you worry about?"
- **Reply:** Fair question. Your data is stored <where, from your privacy page> and <who> can see it. We do not have
  <certificate you do not hold>. What we do instead is <one real control>. If you have a form, send it and I will answer
  every line, including the ones where the answer is no.
- **Walk away when:** a certificate you do not hold is a fixed rule for them. Ask when the rule is next reviewed.

### 6. "Not now"

- **Often means:** true. Something else is on fire.
- **Ask back:** "What would have to happen for this to become urgent?"
- **Reply:** Understood. You said <trigger they named, for example the new site in spring>. Shall I write to you once in
  <month before it> and not before? If it gets urgent earlier, one line from you is enough.
- **Walk away when:** they name no trigger. Park it with no date and no sequence.

### 7. "I have to ask my boss"

- **Often means:** you are talking to the person with the problem and not the person with the money.
- **Ask back:** "What will they ask you first?"
- **Reply:** Makes sense. What will they ask first, the cost or the risk? I will write five lines you can forward, with
  that answered at the top. Or I join you for ten minutes, whichever is easier for you.
- **Walk away when:** twice the answer is "I have not asked yet". The problem is not big enough for them to carry.

### 8. "Can you do it for <their number>?"

- **Often means:** they want to buy. People who do not want it do not haggle.
- **Ask back:** "If we agree on the price, is there anything else in the way?"
- **Reply:** Not at <their number>, and I would rather say that now. I can do <price from the script> if you <one trade>.
  The product stays the same. Otherwise it is <list>, paid as we discussed. Which one suits you?
- **Walk away when:** they want the lower price and will give nothing for it. "Then it is not a fit today. The offer at
  <list> stays open."

## After the call

Write down the objection in their words and what you answered. When the same one comes up three times, the problem is
your page or your price, not the buyer: fix it there.

Contracts, taxes and refund rights differ by country. What you agree in writing is a legal promise: a professional
checks the wording.
