# Round six: Polymarket US only

*Begun 18 November 2026, 14:38 UTC, on the owner's instruction: "keep
looking ... look exclusively at Polymarket US for alpha that we can
extract". Sections 1 and 2 are a second reading of what was already on
disk, and a fresh look at the exchange. That is exploration: it can
suggest, and it proves nothing. Sections 3 and 4 fix two new paper tests
before any of their data exist. No order has been placed and no key was
used.*

## 1. Where the last round left things

Four paper tests ended this morning and none passed (`README.md`). Two
things in them were worth a second look.

- The reward orders before games (test R1) lost money, and nearly all of
  the loss was the ITF tennis tour. Somebody was on the other side of
  those fills and was right. Who, and can it be followed?
- One programme in that test did what the idea said it would: UTR tennis.
  It had been named in advance only as half of an account, so it counted
  for nothing. It is where a new test can start.

And one thing had never been done: reading the exchange's reward rules as
filed with its regulator against what is actually resting in its books,
market by market, to see who collects the rewards and how.

## 2. What the second reading found

### The ITF loss, taken apart

**The trading before an ITF match says who wins.** For each game of test
R1, add up the trading that hit the paper orders: contracts bought minus
contracts sold. Then take one contract in that direction at the last
middle of the book before the start, and hold it to the result.

| Programme | Games with trading | One contract with the flow made | t | Dates ahead |
|---|---:|---:|---:|---|
| ITF tennis | 1,108 | +4.25¢ | 3.59 | 7 of 7 |
| Table tennis | 976 | −0.87¢ | −0.57 | 3 of 7 |
| ATP and WTA | 339 | −3.38¢ | −1.41 | 2 of 7 |
| E-sports | 253 | −1.77¢ | −0.63 | 3 of 7 |
| UTR tennis | 188 | −2.22¢ | −0.70 | 3 of 7 |

Against the first price seen it is 5.8¢ (t 4.5). The price itself moved
only 1.6¢ with the flow. So in ITF, and nowhere else, the people who trade
before the match know something the price does not take in. That is what
the paper orders were losing to.

**Part of it is not "before the match" at all.** The exchange's own record
of each market carries the time the game started. For most sports it
agrees with the start time the recorder was given. For ITF it does not:

| Programme | Games with trading | The exchange's game start is more than 10 minutes before the listed start |
|---|---:|---:|
| ITF tennis | 1,109 | 23.5% |
| Darts | 60 | 26.7% |
| UTR tennis | 190 | 3.2% |
| Tennis doubles | 79 | 2.5% |
| E-sports | 253 | 2.4% |
| ATP and WTA | 339 | 0.0% |
| Table tennis | 985 | 0.0% |

In all but one of those 261 ITF games the game-start field is a
placeholder (midnight) and the listed start kept being moved. In one in
seven of them the market's last trade came *before* the start the recorder
was working to: the match was over. The paper orders were resting through play, at prices from
before it, against people watching the score.

Split that way, test R1's ITF account at 100 contracts a side looks like
this:

| ITF games | Games | Reward | Fills, held to the result | The same at the price before the start | Net |
|---|---:|---:|---:|---:|---:|
| Start time cannot be trusted | 560 | $1,176 | −$2,407 | −$244 | −$1,231 |
| Start time agrees | 1,066 | $689 | −$1,487 | −$395 | −$798 |

So the mis-timed games are the worse half, about 12¢ lost on every
contract filled. But the other half loses too. And in the games whose
start time agrees, trading with the flow still made 3.8¢ a contract
(847 games, t 2.7).

**It is real, and it is not worth following as a buyer.** Somebody taking
the flow's side pays half the spread and the fee. The fee is 0.095 × price
× (1 − price), about 2¢ to 2.4¢ a contract through the middle of the price
range, where the effect is. That leaves about a cent, on one week, found
after the fact. It is written down here and not made into a test.

What it does give is a reason never to rest orders in ITF again, and a
reason to trust a programme where this does not happen.

### UTR: the programme where the arithmetic held

Test R1's rules, unchanged, on UTR games alone, all 486 of them:

| Contracts a side | Reward after the $1 minimum | Fills, held to the result | Net | A game | z by date | Dates ahead |
|---:|---:|---:|---:|---:|---:|---|
| 100 | $585 | −$227 | +$358 | $0.74 | 1.94 | 6 of 7 |
| 250 | $1,323 | −$234 | +$1,089 | $2.24 | 2.97 | 7 of 7 |
| 500 | $1,666 | −$206 | +$1,460 | $3.00 | 2.15 | 6 of 7 |

The pool is $10 a match. At 100 contracts the paper order held 27% of the
score, so other people are already resting there and collecting; they have
been since the programme began on 8 October. Few people trade UTR before
the match: 5,400 contracts hit the paper orders in a week, against 76,000
in ITF. About 23 UTR matches were in their six hours at any moment, 54 at
most, with about $97 resting in each for every 100 contracts.

This is one week, and UTR was picked out after seeing it. Section 3 tests
it on games that have not been played.

### How the reward formula treats the top of the book

The filed rules (`docs/09_sports_rewards.md`, section 9) score a side like
this: walk from the best price outwards until the target size is reached;
every order on the way scores its size times the discount factor raised
to the number of ticks from the best price; a participant's share of the
side is its score over everybody's. The discount factor is 0.3 to 0.5 in
most programmes.

Two consequences I had not drawn.

- **One tick is worth more than three times the size.** An order one tick
  behind the best price scores 30% to 50% of what it would at the best
  price. Test R1 put its orders at the first price with 20 of other
  people's contracts behind it, because "a tenth of a contract at the best
  price ... is not a price anybody stands behind" (`docs/09`, section 5,
  rule 3). So wherever a tenth of a contract stood at the best price, the
  paper order stood a tick behind it and gave away most of its score.
- **Those tenths of a contract are not noise. They are how the reward is
  collected.** Somebody rests the target size far from the price, where it
  will never trade and scores next to nothing, and a tenth of a contract
  at the best price, which then holds nearly all of the side's score. In
  the gold market on 13 November at 15:33 UTC the best bid was a tenth of
  a contract at 62¢ and the next bid was 5,000 contracts at 51¢. By the
  formula the tenth of a contract held 92% of the bid side.

The amended rules in force from today name "placing quotes with no bona
fide intent to trade" as gaming and let the exchange cap a reward at a
share of what the account itself trades. Both are aimed at exactly this.
No cap is published yet. An order of real size at the best price is the
opposite case: it is the thing the programme says it pays for.

### The reward schedule on 18 November

Read at 15:04 UTC: 54,716 markets, and outside the games 88 daily
programmes. What stands out for a small account:

**Programmes that are one market.** Their pool belongs to that market
whatever the exchange means by "shared across a programme's markets"
(`docs/08_rewards.md`, section 4).

| Market, listed afresh each day | Pool a day | Target size | Maximum spread | Who is there |
|---|---:|---:|---:|---|
| Gold up or down | $1,000 | 5,000 | 3¢ | two or three firms, 5,000 to 15,000 contracts a side |
| Silver up or down | $750 | 3,000 | 3¢ | the same |
| Bitcoin up or down | $400 | 10,000 | 3¢ | not enough: see below |
| Ether, Solana, XRP up or down | $150 | 2,000 | 5¢ | not enough on two of three |

**Books that are paying nobody.** A programme with a maximum spread pays
a second only if both sides hold the target size at prices no more than
twice that spread apart. At 15:06 to 15:15 UTC today:

- gold had no bid at all (7,315 contracts offered at 3¢): not paid;
- Bitcoin reached its 10,000 at 13¢ on the bid and 32¢ on the offer, 19¢
  apart where 6¢ is allowed: not paid;
- Solana and XRP reached theirs at prices 18¢ and 22¢ apart, where 10¢ is
  allowed: not paid;
- silver had no bid either: not paid;
- Ether qualified.

In the three-hourly snapshots of the last week the gold and silver books
qualified at 71% and 73% of the readings.

**What a small order at the best price would hold there.** In the same
snapshots, 100 contracts joining the best bid of the gold market would
have held 3% of the bid side at the median, and 13% on average, because
now and then the firms stand a tick or more behind and the best price is
almost empty. Those are also the moments when it is most dangerous to be
there. Section 4 measures both.

**The size game, which a small account cannot play.** On long shots the
best offer is 1¢ and nobody can better it, so the score goes by size
alone. In the futures on the NFL and NBA champions somebody offers 200,000
to 350,000 contracts at 1¢ or 2¢ on one long shot after another.

**A market that was decided three days ago and still pays.** The Rugby
League World Cup final was played on 15 November: Australia 32, New
Zealand 12. On 18 November the two markets on the winner were still open
(they are listed to 30 November) and their programme still pays $600 a
day between them, with no maximum spread. There is a bid of 164,495
contracts at 99¢ on Australia and an offer of 164,193 at 1¢ on New
Zealand. That is about $325,000 resting where it cannot lose, for up to
$600 a day, 0.18% a day. A late-comer gets the same 0.18% on whatever it
adds, for as long as the market stays open.

It is small. But it is the one place found where the reward can be
collected with no risk from the market at all, which makes it the cleanest
way to learn the thing no paper test can show: whether the exchange pays
what its formula says (section 5).

## 3. Test R2: resting orders before UTR matches

**Fixed at 15:27 UTC on 18 November 2026, before any game it counts had
entered its six hours.**

The recorder of test R1 is started again as it was. Its rules are those of
`docs/09_sports_rewards.md`, section 5, and are not changed. From the same
readings of each order book it now keeps a second paper account beside the
first, which differs in one thing only:

- **first account** (`state/us-rewards`): each order rests at the first
  price, counting from the best, by which other people's orders add up to
  20 contracts. This is rule 3 of test R1.
- **second account** (`state/us-rewards-top`): each order rests at the
  best price itself, whatever rests there.

Everything else is the same for both: six hours before the listed start
until ten minutes before it; a reading about every two minutes; nothing
rests if the two prices are more than 10¢ apart; the reward by the
published formula with our order in the book; under $1 for a market and a
US date counts as nothing; a fill whenever the running totals say an order
at our price could have been traded against, with us first in line; fills
held to the result; a called-off game pays what it settled at and earns
nothing.

**Two accounts are judged**, both on UTR games only (the programme
`utr_moneyline_day_of`), and only on games whose listed start is on or
after 19 November 2026, US Eastern time:

- **R2-utr**: the first account at 250 contracts a side. This is last
  week's UTR result asked again of new games. 250 is the size at which
  last week's result was clearest, which is a choice made after seeing
  it; that is why it has to be shown again.
- **R2-top**: the second account at 100 contracts a side. This is new. It
  asks whether standing at the best price, as the formula rewards, pays
  for the extra fills it invites.

**The bar, for each.** A game is judged once it started more than 12
hours ago and its settlement is on file. When at least 800 UTR games on
at least 12 US dates have been judged:

> The account passes if its mean net result per game (reward after the $1
> minimum, plus fills at settlement) is above zero with z ≥ 3, each US
> date counting as one observation.

There is one look at the verdict, at the first check-in after both
numbers are reached. Earlier looks are written down and decide nothing.
Every other programme and every other order size is recorded and
described, and judged by nobody.

**What a pass would be worth, and what it would not.** At 250 contracts a
side last week's games made about $155 a day on paper with about $5,600
resting on average. A pass would say the formula's arithmetic holds for
UTR over three weeks. It would not say the exchange pays the formula. It
would not say the programme will still be there, uncapped, in a month.

**The start-time fault.** In UTR the listed start was wrong in 44 games of
486 last week, and those 44 lost $108 at 100 contracts a side. The rule is
not changed to dodge them: a real order could not have known. They are in
the judged account.

## 4. Test G1: small orders at the best prices of the single-market programmes

**Fixed at 15:27 UTC on 18 November 2026, before the first market it
counts had opened.**

A new recorder, `kht us-top` (`src/kht/trading/us_top.py`,
`state/us-top/`), reads the whole book of each daily up-or-down market
(gold, silver, Bitcoin, Ether, Solana, XRP) every thirty seconds, which is
as often as the public book changes, with the running totals of trading.
It decides nothing. The rule is applied afterwards by
`scripts/us_top_score.py`, and is `src/kht/trading/top_rule.py`:

1. **When anything rests.** At a reading, only if the market is open, the
   book as read qualifies for its reward without us (both sides hold the
   target size, at prices no more than twice the maximum spread apart),
   and the best bid and best offer are at most three ticks apart.
2. **Where.** One order at the best bid and one at the best offer, as
   read. A price is never improved and never crossed.
3. **How much.** 100 contracts a side is the size that is judged. 25, 50,
   250 and 500 are followed beside it. The account never holds more than
   its order size either way: what it already holds is taken off its bid,
   and what it already owes is taken off its offer.
4. **Fills.** Between two readings: if contracts traded, and their average
   price, a newer last trade or a new low was at or below our bid, the bid
   is filled for as many contracts as traded, up to its size; likewise the
   offer, with the high. If other people's offers now stand at our bid or
   below, the bid is filled for their size. This puts us first in line
   and sends all the trading through us. It is the fill rule of test R1.
5. **Reward.** By the filed formula, with our orders in the book: for each
   second the book qualifies, our share of each side's score, halved and
   summed; divided by the seconds the market was open; times the pool. A
   reading stands for the time to the next one, at most 60 seconds. Under
   $1 for a market and a day counts as nothing.
6. **What a fill is worth.** Held to settlement, or closed by the opposite
   fill. No fee, since a resting order pays none.

**One account is judged: gold and silver together, 100 contracts a side.**
A market-day counts if it was recorded whole: first read within 15 minutes
of the start of its window, read at least 85% of the half minutes it was
open, and seen to close. Only markets whose window starts after 15:27 UTC
on 18 November count.

**The bar.** When at least 10 market-days on at least 6 dates have been
recorded whole and settled:

> The account passes if its net result (reward after the $1 minimum, plus
> what the fills made) averages at least $20 a market-day, with t ≥ 3,
> each market-day counting as one observation.

One look, at the first check-in after both numbers are reached. The four
coins are recorded and described, and so is what the same orders would
have been paid under a cap of 100%, 50% and 10% of what they traded.

**Why $20.** 100 contracts a side ties up about $100 a market. Below $20 a
day on that, the risk of being the order at the front of a fast market is
not being paid for.

**What is already known against it.**

- **The good seconds are the dangerous ones.** The order holds most of a
  side's score exactly when the firms have stepped back from the best
  price. They step back when the price is moving.
- **A thirty-second book.** A real order at the best price can be traded
  against at any moment. The paper account sees the totals move only
  every half minute, and follows the best price only that often. The fill
  rule is unkind to make up for it. It may not be unkind enough.
- **Rule 1 is also the weakness.** The account rests only while others
  make the book qualify. If they see a small order collecting beside them
  they can stand at the best price themselves, and the share falls to a
  few percent.
- **The exchange can cap it.** Under a cap an order that is seldom traded
  against is paid little. That is reported with the result.

## 4b. Test Q1: the last tick of a side nobody is standing on

**Fixed at 16:51 UTC on 18 November 2026, after a look at fifty minutes of
the new recorder's first run and before any market it counts had opened.**

**What was seen.** From 15:29 to 16:20 UTC today the gold market had no
bid at all. Gold was 2.8% under its price to beat, "up" was offered at 3¢
for 5,800 to 7,300 contracts, and people were buying it there a few
hundred at a time. A book with a maximum spread pays nobody while one side
is short of the target size, so for that time the $1,000 pool was paying
nobody. One order would have changed that: a bid for the target size,
5,000 contracts, at 1¢. It costs $50 if all of it is sold to. The bid side
would then hold the target, three cents from the offers where six are
allowed, and the whole score of the bid side, which is half of what each
second pays, would belong to that order. By the formula that is $18 for
those fifty minutes. Nobody sold a contract at 1¢ in them.

**The rule** (`last_tick` in `src/kht/trading/top_rule.py`), applied by
the same script to the same recordings as test G1:

1. **When.** At a reading, if the market is open and the book as read
   does *not* qualify: if the bid side holds less than the target size,
   and a bid for the target size at 1¢ would make the book qualify, that
   bid rests until the next reading. Likewise an offer for the target
   size at 99¢ when it is the offer side that is short. While the book
   qualifies as it is, nothing rests.
2. **How much.** Always the target size. Once the account has bought the
   target size at 1¢ in a market, it rests no more bids there, and the
   same for offers at 99¢. So one side of one market can cost at most a
   little under twice the target size times one cent: $100 in gold, $60
   in silver.
3. **Fills, reward, the $1 minimum, what a fill is worth:** rules 4 to 6
   of test G1, unchanged. A contract bought at 1¢ is held to settlement:
   it loses the cent, or it pays a dollar.

**One account is judged: gold and silver together.** The four coins are
described. A market-day counts as in test G1, and only markets whose
window starts after 16:51 UTC on 18 November count.

**The bar.** When at least 10 market-days on at least 6 dates have been
recorded whole and settled:

> The account passes if its net result averages at least $20 a
> market-day, its fills have cost at most a quarter of its reward, and it
> earned a reward on at least 4 of the market-days.

One look. There is no t in this bar. What the rule can lose is fixed by
its construction, so the question is not luck. It is whether the
situation comes back often enough to matter.

**What is already known against it.**

- **Anybody can do it, and the firms already there can do it bigger.**
  It pays only while they do not bother to bid a cent. The day they do,
  the side is shared by size, and 100,000 contracts at 1¢ cost them
  $1,000 at most.
- **It is the kind of order a cap is for.** It is a real order and it is
  filled whenever somebody sells at a cent. But it is seldom filled, and
  under a cap at a share of executed volume an order that is seldom
  filled earns little.
- **The formula is taken at its word,** here as everywhere.

**Added on 18 November at 21:46 UTC, from the first afternoon's
recording, which does not count: it has been tried, and it lost.** At
17:00:00 UTC, eight minutes after this section was pushed, somebody
placed a bid for 5,010 contracts at 1¢ in the gold market, which had
shown no bid at any reading since 15:06. It was sold to a few contracts
at a time
from 17:12. By 17:31 that had taken it under the target size, so the book
stopped qualifying again. Between 17:49:30 and 17:50:00 the rest of it,
4,870 contracts, was sold to in one go. By the formula the bid had earned
about $11, for the 31 minutes in which it made the book qualify. It had
paid $50. Nobody bid again for the rest of the day, and the silver market
had no bid all afternoon.

Why it was sold to is plain once seen. Selling 5,000 contracts at 1¢ into
such a bid earns $50 by the evening on $4,950 put up, with nothing to
fear short of gold rising 2.8% in four hours. Anyone with idle money
takes that. The bid has to rest for about two and a quarter hours to earn
its $50 back, and this one lasted fifty minutes.

**This changes what a pass would mean.** The paper order is not in the
book, so nobody can sell to it. It is counted as traded against only when
somebody else's order at 1¢ is, as happened today. On a day when nobody
else bids, the paper order rests for hours and is never taken, which a
real one would not be allowed to do. So the judged figure is too kind,
and I now expect the real order to lose. The rule and the bar stay as
they were fixed. Beside the judged figure the scoring script now reports
what the result would be if each order were sold to in full fifty minutes
after it first rested, as the one real order seen so far was. That figure
is described and judges nothing.

Whether the bid's appearing eight minutes after this section was made
public is chance, I cannot tell. Its size, the target plus ten, and its
time, the stroke of the hour, look like a program that was already
running. If it was not chance, then whatever this repository finds is
known to others the moment it is pushed. Whether the repository stays
public is the owner's decision.

## 4c. Test K1: small orders at the best prices of the earnings markets

**Fixed at 17:19 UTC on 18 November 2026, after reading the books of the
first such markets twice today (15:05 and 17:09 UTC) and before any event
it counts was listed.**

**What they are.** Since 16 November the exchange lists markets on a
company's quarterly figures two or three days before the company reports:
"Will Intuit report earnings per share above $2.46?", and brackets on
figures such as sales growth. Target reported on 18 November; Walmart,
Williams-Sonoma and Intuit report on the 19th. Their reward programme
(`kpic`) is two days old and pays **$250 a day for each event, for a
target size of 500 contracts**, with a maximum spread of 6¢. For its
target size it is the largest pool on the exchange: the gold market pays
$1,000 a day for 5,000 contracts.

**What was seen.** At 15:05 UTC only 6 of 27 such books qualified. By
17:09 UTC 19 of the 22 still open did: firms had arrived and were resting
575 to 6,500 contracts a side, a cent apart in most. Almost nobody trades
there (10, 2,664 and 1,189 contracts in two days in the three markets
below). Three of the seven events are a single market, which is where a
pool can be counted without guessing how it is shared:

| Event of one market | Best bid and offer at 17:09 UTC | What 100 contracts at those prices would hold | By the formula, a day |
|---|---|---:|---:|
| Intuit, earnings per share | 4,605 at 90¢, 6,571 at 91¢ | 1.8% | $4.50 |
| Walmart, earnings per share | 1,429 at 63¢, 1,391 at 64¢ | 6.6% | $16.50 |
| Williams-Sonoma, earnings per share | 1,016 at 77¢, 1,522 at 78¢ | 7.6% | $19 |

**The danger is the report itself.** The price goes to nothing or to a
dollar the moment the figure is out, and an order still resting is taken
by whoever reads the release first. The time of the report is known in
advance, so the rule leaves before it.

**The rule.** A second copy of the recorder of test G1
(`kht us-top --programmes kpic`, `state/us-kpi/`) reads the whole book of
every earnings market each half minute. `scripts/us_kpi_score.py` applies:

1. **Rules 1 to 4 of test G1, unchanged** (`top_rule.py`): orders rest
   only while the book qualifies without us and its best prices are at
   most three ticks apart; one order at the best bid and one at the best
   offer; 100 contracts a side is judged and the account never holds more
   than that either way; the same fills.
2. **The cut-off.** Nothing rests from 15:00 US Eastern on the day of the
   report if the market's own text says the company reports "after the
   market close", and from midnight US Eastern at the start of that day
   otherwise. The day is in the market's name.
3. **Closing.** At the first reading at or after the cut-off, what the
   account holds is sold to the bids as read, or bought back from the
   offers, as far down the book as it takes, and pays the fee of somebody
   who takes a price (0.095 × price × (1 − price) a contract). What
   cannot be closed is held to the result.
4. **Reward.** By the filed formula with our orders in the book. Each
   second our orders rest in a qualifying book earns the pool divided by
   86,400, times our share of the score. A reading stands for the time to
   the next, at most 60 seconds. Under $1 for a market and a UTC day
   counts as nothing.

**One account is judged: events that are one market, 100 contracts a
side.** An event is one company, one figure and one report date, as the
market names give them. An event counts if it was listed at or after
18:00 UTC on 18 November 2026, first read within six hours of its
listing, read at least 85% of the half minutes from there to the cut-off,
and read again within ten minutes after the cut-off. The events of
19 November were listed before that and count for nothing.

**The bar.** When at least 12 such events on at least 5 report dates are
finished:

> The account passes if its net result (reward after the $1 minimum, plus
> what the fills and the closing made) averages at least $5 an event,
> with t ≥ 3, each event counting as one observation.

One look, at the first check-in after both numbers are reached. Events of
several markets are recorded and described with the pool divided evenly
between their markets, which is an assumption. So is every other order
size, and what the same orders would be paid under a cap.

**Why $5.** 100 contracts a side ties up about $100 for two days.

**What is already known against it.**

- **The firms were there within two days.** A late-comer of 100
  contracts holds 2% to 8% today, and that falls as more arrive.
- **Almost nothing trades.** Under a cap at a share of what an account
  itself trades, an order that is never traded against earns nothing.
- **The cut-off covers the scheduled report and nothing else.** A company
  can warn early, a figure can leak, a date can move.
- **"For each event" is the help page's word** ("Daily (per event)"), as
  it is for games. Nobody has been paid by it.
- **It may be slow.** Outside the reporting season few companies report.
  Twelve events of one market may take until late January. The recording
  job stops on 3 December as it stands; keeping it running for this test
  is a change to the job and not to the rule.

## 4d. Test D1: between a UTR match's listed start and its real one

**Fixed at 17:41 UTC on 18 November 2026, after a look at this afternoon's
books of matches that were waiting to start, and before any match it
counts.**

**Amended at 18:35 UTC the same day, before the recorder's first run in
the job and before any match that counts** (the first are those listed to
start on 19 November, US Eastern). Two clauses were changed, rules 1 and
5 below, and this is why. I ran the new recorder for 45 minutes into a
scratch folder (17:46 to 18:30 UTC, 19 matches, readings half a minute
apart, no errors) and saw something single looks had not shown: **while
a match waits, the exchange keeps moving its listed start forward, ten or
twenty minutes at a time, and once play begins it sets the start to about
the real one.** One match went 17:50, 18:10, 18:30, 18:40 in three
quarters of an hour and had still not begun.

As first written, rule 1 let orders rest only while "the listed start has
passed". With a start that keeps moving, that would have switched the
orders off each time the start was moved on and on again each time it
passed: about 17 minutes of resting in a wait of 45. That was never the
idea, which is the title of this section. Rule 1 now keeps the orders
through the wait, and stops only if the match is put off by more than
half an hour. Rule 5's second way of counting the reward is changed with
it, so that it does not credit the larger pool for time when the listing
itself said the match was still ahead.

The same 45 minutes showed where the orders of before the match go. In
five matches somebody had 340 to 1,190 contracts a side resting until the
listed start itself. Within half a minute of it they were gone, and they
did not come back when the start was moved on. What was left was a few
contracts. Two matches went from waiting to play while being read, 5 and
20 minutes after their first listed start. In both the listing showed
play at the first point or before it, and the book did not move for the
next half minute. None of this counts for the test.

That those orders leave at the listed start to the half minute can be
read two ways, and I cannot tell which is right. Their owners may not
trust the start time, which the listing's score would cure. Or they may
know that the reward stops there, in which case the wait earns less than
either way of counting below, or nothing.

**What was found this afternoon.**

- **The exchange publishes the score.** Its public listing of events
  carries, for tennis, what its data provider says of each match: being
  played or not, the set, the score to the point, and when that was last
  updated. It needs no key.
- **UTR matches do not start when they are listed to.** They are listed
  in groups with one start time and played one after another. In last
  week's recordings the last trade of a UTR match came 2.7 hours after
  its listed start at the median, and more than 3.7 hours after it in a
  quarter of them, where a match takes an hour or two. At 17:28 UTC
  today, 10 of the 19 UTR matches past their listed start were still
  listed as not started, 49 to 209 minutes after it.
- **In that stretch the book is nearly empty.** The people who rest
  orders before a match have taken them away at the listed start (test
  R2 itself leaves ten minutes before it). The people who make prices
  during play have not come. What is left is a contract or two at the
  best prices, and in four of the waiting matches somebody resting 250 or
  more a side, eleven to fourteen cents apart, who has had the same
  thought.
- **A reward pool is running through it, and I do not know which.** If
  the exchange counts "the six hours before the start" back from the
  real start, the stretch is the last part of that period: $10 a match,
  target size 250, maximum spread 7¢. If it counts "play" from the listed
  start, the stretch is the first part of play: $50 a match, target size
  500, maximum spread 6¢. Only an account's earnings record can say.

**The rule.** A new recorder, `kht us-live` (`src/kht/trading/us_live.py`,
`state/us-live/`), follows every UTR match from a quarter of an hour
before its listed start until its market closes. Every half minute it
writes down what the listing says of the match and the whole book.
`scripts/us_delay_score.py` applies:

1. **When anything rests.** From the first reading at which the market
   is open, the listed start has passed, and the listing says in so many
   words that the match has not started: period "NS", not being played,
   no score. From then on at every reading at which the listing still
   says so and the listed start, as it then stands, is past or no more
   than thirty minutes ahead. If the listing could not be read, or says
   anything else, nothing rests.
2. **Where and how much.** 500 contracts on each side, five cents either
   side of the middle of the best bid and best offer as read, rounded
   outwards to a cent (so ten or eleven cents apart). Only if both sides
   show a price and the best prices are at most three ticks apart. The
   account never holds more than 500 either way.
3. **Fills.** Rule 4 of test G1.
4. **Leaving.** From the first reading at which the listing shows play,
   nothing rests, and what was traded against is closed at the prices
   read, down the book and over the next readings if it takes them,
   paying the fee of somebody who takes a price. So on paper an order
   stands for up to half a minute after play shows. A real one would be
   gone in seconds.
5. **The reward, worked out both ways.** *As the six hours before:* $10,
   times the seconds our orders rest in a book that qualifies by that
   period's terms, times our share of the score, over 21,600 seconds. No
   $1 minimum is applied to it alone, because it would be added to what
   an account already resting before the listed start earns in the same
   market and period. *As play:* the seconds that are past the listed
   start as it stands at that reading are counted as play, $50 times the
   same by the terms of play, over the seconds from the first listed
   start to the market's close; the other seconds are counted as the six
   hours before, as above.

**One account is judged: 500 contracts a side, every UTR match listed to
start on or after 19 November 2026, US Eastern time.** A match counts if
it was read from its listed start (no later than a minute after it) until
it was seen to start or to close, at least 85% of the half minutes
between. A match that starts on time counts, as nothing gained and
nothing lost. 250 contracts a side is followed beside it.

**The bar.** When at least 400 such matches on at least 10 US dates are
finished, one of three things is written down:

> **Passes**, if the mean net result per match (reward, plus what the
> fills and their closing made) is above zero with z ≥ 3, each US date
> counting as one observation, with the reward counted as the six hours
> before the start.
>
> **Passes only if play is counted from the listed start**, if that
> holds only with the seconds past the listed start counted as play.
>
> **Does not pass**, otherwise.

One look.

**What is already known against it.**

- **"Not started" is the listing's word.** If it is late, or wrong, the
  orders rest into play, at 500 contracts. The paper account suffers
  that as it is recorded, half a minute at a time.
- **It is not small.** 500 contracts a side is $250 to $500 a match, and
  several matches wait at once.
- **Somebody is already there** in some of these matches, at half the
  size and further from the price.
- **A resting order changes what it rests in.** In the 45 minutes of the
  trial one waiting book lost every order near its price half a minute
  after a sale of a sixth of a contract. Whoever keeps those small
  orders takes them away at the first sign of anything. The paper
  account counts a fill only when a trade is recorded at its price. It
  cannot see the trade that 500 contracts standing there would have
  drawn from somebody who knew why the others had left.
- **What the stretch is paid is not known at all,** which is why the
  verdict has to say which reading it needs. It may be paid nothing: the
  people who rest orders before a match leave at the listed start to the
  half minute, and they may know why. One evening of real orders would
  show it. That needs the order program and a key, and is the owner's
  decision.

**What this says about test R2.** R2 counts its reward over the six hours
before the *listed* start. If the exchange counts those six hours back
from the real start, the first part of R2's resting is outside the paid
period by as long as the match is late: about a sixth of the reward for a
match an hour late, half for one three hours late. R2's rule and bar are
not changed. Its result will be read with this beside it, and the new
recordings will say how late its matches were.

The trial adds one thing to this. Once play begins the exchange sets a
match's start to about the real one. If it works its rewards out
afterwards from that field, "the six hours before the start" are the six
before play, which is the reading under which R2's figure is too high.
I still cannot tell from outside.

## 5. What no paper test can show, and the cheapest way to learn it

Every reward figure in this project is the published formula applied to
recorded books. Nobody has been paid a cent of it. Three things are taken
on trust: that the exchange pays what the formula says; how a programme's
pool is shared between its markets; and that a small account's orders
are scored like anyone's.

Only an account's own earnings record can settle these. Until today every
way of getting one meant taking some market risk. The rugby market of
section 2 does not: a bid at 99¢ on a result that is already known can
only be filled at a profit, and by the formula it earns its share of that
market's pool every day it stays open. About 1,100 contracts ($1,089
resting) should earn about $2 a day if the market's share of the pool is
$300, enough to clear the $1 minimum and to be read off an earnings
record. It needs no program and no key, only an order placed by hand, and
it is the owner's decision.

*Added on 2 December:* that market closed on 30 November, and nothing as
clean is open today. A search of the 13,804 open markets in programmes
paid by the day found none whose result is already public and which
still carries a pool worth reading. Markets that look decided by their
prices are not: a bid of 98¢ beside an offer of 99¢ for 40,000 contracts
is somebody collecting a reward, and says nothing about the result. The
recipe stands, and it comes round: a season's winner after the final,
left listed for a week or two. Until then the cheapest real order that
would show on an earnings record carries a little risk. One UTR match,
250 contracts on each side a tick behind the best prices for the six
hours before its listed start, by hand: about $2.70 of reward by the
formula, traded against in four matches of ten, at a cost of about $3
when it is and $125 at the very worst. Left in place until the match
really starts, the same order would also show which pool pays for the
wait, which is all that test D1 turns on.

*Added on 11 December:* from 5 December the pool of a UTR match is $6
and not $10 (section 6, under that date). By the formula the same order
now earns about $1.70 a match, and a tenth of that falls in matches that
come to less than the $1 minimum and so pay nothing, where it was 3%.
The order is traded against in five or six matches of ten, at about $3
when it is. One match by hand may therefore show nothing on an earnings
record. Three or four on one day would.

*Added on 19 December:* the case for that order is weaker than it was.
R2c's account is level after sixteen dates and behind at the last
middle price, and the reward is $1.57 a match against fills that cost
$1.27 to $2.79 (section 6, under that date). A few matches by hand
would still show whether the formula is paid, for a few dollars. It
would no longer be the first step towards anything found here, since
neither programme now shows a margin on paper for a paid reward to
confirm. I would not place it today. It remains the owner's decision.

The order of section 4b looked like a second way: on an afternoon when
the gold market shows no bid, a buy order for 5,000 contracts at 1¢,
earning about $22 an hour by the formula. *Corrected the same day,
21:46 UTC:* somebody placed that order at 17:00 UTC and it was sold to in
full within fifty minutes (section 4b). As a way of learning whether the
exchange pays its formula it would still work, since about $11 of reward
would show on the earnings record. But it costs its $50, which the rugby
order does not. I would not place it.

## 6. Notes while the tests run

*At each check-in:* `python scripts/us_rewards2_score.py --settle`,
`python scripts/us_top_score.py --settle` (which scores G1 and Q1),
`python scripts/us_kpi_score.py --settle` (K1) and
`python scripts/us_delay_score.py --settle` (D1), the figures written
here with their date, and nothing in sections 3 to 4d changed.

**18 November, 15:31 UTC. Both tests are recording.** The rules above were
committed at 15:27 UTC. The recording job was started again at 15:28 UTC
(run 59 of *us-rewards*), with the second paper account, the new
recorder, the ladder recorder and the order system rehearsing on UTR
matches only. The watchdog that restarts it is switched on again. The job
stops by itself on 3 December.

Tried against the exchange for two and a half minutes before that, into a
scratch folder: the new recorder found the six markets, read each every
half minute and wrote their terms down, with no errors. Tomorrow's gold
and Bitcoin markets are already listed but have no book until their
window starts, so the recorder looks for each by name from a minute
before and waits for it.

Check-ins are set for 20, 24 and 27 November and 2 December. The first
whole market-day of G1 is the gold and silver window that opens at 23:15
UTC tonight. The first games of R2 are those of 19 November, US Eastern.

**18 November, 15:36 UTC. A fault in the new recorder, found by reading
it again and mended before it could cost a market-day.** The recorder
found each day's new market from the one before it, but only while that
one was still being read. Gold's and silver's close at 22:00 UTC and the
next open at 23:15, so the hand-over would have been left to the reading
of the reward schedule, a quarter of an hour apart, and the first reading
of the new market could have come later than the 15 minutes section 4
allows. It now asks every market it knows of, closed or not, and a run
that starts between two markets takes the last one an earlier run read
as its starting point. Three tests cover it. The job's run that began at
15:28 UTC still has the old code; the run after it, at about 20:28 UTC,
installs the new one, well before 23:15. The rule and the bar are
untouched.

**18 November, 16:41 UTC. The first hourly save, checked.** The job's
first save came at 16:29 UTC. The new recorder had 618 readings of the six
markets from 15:29 to 16:20, half a minute apart (the longest gap 33
seconds), with each market's pool, target size, maximum spread, window and
price to beat written down. Both paper accounts before games were being
kept from the same 313 games, 61 of them UTR, and the order system was
rehearsing on UTR. No errors. The run is still going. Today's markets and
games count for neither test.

**18 November, 16:47 UTC. The exchange publishes its own reference
prices, and the recorder now keeps them.** Its documentation lists an
"Asset Prices" call that needs no key: the price its gold, silver and coin
markets settle on, as candles down to one second
(`/v1/asset-prices/history`; for gold and silver a Chainlink spot stream,
for the coins the market's reference index). One-minute candles go back to
20 October for gold and to 1 September for Bitcoin. The recorder now
writes fifteen-second candles of each market's asset beside the books
(`prices.csv.gz`), from the job's next run at about 20:28 UTC. Nothing in
test G1 uses them: its rule stands at other people's prices and has no
view of its own. They are there so that each paper fill can be set
against where the price went in the minutes after it, which says in days
what day-end results would take weeks to say, and so that a rule with a
view of its own can be tried on the same recordings later.

**18 November, 16:59 UTC. Following the ITF trading as a buyer, looked
at once more and closed.** Section 2 said the trading before an ITF match
points to the winner and left "about a cent" for somebody who follows it.
That was one contract a game in the direction of the game's whole flow, at
the last middle. Done the way a follower would have to do it, it is worse.
Take every trade the week's recordings saw before a game, and buy one
contract the same way at the best price of the next reading, about two
minutes later, paying the fee, and hold it to the result (exploration, on
the same week):

| Programme | Trades followed | Games | A trade, after the fee | t by game |
|---|---:|---:|---:|---:|
| ITF tennis | 3,409 | 1,079 | −1.4¢ | −1.1 |
| ITF, the game-start field a placeholder | 630 | 283 | −2.8¢ | −1.2 |
| UTR tennis | 385 | 189 | −4.4¢ | −1.6 |
| Table tennis | 1,728 | 993 | −3.5¢ | −2.9 |
| E-sports | 2,312 | 254 | −6.2¢ | −1.6 |
| ATP and WTA | 3,769 | 339 | −7.2¢ | −3.6 |

Even at the price the trade itself went at, a follower in ITF is 0.9¢
behind after the fee. In the games whose start time was wrong the paper
orders lost because the price ran away from them during play, not because
somebody else's stale order was left for a late-comer to take: by the
next reading the book had moved. Whoever does take those orders is there
in seconds with the score in front of them. Two-minute readings and no
score feed cannot follow that, and there is no test to make of it.

**18 November, 17:19 UTC. Two more things looked at this afternoon, and
where test K1 came from.** Exploration, read once from public data.

*The exchange's own grouping of markets into events.* A pool is "per
event", so only an event that is one market has a pool that can be
counted without guessing. Earlier today I had grouped markets by their
names, which is wrong outside sports. By the exchange's own listing of
5,367 events, 66 open markets in the programmes that pay by the day are
an event alone.
Apart from the six up-or-down markets already recorded, the large ones
are five UFC main events ($310, target 20,000: deep books), and three
earnings events at $250 a day for a target of 500. Test K1, section 4c,
is the earnings events.

*Daily temperature markets* (the day's high in five cities, six brackets
a day, pool $185 for each event, target 7,500, no maximum spread). Two
findings. Their prices sit within a cent or two of the same contracts on
Kalshi, a busier exchange whose prices I read only as a yardstick, so
there is nothing there for a buyer after the fee. And of 90 markets no
bid side holds the target size, and only 9 offer sides do. Eight of the
nine are brackets the day has already ruled out or all but ruled out,
where somebody offers between 11,600 and 298,000 contracts at 1¢. That is
hundreds of thousands of dollars held against orders that cannot lose,
to collect the pool by size. It is
the rugby market again, every day. A small account can only have its
share by size there. But it is one more sign that orders of this kind are
being paid: nobody ties up that much for nothing.

**18 November, 17:23 UTC. Test K1 is in the recording job.** Its rule
was committed at 17:20 UTC. The job's file was changed at 17:21 UTC to
start the second recorder (`state/us-kpi`), and the run that begins at
about 20:28 UTC is the first to carry it. Tried against the exchange for
two minutes before that, into a scratch folder: 22 earnings markets, each
read every half minute, with its pool, target size, maximum spread,
listing time and "before the open" or "after the close" written down, and
no errors. The events of 19 November will be recorded from this evening
and described. They cannot count: they were listed on 16 and 17 November
and I had read their books. The four check-ins now score Q1 and K1 as
well.

**18 November, 17:45 UTC. Test D1 is in the recording job too.** Its rule
was committed at 17:42 UTC and the job's file changed at 17:43 UTC, so the
run that begins at about 20:28 UTC carries its recorder
(`state/us-live`). Tried against the exchange for three minutes before
that, into a scratch folder: 29 UTR matches followed, each read every
half minute, the listing read seven times, no errors. Of the 29, 10 were
listed as being played or suspended, 1 as finished, and 18 as not
started: 4 not yet at their listed start and 14 more than three hours
past it. Most of those 14 are pairings of a group whose earlier matches
were still going on, with an empty book. The check-ins now score all five tests.

How the idea was reached, for the record. The follow-up on ITF above made
me look for the moment a match really starts. The exchange's event
listing turned out to carry it, with the score. Laying that beside the
listed start times showed that UTR's are not match times but group
times. That is exploration. What it suggests is test D1, on matches not
yet played.

**18 November, 17:51 UTC. A fault of my own making in the recorder of
tests G1 and Q1, found before it could cost anything, and mended.** The
change of 15:36 UTC above taught a new run to take the last market an
earlier run had read as its starting point for finding the next one. I
had it mark that market as finished. But a run lasts five hours and a
market a day: when a run starts, the market of the run before is nearly
always still open. Marked as finished, it would not have been read again,
by that run or any after it. Every market would have been recorded for
the first few hours of its day only, no market-day would ever have been
"recorded whole", and tests G1 and Q1 would have had nothing to judge.

I found it by asking, while reading the newer recorders through, what
happens at the start of a run, and then trying it: a run started from a
folder in which an earlier run had written down an open market read no
book at all. The mended recorder reads such a market like any other until
it sees it closed. Three tests cover it: a run that starts while a market
is open goes on reading it and sees it close; a run that starts between
two markets looks at the old one, finds it closed and leaves it; and a
market whose book cannot be had any more is given up after an hour. Tried
against the exchange from a copy of today's recordings, as tonight's run
will start: all six open markets read from the first half minute, with
their terms and reference prices, no errors.

No recording is affected. The run going since 15:28 UTC has the older
code, which has no such starting point at all. The first run with any of
today's changes begins at about 20:28 UTC and will have the mended code.
The rules and bars of G1 and Q1 are untouched.

**18 November, 17:56 UTC. The job's requests, counted against the
exchange's limit.** The exchange allows twenty requests a second from one
address. With two more recorders in the job I counted what its programs
may ask between them and set the two new ones to three a second each:
eighteen for the five recorders together, and the rehearsal of the order
system reads a few books a minute beside them. The recorder of matches
also waits three minutes before its first reading of the reward schedule,
since every other program reads it the moment it starts. A request that
is refused is tried again, so the cost of going over would have been late
readings, not lost ones. The check-ins look at the gaps between readings.

**18 November, 18:35 UTC. Test D1's rule amended before any of its data
exist.** Section 4d says what was changed and why: the exchange moves a
waiting match's listed start forward a little at a time, which the rule
as first written did not expect. The amendment was made after the rule
was first fixed (17:41 UTC) and before the recorder's first run in the
job (about 20:28 UTC) and the first match that counts (19 November, US
Eastern). The bar is as it was. Three new tests cover the amended
clauses.

**18 November, 21:43 UTC. The first run with today's changes, checked.**
The run that began at 15:28 UTC ended well at 20:27 and started the next
one, which has all of today's code. From its save of 21:27 UTC:

- *The recorder of tests G1 and Q1* picked up the six open markets 82
  seconds after the run before it had last read them, which is the
  restart that the fault mended at 17:51 UTC would have broken. 624
  readings since, exactly half a minute apart, with each market's terms,
  and the exchange's reference price of each asset in fifteen-second
  candles without a gap or a repeat.
- *The earnings recorder (K1)*: 22 markets, 104 readings each, the
  longest gap 33 seconds, with when each was listed and whether its
  company reports before the open or after the close. No errors.
- *The recorder of matches (D1)*: 30 UTR matches, 2,448 readings, the
  longest gap 34 seconds, the listed start, the period and the score on
  every one, and both reward periods' terms for every match. Seven
  matches went from not started to play while being read. No errors.
- *The two paper accounts before games (R2)*: 145 games each, 23 of them
  UTR, as before.

The three scoring scripts read the new files. Nothing is judged: none of
today's markets, events or matches counts.

Two things from those first hours, described only. For test Q1: in the
5.8 hours of today's gold market that were recorded, the paper bid at 1¢
would have rested for 4.1 hours, earned $88 by the formula, and been
sold to for 4,982 contracts, $50. *Looked into at 21:46 UTC:* those
sales were real ones, to a real bid. Somebody placed the very order of
test Q1 at 17:00 UTC and was sold to in full by 17:50. Section 4b now
says what that means: a real order of this kind does not get to rest for
four hours, the paper figure is too kind, and I expect the test's order
to lose in practice whatever its paper result. For test D1: four matches
were followed from their listed start to play. They waited 3, 4, 22 and
26 minutes. The orders would have rested through three of those waits
and been traded against in none.

**19 November, 00:17 UTC. The first markets that count for tests G1 and
Q1 were picked up as they opened.** From the saves of 22:03, 23:03 and
00:03 UTC:

- The six markets of the day before were read to their end and seen to
  close: last open at 21:59:50, closed at 22:00:20.
- The six new ones were first read open 21 seconds (Solana), 4 to 5
  minutes (Bitcoin, Ether, XRP) and 3 minutes 50 seconds (gold and
  silver, whose window began at 23:15) after their windows began. The
  rule for a whole market-day allows 15 minutes. The recorder had looked
  for each by name from a minute before; the exchange opened their books
  a few minutes into the window. Each has its window, price to beat,
  pool, target size and maximum spread written down.
- The new markets' readings are half a minute apart, the longest gap 30
  seconds.
- The reference prices are in fifteen-second candles without a repeat.
  They have one hole of 14 minutes for gold and silver, from 22:01 to
  22:15 UTC, when neither had a market open. No test uses them, and the
  exchange's own history has those minutes if they are ever wanted.

So the first market-day of gold and silver that can count is under way.
It closes at 22:00 UTC today. In its first 35 minutes both books
qualified at every reading, 100 contracts at the best prices would have
held 5% of gold's score and 7% of silver's, and the paper orders were
traded against fifteen times in each. That is described and decides
nothing.

The earnings recorder is running: 22 markets every half minute since
20:28 UTC, no errors. The three events of one market still stand a cent
apart with 1,700 to 6,500 contracts a side. Five of the nineteen brackets
in the events of several markets have never qualified in that time. None
of the events of 19 November counts.

**20 November, 09:08 UTC. First check-in. Nothing is judged: no test has
reached its count. These are first looks, and two of them are bad.**

*Health.* The job has run without a break since 18 November, 15:28 UTC:
eight finished runs of each recorder, 38 to 108 seconds between one run
and the next, and no error in any of the four logs. The watchdog is
active. The public reward schedule still carries the same ten fields:
no cap and no minimum volume.

*Test G1, the first whole market-day* (gold's and silver's window from
18 November 23:15 to 19 November 22:00 UTC; "up" lost in both). All six
markets were recorded whole. At 100 contracts a side:

| Market | Book qualified | Our share while resting | Reward | Times traded against | Contracts bought and sold | What the fills made | Net |
|---|---:|---:|---:|---:|---:|---:|---:|
| Gold | 70% of the window | 3.0% | $21.13 | 435 | 26,704 | −$316.27 | −$295.14 |
| Silver | 70% | 3.2% | $16.62 | 429 | 30,088 | −$350.34 | −$333.72 |
| Bitcoin (described) | 65% | 3.3% | $8.64 | 600 | 29,342 | −$272.89 | −$264.24 |
| Ether, Solana, XRP (described) | 55% to 83% | 10% to 17% | $34.27 | 480 | 29,278 | −$520.35 | −$486.08 |

The reward is about what section 2 guessed. The fills cost fifteen to
twenty times it. The firms stand a cent apart with 5,000 to 11,000 contracts a side
nearly all day, so an order at the best price is at the very edge of the
market, and the paper account is first in line there. In gold each
contract it was filled for was worth 0.9¢ less against the middle of the
book half a minute later and 1.1¢ less five minutes later, which is more
than the half cent the spread gives. The losses come steadily through
the hours when the market is busy, not in a few bad moments. A real
order would be further back in the line and filled less often, but
filled exactly when the price is going through it. The verdict needs ten
market-days on six dates. One day does not decide it, and I do not
expect the other nine to change the sign.

*Test Q1, the same day.* Gold: the 1¢ order rested 40 minutes, earned
$14.23 by the formula and was then sold to for 3,903 contracts, $39.03:
net −$24.80. Silver: 23 minutes, $6.33, then 3,000 contracts, $30: net
−$23.67. On 19 November other people kept bids of the target size at
1¢ in both markets as the price fell towards it: in gold from 15:35 to
17:19 UTC, in silver from 16:06 to 17:55. Those were sold to as well,
and from then to the close neither market had a bid in nineteen readings
of twenty. So the pool does go unpaid for hours, as the test supposed,
and the
reason is the one found on 18 November: a bid at 1¢ is a $50 present to
whoever sells to it. Two market-days on one date; ten on six are asked
for.

*Test R2, its first US date* (19 November; 64 UTR games old enough and
settled). R2-utr, 250 a side: reward $63.25 after the minimum, traded
against in 15 games for 1,304 contracts, fills held to the result
−$156.59 (+$54.48 at the last middle before the start), net −$93.34,
−$1.46 a game. R2-top, 100 a side at the best price: reward $44.18,
fills −$86.33, net −$42.15, −$0.66 a game. One date of 64 games says
nothing yet either way: last week's seven dates ranged as widely. 800
games on 12 dates are asked for.

*Test K1.* The recorder is up: seven finished runs, no errors, 51
markets. The three events of 19 November that are one market do not
count, and show that the cut-off and the closing work as written:

| Event (not counted) | Hours rested | Share | Reward | Traded against | Closing, fee included | Net |
|---|---:|---:|---:|---|---:|---:|
| Intuit, earnings per share | 19.3 of 23.5 | 4.5% | $8.45 | sold 20 | −$0.45 | +$8.00 |
| Walmart, earnings per share | 8.5 | 3.3% | $2.96 | sold 100 | −$2.19 | +$0.77 |
| Williams-Sonoma, earnings per share | 8.5 | 3.1% | $2.73 | bought 100, sold 15 | −$1.28 | +$1.45 |

No company's earnings have been listed since the rule was fixed. What
was listed, in the same programme, is 29 markets on the sales of the
game Grand Theft Auto VI, which came out on 19 November. One of them is
an event of one market: "Will GTA VI break the 24-hour sales record?",
named for 31 January 2027. By the letter of section 4c it counts. It is
not what the rule was written for: the announcement can come on any day,
so the cut-off, which is the start of the day in the market's name,
protects nothing. I have not changed the rule. If the announcement finds
the paper orders resting, that will be counted as it falls, on 31
January. So far its book has qualified a third of the time and 100
contracts would have earned under $1 a day, which is not paid.

*Test D1, its first US date* (19 November; 87 UTR matches recorded
whole, 85 finished). None began on time. Half began more than 41
minutes after their first listed start, a quarter more than 98 minutes,
11 more than three hours. The orders could rest in 37 of the 87, and
for 36% of the minutes the rule allows: in the rest there was no book
with two prices within three ticks to stand around. At 500 contracts a
side:

| | Reward | Fills and their closing | Net | A match |
|---|---:|---:|---:|---:|
| Counted as the six hours before the start | $38.66 | −$113.07 | −$74.41 | −$0.86 |
| With the seconds past the listed start counted as play | $194.54 | −$113.07 | +$81.48 | +$0.94 |

The orders were traded against in three matches, and each says
something. In two, the firm that makes prices during play arrived with
its first prices 6¢ and 8¢ away from the middle the orders had stood
around, on the far side of one of them, at the same reading that first
showed play: −$19 and −$30 after closing. A real order pulled within
seconds of the score feed might have been gone; the paper cannot tell.
In the third the match was called off, which settles a market at 50¢.
Somebody sold 188 contracts of the 89¢ favourite into the bids while the
listing still said "not started", and the paper bid at 84¢ took them:
−$64. A real bid of 500 would have been sold all 500. That is a risk of
every order resting before a tennis match, test R2's too: whoever learns
first that a match is off takes the bids on the favourite. 400 matches
on 10 dates are asked for.

*What this says about the caveat on R2* (section 4d). For those 87
matches, if the six paid hours are counted back from the real start, a
fifth of R2's resting time on average (an eighth at the median) lay
before them and earned nothing.

*Added at 09:10 UTC, three smaller things from the same check-in.*

- **Section 4 said the good seconds would be the dangerous ones, and on
  the first day they were.** In gold half of the day's reward came from
  the 141 minutes in which the paper orders held 5% or more of the
  score. In those minutes they were traded against about 40 times an
  hour, and 65 times an hour when they held more than a fifth. In the
  rest of the day it was 15 to 33 times an hour. Silver was the same.
- **Why the 1¢ order of test Q1 rested so little on a dead afternoon.**
  In gold's last four and a half hours on 19 November the offers within
  reach of a 1¢ bid held less than the target size in four readings of
  five (4,200 contracts at the median, where 5,000 are needed). Once one
  side has gone, the firms on the other side stop keeping the target
  size there. So for most of that time one order could not have made the
  book qualify at all.
- **The recorders keep their half minute.** Across all runs so far the
  longest gap between two readings of one book is 40 seconds in the
  recorder of matches (27 matches read in the busiest half minute), 39
  in the earnings recorder and 34 in the recorder of gold, silver and
  the coins. No request budget needs raising.

**24 November, 09:14 UTC. Second check-in. Nothing is judged: no test
has reached its count.**

*Health.* 27 finished runs of the job since 18 November, at most two
minutes between one and the next, and no error in any recorder's log.
The watchdog is active. The reward schedule still has the same ten
fields: no cap, no minimum volume.

*Test G1: six market-days on three dates* (19, 20 and 23 November; gold
and silver list no market on Friday or Saturday evening, so there was
none over the weekend). Ten on six are asked for.

| Market-day | Book qualified | Reward | Times traded against | What the fills made | Net |
|---|---:|---:|---:|---:|---:|
| Gold, 19 Nov | 70% | $21.13 | 435 | −$316.27 | −$295.14 |
| Gold, 20 Nov | 52% | $17.56 | 285 | −$92.60 | −$75.03 |
| Gold, 23 Nov | 83% | $13.98 | 442 | −$163.77 | −$149.79 |
| Silver, 19 Nov | 70% | $16.62 | 429 | −$350.34 | −$333.72 |
| Silver, 20 Nov | 75% | $20.84 | 203 | −$159.83 | −$138.99 |
| Silver, 23 Nov | 79% | $11.67 | 340 | −$224.48 | −$212.81 |
| **All six** | | **$101.80** | | **−$1,307.30** | **−$1,205.49** |

Every one of the six is behind, by $75 to $334; the mean is −$201 a
market-day where the bar asks for +$20. A cap would change nothing: the
account trades far more than it is rewarded. The four coins, described:
20 market-days, $172 of reward, −$1,728 on fills. The firms have not
changed: a cent apart, with about the target size at each best price.

*Test Q1: the same six market-days.* Reward $94.40, fills −$100.75, net
−$6.35. A reward on five of the six. In gold on 23 November it was the
offer side that stood empty, and the order at 99¢ was sold from: 3,171
contracts, $32. With each order counted as traded against in full fifty
minutes after it first rested (described): −$114.28. Other people now
keep orders of the target size at the last tick as a matter of course:
bids at 1¢ for between a few minutes and an hour and a half a day in
each market, and on the two days when "up" was winning, offers at 99¢
for two to four hours.

*Test R2: 369 UTR games on five US dates* (19 to 23 November). 800 on
12 are asked for.

| Account | Reward after the $1 minimum | Games traded against | Fills, held to the result | Net | A game | z by date | Dates ahead |
|---|---:|---:|---:|---:|---:|---:|---|
| R2-utr, 250 a side | $924.81 | 153 of 369 | −$256.43 | +$668.38 | +$1.81 | 1.68 | 4 of 5 |
| R2-top, 100 a side at the best price | $663.64 | 177 of 369 | −$424.88 | +$238.76 | +$0.65 | 1.64 | 4 of 5 |

By date, R2-utr: +$21, +$362, +$307, +$67, −$88. Both accounts are ahead
and neither is anywhere near beyond doubt yet. Under a cap at 100% of
what the account itself traded, R2-utr's reward would be $241. The
rehearsal of the order system on UTR, which chooses its own games: $679
of reward after the minimum, −$153 settled. For the caveat of section
4d: the matches test D1 followed began 69 minutes late on average, 36 at
the median, so if the six paid hours are counted back from the real
start, a sixth of R2's resting time on average (a tenth at the median)
earned nothing, and its reward would be nearer $770 than $925.

*Test K1: two events on one report date.* 12 on 5 are asked for. Seven
companies' earnings were listed together on 21 November at about 02:30
UTC, each with one market on earnings per share and one event of several
markets: Analog
Devices, Dell and Dick's for 24 November, CrowdStrike, Marvell and Okta
for 1 December, Zscaler for 2 December. The two whose cut-off has passed:

| Event | Hours recorded | Book qualified | Share | Reward | Traded against | Fills and closing, fee included | Net |
|---|---:|---:|---:|---:|---:|---:|---:|
| Analog Devices | 73.6 | 86% | 3.8% | $25.12 | 11 times | +$1.15 | +$26.27 |
| Dick's | 73.6 | 93% | 3.7% | $24.79 | 4 times | −$16.16 | +$8.63 |

Dell's cut-off is at 20:00 UTC today. By 2 December there can be seven
events on three report dates, which is still short of the count. The
Grand Theft Auto market has earned $2.13 so far.

*Test D1: 351 finished matches on six US dates.* 400 on 10 are asked
for. Matches began 69 minutes after their first listed start on average
and 36 at the median; a quarter more than 79 minutes; 26 more than three
hours. The orders could rest in 223 of the 351 and for 40% of the
minutes the rule allows. At 500 contracts a side:

| | Reward | Fills and their closing | Net | A match |
|---|---:|---:|---:|---:|
| Counted as the six hours before the start | $194.41 | +$9.13 | +$203.54 | +$0.58 |
| With the seconds past the listed start counted as play | $1,104.89 | +$9.13 | +$1,114.02 | +$3.17 |

**That total hides the thing this test most needed to find, and it is
against it.** Section 4d said: "'Not started' is the listing's word. If
it is late, or wrong, the orders rest into play." On 20 November it was
wrong for four matches from start to finish. The listing said "not
started", no score, for the whole of each match, while the market
traded thousands of contracts and its price went from 30¢ to 98¢ in one
and from 69¢ down to 3¢ and back up to settle at a dollar in another.
The paper orders rested through all four. By luck they came out $325
ahead: in one the 500 contracts bought on the way down belonged to the
player who then came back and won. It could as easily have been several
hundred dollars the other way. Taken apart:

| Matches | Number | Fills and closing | Net, as the six hours before | Net, with the wait as play |
|---|---:|---:|---:|---:|
| The listing showed play when it began | 332 | −$270.33 | −$79.50 | +$816.04 |
| Called off before play | 15 | −$45.25 | −$43.23 | −$37.78 |
| Played, and never shown as played | 4 | +$324.71 | +$326.28 | +$335.76 |

So where the rule worked as meant, it is behind on the careful reading
and ahead on the other, as on the first day. On the careful reading,
what puts the whole account ahead is the case in which the rule failed. The verdict will
be read by the bar as fixed, and this will be said beside it. A real
order system could not rely on the listing alone: it would also have to
leave when the book itself shows play, which a firm's ladder of 200 and
560 contracts or a burst of trading does. In one of the four the
exchange had moved the listed start back to the real one, as it does
when play begins, without changing "not started".

**27 November, 09:24 UTC. Third check-in. Nothing is judged: no test has
reached its count. G1 and Q1 are one date short. In Q1 a single paper
order has won a hundred times its cost, a fault in K1's recording was
found and mended, and the exchange has changed its fees.**

*Health.* 42 finished runs of the job since 18 November, at most two and
a half minutes between one and the next, and no error in any recorder's
log. The watchdog is active. The reward schedule, read at 09:07 UTC,
still has the same ten fields: no cap, no minimum volume.

*Test G1: ten market-days on five dates* (19, 20, 23, 24 and 25
November). Ten on six are asked for, so the market-days are there and
the dates are not. The exchange listed no gold or silver market for
26 November, Thanksgiving: it answers "not found" for both. The sixth
date is today's market, which settles this evening, and the one look is
at the check-in of 2 December, as fixed.

| Market-day | Book qualified | Reward | Times traded against | What the fills made | Net |
|---|---:|---:|---:|---:|---:|
| Gold, 19 Nov | 70% | $21.13 | 435 | −$316.27 | −$295.14 |
| Gold, 20 Nov | 52% | $17.56 | 285 | −$92.60 | −$75.03 |
| Gold, 23 Nov | 83% | $13.98 | 442 | −$163.77 | −$149.79 |
| Gold, 24 Nov | 78% | $24.55 | 256 | −$184.91 | −$160.37 |
| Gold, 25 Nov | 76% | $32.99 | 384 | −$276.62 | −$243.63 |
| Silver, 19 Nov | 70% | $16.62 | 429 | −$350.34 | −$333.72 |
| Silver, 20 Nov | 75% | $20.84 | 203 | −$159.83 | −$138.99 |
| Silver, 23 Nov | 79% | $11.67 | 340 | −$224.48 | −$212.81 |
| Silver, 24 Nov | 71% | $16.43 | 118 | −$113.28 | −$96.85 |
| Silver, 25 Nov | 82% | $24.42 | 302 | −$269.90 | −$245.48 |
| **All ten** | | **$200.19** | | **−$2,152.01** | **−$1,951.81** |

Every one of the ten is behind, by $75 to $334; the mean is −$195 a
market-day where the bar asks for +$20. The orders were traded against
for 203,770 contracts and lost a little over a cent on each. The four
coins, described: 32 market-days, $319 of reward, −$2,605 on fills.

*Test Q1: the same ten market-days, and one of them decides
everything.*

| Market-day | Our order rested | Reward | Traded against | What that made | Net |
|---|---:|---:|---|---:|---:|
| Gold, 19 Nov | 40 min | $14.23 | 3,903 bought at 1¢ | −$39.03 | −$24.80 |
| Gold, 20 Nov | never | none | | | $0.00 |
| Gold, 23 Nov | 106 min | $38.44 | 3,171 sold at 99¢ | −$31.71 | +$6.72 |
| Gold, 24 Nov | 1.5 min | under $1 | 5,000 bought at 1¢ | −$50.00 | −$50.00 |
| Gold, 25 Nov | 23 min | $8.43 | 5,000 bought at 1¢ | +$4,950.00 | +$4,958.43 |
| Silver, 19 Nov | 23 min | $6.33 | 3,000 bought at 1¢ | −$30.00 | −$23.67 |
| Silver, 20 Nov | 58 min | $14.10 | | | +$14.10 |
| Silver, 23 Nov | 80 min | $21.30 | | | +$21.30 |
| Silver, 24 Nov | 4.5 min | $1.03 | 3,000 bought at 1¢ | −$30.00 | −$28.97 |
| Silver, 25 Nov | 56 min | $15.28 | 0.7 bought at 1¢ | +$0.70 | +$15.99 |
| **All ten** | | **$119.14** | | **+$4,769.96** | **+$4,889.09** |

**What happened in gold on 25 November.** Gold fell 3.8% in the first
sixteen hours of the window. At 15:43 UTC it was 3.4% under its price to
beat, with six and a quarter hours left, and nobody was bidding for "up"
at all. At that reading somebody offered 5,070 contracts of "up" at 1¢,
and by 17:06 there were 15,040 on offer at that price. That is the sale
section 4b described on 18 November, made this time without waiting for
a bid. The rule's bid for 5,000 at 1¢ had been resting for 23 minutes,
and an offer standing at our price fills us (rule 4): 5,000 contracts
for $50. A real bid would have been filled the same way, since the
seller asked a cent and the bid offered one. Then gold turned. It rose
4.3% in six hours, ended 0.74% above its price to beat, and "up" paid a
dollar. Real buyers took about 5,200 of the contracts on offer at 1¢
between 15:47 and 17:18 UTC, while gold was still 1.5% to 3.4% under,
and were paid a hundred for one. Silver did the same that day: 7% under
at its low, 0.8% over at the close, with up to 13,500 contracts on offer
at 1¢ for an hour and a half.

**What it means for the verdict.** By the bar as fixed, Q1 passes on
2 December unless the sixth market-day undoes it, which it cannot: the
net is +$489 a market-day where $20 is asked, the fills have cost
nothing where a quarter of the reward is allowed, and there was a reward
on eight market-days of ten. That pass is one lottery ticket and nothing
else. Had gold not turned, the ten market-days would stand at −$110.91:
$119 of reward against $230 paid for contracts that ended worthless.
Section 4b says: "There is no t in this bar. What the rule can lose is
fixed by its construction, so the question is not luck." That was half
of it. What the rule can lose is fixed. What it can win is not, and I did
not think of that when I wrote the bar. The verdict will be reported by
the bar as it stands, with this beside it, and I will not call it
evidence that the order earns money.

*Corrected on 2 December:* the paragraph above is wrong about how the bar
reads. The script fixed on 18 November counts what the losing fills cost
and does not set the ticket against them, so the test did not read as a
pass. See the note of that date.

It also turns round a sentence of mine in section 4b: that selling 5,000
contracts at a cent "earns $50 by the evening on $4,950 put up, with
nothing to fear short of gold rising 2.8% in four hours". Seven days
later gold rose 4.3% in six. Whoever sold those contracts lost a hundred
times what they were paid.

Is a cent then too cheap on such a day? This cannot say. *Exploration,
on the recordings only:* of the 54 daily up-or-down markets recorded
since 18 November, one side was on offer at 2¢ or less with four hours
or more to go in 13, twelve of them gold or silver, and it paid in two:
gold and silver on 25 November, which is one event and not two. The
exchange has published gold prices since 20 October. In those 28 windows
gold was at some time 2.5% under its start in eight, and ended above it
in one, the same day. One in eight says nothing about whether the true
figure is nearer one in fifty or one in five hundred, and a cent needs
one in ninety to break even after the fee. What the five weeks do show
is how wild the metals have been: half of gold's windows ended more than
1.15% from their start and three of the 27 finished ones more than 3%,
and silver's median is 2.5%. Somebody who sells the far side for a cent
at midday is selling against that.

Other people's orders at the last tick are now there for hours. Bids at
1¢ for the target size or more stood in gold for 86, 20, 6, 373 and 335
minutes on the five days, and in silver for 34, 70, 44, 192 and 319.
With each paper order counted as traded against in full fifty minutes
after it first rested (described): +$7,748.94, which is the same
accident twice, in gold and in silver, and −$251.06 without it.

*Test R2: 566 UTR games on eight US dates* (19 to 26 November). 800 on
12 are asked for. At this week's sixty games a day both numbers are
reached on about 30 November, so the look is on 2 December.

| Account | Reward after the $1 minimum | Games traded against | Fills, held to the result | Net | A game | z by date | Dates ahead |
|---|---:|---:|---:|---:|---:|---:|---|
| R2-utr, 250 a side | $1,544.07 | 234 of 566 | +$8.51 | +$1,552.58 | +$2.74 | 3.44 | 7 of 8 |
| R2-top, 100 a side at the best price | $1,216.20 | 291 of 566 | −$595.48 | +$620.72 | +$1.10 | 3.11 | 7 of 8 |

By date, R2-utr: +$21, +$362, +$307, +$67, −$15, +$370, +$224, +$217.
(23 November read −$88 at the last check-in, when a third of its games
had not yet settled.) Under a cap at 100% of what the account itself
traded, R2-utr's reward would be $366. The rehearsal of the order system
on UTR: $1,238 of reward after the minimum, −$16 settled. For the caveat
of section 4d: the matches test D1 followed began 55 minutes late on
average and 34 at the median, so if the six paid hours are counted back
from the real start, 15% of R2's resting time on average (a tenth at the
median) earned nothing, and its reward would be nearer $1,310 than
$1,544.

*Test K1: three events on one report date.* 12 on 5 are asked for.

| Event | Hours recorded | Book qualified | Share | Reward | Traded against | Fills and closing, fee included | Net |
|---|---:|---:|---:|---:|---:|---:|---:|
| Analog Devices | 73.6 | 86% | 3.8% | $25.12 | 11 times | +$1.15 | +$26.27 |
| Dell | 87.8 | 96% | 3.1% | $27.24 | 3 times | −$16.85 | +$10.39 |
| Dick's | 73.6 | 93% | 3.7% | $24.79 | 4 times | −$16.16 | +$8.63 |
| **All three** | | | | **$77.15** | | **−$31.86** | **+$45.29** |

In progress: CrowdStrike, Marvell and Okta for 1 December, Zscaler for
2 December, and, listed since the last check-in, Broadcom for
9 December, Micron for 17 December, and AMD, Nvidia and CoreWeave for
February. That makes nine events on five report dates by 17 December if
nothing else is listed, so the count needs three more companies and the
recording job has to run past 3 December for it.

**A fault in K1's recording, found at this check-in and mended.** The
earnings recorder was allowed three requests a second, which reads
ninety books in a half minute. On 25 November at 02:18 UTC the exchange
listed Broadcom's and Micron's markets, and on 26 November from 01:06
UTC AMD's, Nvidia's, CoreWeave's and others: 108 markets where there had
been 55. From then a round of readings took 37 seconds, and each market
was read four times in five half minutes. Nothing that was recorded is
wrong. There is less of it, and the test asks that an event be read in
at least 85% of its half minutes. The three events of 1 December and
Zscaler's stand at 95% and stay above the line. Broadcom's and Micron's
stand at 88% and would have gone under it before they reported. The
three listed on 26 November stand at 80%, with months to recover in.
The job's file now gives that recorder six requests a second and the
gold and silver recorder two, which reads its ten books with room to
spare: nineteen a second for the five recorders together where the
exchange allows twenty, and about half of that in use. Tried at
09:19 UTC in a scratch folder: 108 markets, each read every 30 seconds,
no errors. The run that starts at about 13:26 UTC is the first to carry
it. The job's file had said that a reporting season could bring more
than ninety markets and that the check-ins would look. This one did, a
day and a half after it happened. No rule and no bar is touched.

*Test D1: 494 finished matches on nine US dates*, the ninth being today
with two matches so far. 400 on 10 are asked for, so the matches are
there and one date is missing; the look is on 2 December. Where the
listing showed play, matches began 55 minutes after their first listed
start on average and 34 at the median; a quarter more than 76 minutes;
24 more than three hours. The orders rested in 317 of the 494 matches
and for 46% of the minutes the rule allows. At 500 contracts a side:

| | Reward | Fills and their closing | Net | A match |
|---|---:|---:|---:|---:|
| Counted as the six hours before the start | $288.05 | −$28.04 | +$260.01 | +$0.53 |
| With the seconds past the listed start counted as play | $1,591.18 | −$28.04 | +$1,563.14 | +$3.16 |

| Matches | Number | Fills and closing | Net, as the six hours before | Net, with the wait as play |
|---|---:|---:|---:|---:|
| The listing showed play when it began | 475 | −$307.50 | −$23.03 | +$1,265.17 |
| Called off before play | 15 | −$45.25 | −$43.23 | −$37.78 |
| Played, and never shown as played | 4 | +$324.71 | +$326.28 | +$335.76 |

No match since 20 November was played without the listing showing it:
in the 143 finished since the last check-in the listing showed play each
time. The picture is the one of 24 November. Where the rule worked as
meant it is about level on the careful reading (−$23 on 475 matches,
ahead on four full dates of eight) and well ahead on the other (ahead on
all eight). Fills were closed in 27 matches, 9,814 contracts, $42 of
fees. The dearest three cost $94, $72 and $64, the last a match called
off and settled at 50¢.

**The exchange changed its fees on 26 November, and the change is
larger for a program than for a person.** Found at this check-in: every
market now carries a fee coefficient of 0.11, where it carried 0.095 up
to the paper trader's reading of 20:39 UTC on 25 November. The public fee
schedule (docs.polymarket.us/fees, read today) says "Effective
exchange-wide from 09:45 PM ET, Wednesday, November 25, 2026", which is
02:45 UTC on the 26th. The fee is still the coefficient × contracts ×
price × (1 − price), paid by the side that takes. A resting order on an
ordinary market still pays nothing.

| Who takes | Coefficient on 11 November | Now |
|---|---:|---:|
| App or website, under $10,000 a month | 0.095 | 0.11 |
| App or website, $10,000 to $50,000 | 0.085 | 0.10 |
| App or website, $50,000 to $250,000 | 0.075 | 0.09 |
| App or website, $250,000 or more | 0.0695 | 0.0695 |
| Orders placed through the API, any volume | not listed apart | 0.0695 |

On top of that, from 21 November "through December 31, 2026", orders
that take through the API get 70% of that fee back ("We intend to extend
the program based on how it performs"), which leaves 0.0209. A new
account pays 0.0695 for its first seven days however it trades.

*What it changes in the five tests:* nothing in R2, G1 and Q1, whose
orders rest. D1 and K1 close what they hold as a taker, and their
scripts charge 0.095 as fixed on 18 November. A program would pay 0.0695,
so the judged figures are slightly too harsh: D1's $42 of fees would be
$31, and K1's $3.70 would be $2.71. They stay as fixed.

*What it changes in everything before:* every rule in this repository
that buys or sells at somebody else's price was judged at 0.095. At 50¢
that was 2.4¢ a contract. A program now pays 1.7¢, and 0.5¢ until the
end of December. So the closed searches were read again at the new
figures the same day.

*Added at 09:47 UTC: the lower fee reopens none of them.* Exploration,
on the tables of the earlier rounds as they are on disk, with nothing
changed but the fee. A candidate is what it was then: 150 trades or more
in the discovery part, +0.5% or better, z of 3 or more.

| Search, and where it was fixed | Rules with 30 trades or more | Candidates at 0.095 | At 0.0695 | At 0.0209 | The nearest miss |
|---|---:|---:|---:|---:|---|
| News markets (`docs/06`, section 4) | 9,530 | 0 | 0 | 0 | "No" at 90¢ to 99¢ on one answer of several: +2.4% to +2.7% on 166 trades, z 1.6 to 1.7 |
| Sports moneylines (`docs/06`, section 9) | 2,217 | 0 | 0 | 0 | Favourites at 90¢ to 99¢: z 1.7 to 2.2 before September, and level with nothing since |
| Crypto up-or-down (`docs/11`, section 7) | 23,251 | 0 | 0 | 2 | One rule in two widths, below |
| The whole ladder at once, L2 (`docs/11`, section 12) | | one sale in fifteen evenings | the same | the same | The bids near the price are for a tenth of a contract. The fee was never the obstacle |

The two candidates at the lowest fee are one rule: buy "down" in
Bitcoin's fifteen-minute market eight minutes from the end, at 35¢ to
65¢, if "down" had been the dearer side at every minute before. +17% to
+21% on 186 purchases before 3 November, z 2.6 to 3.1, and 24 purchases
in the week after, too few to say anything. Its mirror image, "up" on
the same terms, lost 14% on 206. The same rule five minutes and twelve
minutes from the end lost. On the other three coins it made nothing. It
is one cell of 32,400 that came up alone, and it is not followed.

The two-venue test (`docs/07`) lost 20% before any fee. Following the
ITF trading as a buyer (above, 18 November) would be about level at the
lowest fee, with no t to speak of.

So the fee was not what stood between these searches and a result. What
the new schedule does change is small: a sale in test L4 keeps 0.93¢ a
contract where L3's kept 0.91¢, and closing a position through the API
costs a quarter less than the scripts of D1 and K1 charge.

*The crypto ladders.* The large far bids came back on the evening of the
day test L3 was closed, and stood on five evenings of the nine since.
That is written up in `docs/11_crypto_us.md`, section 13, under today's
date. Those nine evenings were scored before anybody had said what they
should show, so they count for nothing. The rule is tried again as test
L4 (same document, section 14), fixed at 09:33 UTC today and committed
at 09:35, seven hours before its first evening's readings begin: the
first fourteen evenings from 27 November, the fee of an order placed
through the API, and an account that sells only to bids that still stood
two minutes later.

*What runs, and until when.* The recording job was to stop on
3 December. It now stops by itself on 20 December (both job files,
changed at 09:36 UTC today), because K1 cannot reach its count before
then and L4 needs the evenings to 10 December. R2, G1, Q1 and D1 are
read on 2 December as fixed, L4 on 11 December, and a last check-in is
set for 19 December. To stop the job sooner: an empty file
`state/us-rewards/STOP`, or "Disable workflow" for *us-rewards* and
*us-rewards-watchdog* in the Actions tab.

*Added at 14:46 UTC, the same day: the mended recorder, checked.* The run
that began at 13:26 UTC is the first with the changed job file, and it
does what was meant. The earnings recorder reads each of its 108 markets
every 30.0 seconds at the median and 34.5 at the longest, where the run
before it had 36.0 and 51.8. The recorder of the gold, silver and coin
up-or-down markets reads its six markets every 30.0 seconds on two
requests a second, as it did on four. The ladder recorder is running in
the same run for the first evening of test L4. Nothing was scored.

**2 December, 09:18 UTC. Fourth check-in. Four tests are read, each
once, by the bars fixed on 18 November. R2 does not pass. G1 does not
pass. Q1 does not pass. D1 passes only if the wait before a late match is
paid as play, which nobody outside the exchange knows. K1 and L4 have not
reached their counts.**

*Health.* 22 finished runs of the job since the afternoon of
27 November and no error in any recorder's log. One machine was lost, on
28 November at 08:15 UTC.
The job started the next run five seconds later, and the hourly save had
kept everything up to 07:20, so 55 minutes of recording are missing. The
earnings recorder takes 30.0 seconds a round with up to 119 markets. The
watchdog is active. The paper trader's schedule had not fired for twenty
hours and was started by hand. The reward schedule, read at 09:09 UTC,
has the same ten fields: no cap, no minimum volume, and the pools of the
programmes tested here are what they were. The fee page reads as on
27 November. One line on it had not been noted: deposits by card or
wallet cost 2% from 1 December, the first one free.

### R2: does not pass. The account is ahead, and thirteen dates cannot tell that from luck

939 UTR games on 13 US dates, 19 November to 1 December. The bar asked
for a mean result per game above zero with z of 3 by date.

| Account | Reward after the $1 minimum | Games traded against | Fills, held to the result | Net | A game | z by date | Verdict |
|---|---:|---:|---:|---:|---:|---:|---|
| R2-utr, 250 a side | $2,503.83 | 408 of 939 | −$1,377.42 | +$1,126.41 | +$1.20 | 1.37 | **does not pass** |
| R2-top, 100 a side at the best price | $1,874.02 | 545 of 939 | −$2,572.05 | −$698.03 | −$0.74 | −0.85 | **does not pass** |

By date, R2-utr: +$21, +$362, +$307, +$67, −$15, +$370, +$224, +$217,
−$233, +$190, +$97, −$321, −$159. Ahead on nine dates of thirteen. On
27 November it stood at +$1,553 and z 3.4 after eight dates. The five
dates since took $426 off it.

What changed in those five dates, and what did not (described):

| R2-utr, a game | 19 to 26 November, 567 games | 27 November to 1 December, 372 games |
|---|---:|---:|
| Reward by the formula | $2.72 | $2.58 |
| The fills, valued at the last middle before the start | −$1.32 | −$1.29 |
| The fills, held to the result | +$0.02 | −$3.73 |

The reward did not change, and neither did what it costs to be traded
against, measured where the price stood just before the match. What
changed is how the matches ended for the contracts the account was left
holding: level on the first eight dates, $1,386 down on the last five.
That is the result of some four hundred small bets on tennis matches,
and I cannot tell a bad week from a change. The rule holds what it is
filled to the result, so those results are part of the test, and the
test is not passed. Valued at the last middle instead, the account is
+$1,277 and ahead on twelve dates of thirteen. That figure judges
nothing: nobody can sell at the middle. *Corrected the same day:* I first
wrote here that closing each position as a taker before the start would
cost a third to a half of it. Measured on the books of test D1, it would
cost more than all of it, and the middle itself is not a fair measure in
most of these matches. Both are in section 7.

R2-top fared worse, and for a reason that is in the readings. From
27 November the best price in UTR is a more crowded and a more dangerous
place: the paper order there held 27% of the score where it had held
34%, and 36 contracts a game were traded against it where there had
been 20. Its cost at the last middle doubled, from $1.29 to $2.76 a
game.

Beside the judged figures. At every size, R2-utr's rule: 25 contracts
−$259, 50 −$11, 100 +$227, 250 +$1,126, 500 +$1,158. The rehearsal of
the order system on UTR, which picks its own games: $1,908 of reward
after the minimum, −$779 settled. Under a cap at 100% of what the
account itself traded, R2-utr's reward would be $713 and the account
$664 behind. The other programmes at 250 a side: ITF −$1,333 on 2,458
games, e-sports −$1,537, table tennis −$134, doubles +$169, darts +$572,
ATP and WTA +$1,785, of which $1,389 is how the matches ended. And the
caveat of section 4d: the matches of test D1 began 53 minutes after
their first listed start on average and 34 at the median, so if the six
paid hours are counted back from the real start, 14% of R2's resting
time earned nothing and its reward is nearer $2,150 than $2,504.

*What it comes to.* At 250 contracts a side the formula pays about $2.67
a UTR game and being traded against costs about $1.31, on every stretch
of these two weeks. The dollar and a third between them is real on
paper. It is before the risk of what the account is left holding, which
in thirteen dates was as large as the margin itself, and it is all
reward. If the exchange pays what its formula says, these thirteen dates
were $87 a day as the test counts it, for about $5,600 resting by the
estimate of section 3. If it does not, there is nothing here.

### G1: does not pass

16 market-days on 8 dates: gold and silver on 19, 20, 23, 24, 25, 27 and
30 November and 1 December.

| Date | Gold: reward | Gold: fills | Gold: net | Silver: reward | Silver: fills | Silver: net |
|---|---:|---:|---:|---:|---:|---:|
| 19 Nov | $21.13 | −$316.27 | −$295.14 | $16.62 | −$350.34 | −$333.72 |
| 20 Nov | $17.56 | −$92.60 | −$75.03 | $20.84 | −$159.83 | −$138.99 |
| 23 Nov | $13.98 | −$163.77 | −$149.79 | $11.67 | −$224.48 | −$212.81 |
| 24 Nov | $24.55 | −$184.91 | −$160.37 | $16.43 | −$113.28 | −$96.85 |
| 25 Nov | $32.99 | −$276.62 | −$243.62 | $24.42 | −$269.89 | −$245.48 |
| 27 Nov | $17.08 | −$42.78 | −$25.70 | $16.46 | −$47.04 | −$30.57 |
| 30 Nov | $31.85 | −$90.22 | −$58.37 | $8.25 | −$111.86 | −$103.62 |
| 1 Dec | $42.39 | −$285.38 | −$242.99 | $29.33 | −$465.81 | −$436.48 |
| **All** | **$201.52** | **−$1,452.54** | **−$1,251.02** | **$144.03** | **−$1,742.55** | **−$1,598.53** |

−$178.10 a market-day where +$20 was asked, t −6.1. Every one of the
sixteen is behind, by $26 to $436; the worst is silver on 1 December.
$346 of reward against $3,195 lost on 283,427 contracts traded against,
a little over a cent on each. No size does better: at 25 contracts a
side it is −$33 a market-day in gold and −$49 in silver, at 500 it is
−$825 and −$1,077. A cap would change nothing, since the account trades
far more than it is paid. The four coins, described: 52 market-days,
$494 of reward, −$3,456 on fills.

The first thing listed against it on 18 November was that the good
seconds are the dangerous ones. That is all there was to it. An order at
the best price of a market that follows a live price is traded against
by whoever sees the price move first, and the reward for standing there
is a few percent of a pool shared with firms fifty times the size.

### Q1: does not pass, and my note of 27 November said it would

The same 16 market-days. The bar has three parts, and the script that
applies it was committed with the rule on 18 November at 16:52 UTC and
has not been touched since.

| Part of the bar | Asked | Result | |
|---|---|---|---|
| Net result a market-day | $20 or more | +$298.21 | holds, on one ticket |
| What the fills cost, against the reward | a quarter at most | $332.20 against $152.82 | **fails** |
| Market-days with a reward | 4 or more | 12 | holds |

On 27 November I wrote that the lottery ticket of 25 November made the
fills "cost nothing" and that the test would therefore read as a pass. I
wrote that from memory of my own bar, and it was wrong. The script takes
what the fills cost as the losses on the market-days whose fills lost,
and does not set a winning day against them. The words of the bar could
be read either way. The script was the reading fixed in advance, and it
is the one that makes sense: the order is there to earn a reward
cheaply, and it paid out more than twice what it earned.

| Date | Gold: order rested | Gold: reward | Gold: fills | Silver: order rested | Silver: reward | Silver: fills |
|---|---:|---:|---:|---:|---:|---:|
| 19 Nov | 40 min | $14.23 | −$39.03 | 23 min | $6.33 | −$30.00 |
| 20 Nov | never | none | | 58 min | $14.10 | |
| 23 Nov | 106 min | $38.44 | −$31.71 | 80 min | $21.30 | |
| 24 Nov | 1.5 min | under $1 | −$50.00 | 4.5 min | $1.03 | −$30.00 |
| 25 Nov | 23 min | $8.43 | **+$4,950.00** | 56 min | $15.28 | +$0.70 |
| 27 Nov | 3 min | $1.04 | −$30.26 | 2.5 min | under $1 | −$30.00 |
| 30 Nov | 15 min | $5.03 | −$50.00 | 87 min | $22.96 | −$36.39 |
| 1 Dec | 13 min | $4.65 | −$4.80 | never | none | |

Reward $152.82, losing fills −$332.20, the one ticket +$4,950.70: net
+$4,771.32. Without the ticket, −$228.68. On twelve market-days of
sixteen the order was traded against, on ten of them for 3,000
contracts or more, and often within minutes of first resting. With each
order counted as traded
against in full fifty minutes after it first rested (described):
+$7,627, which is the accident of 25 November twice, and −$373 without
it. Section 4b said on 18 November that I expected the real order to
lose. It does on paper too, on every day but one.

### D1: passes only if the wait is paid as play

838 UTR matches on 14 US dates. The script's line: "PASSES ONLY IF PLAY
IS COUNTED FROM THE LISTED START: paid as the six hours before the start
−$0.020 a match, z −0.03; paid as play from the listed start $2.628 a
match, z 3.64".

| At 500 contracts a side | Reward | Fills and their closing | Net | A match | z by date |
|---|---:|---:|---:|---:|---:|
| The wait paid as the six hours before the start | $499.43 | −$516.34 | −$16.92 | −$0.02 | −0.03 |
| The wait paid as play | $2,718.76 | −$516.34 | +$2,202.42 | +$2.63 | 3.64 |

| Matches | Number | Fills and closing | Net, as the six hours before | Net, with the wait as play |
|---|---:|---:|---:|---:|
| The listing showed play when it began | 817 | −$795.80 | −$300.04 | +$1,902.84 |
| Called off before play | 17 | −$45.25 | −$43.16 | −$36.18 |
| Played, and never shown as played | 4 | +$324.71 | +$326.28 | +$335.76 |

Which reading is right is not known. The exchange's help page says the
pool called "live" runs from the start of a game until it settles. It
does not say whether a match that is late has started. Nothing public
says, and no reward statement has ever been seen from here.

What the two weeks do say. Matches began 53 minutes after their first
listed start on average and 34 at the median; a quarter more than 70
minutes; 33 more than three hours. The orders rested in 565 matches of
838. Being there costs something: fills had to be closed in 52 matches,
12,596 contracts, $84 of fees, and where the listing worked that cost
$796 against $496 of the smaller reward. The dearest two were on
30 November, 500 contracts each, $141 and $105, and four matches of
that day cost $365 between them: by the time the listing showed play
the price had run. No match since 20 November was played without the
listing showing it, in 667 more. The four of that day still carry the
careful reading from −$343 to −$17, by luck.

So this is a test whose answer turns on one fact that paper cannot
reach. On the careful reading it is level and not worth an order. On the
other it is the best figure in this repository: about $2.60 a match on
about sixty matches a day.

### K1: six events on two report dates; twelve on five are asked for

| Event | Hours recorded | Book qualified | Share | Reward | Traded against | Fills and closing, fee included | Net |
|---|---:|---:|---:|---:|---:|---:|---:|
| Analog Devices, 24 Nov | 73.6 | 86% | 3.8% | $25.12 | 11 times | +$1.15 | +$26.27 |
| Dell, 24 Nov | 87.8 | 96% | 3.1% | $27.24 | 3 times | −$16.85 | +$10.39 |
| Dick's, 24 Nov | 73.6 | 93% | 3.7% | $24.79 | 4 times | −$16.16 | +$8.63 |
| CrowdStrike, 1 Dec | 254.2 | 98% | 1.4% | $34.30 | 18 times | −$55.36 | −$21.06 |
| Marvell, 1 Dec | 254.2 | 92% | 3.5% | $83.83 | 35 times | −$116.26 | −$32.43 |
| Okta, 1 Dec | 254.2 | 95% | 1.9% | $46.26 | 10 times | −$9.14 | +$37.11 |
| **All six** | | | | **$241.54** | | **−$212.62** | **+$28.92** |

$4.82 an event where $5 is asked, with no t to speak of. Two of the
three of 1 December lost, and both the way section 4c said it could
happen. CrowdStrike's market stood at 40¢ and 41¢ until 23 November and
at 98¢ and 99¢ three hours later, eight days before the report, with
the account 100 contracts short: $57. Marvell's ran from 48¢ to 77¢ on
the day of its report, and at the cut-off the account was 86 contracts
short and bought them back at 83¢ to 92¢ and over, from a book that had
thinned out. Described: at 500 contracts a side the six events
made +$361, because the target is only 500 and the reward grows faster
than the fills. Zscaler's cut-off is at 20:00 UTC today, Broadcom's on
9 December and Micron's on 17 December. That is nine events on five
dates if nothing else is listed, so the count still needs three more
companies.

### L4: five evenings of fourteen, described

The account that is judged collected $0, $15.58, $9.63, $0 and $0 on the
evenings of 27 November to 1 December: $5.04 an evening where $50 is
asked. The large bids on the far brackets have not been there since
24 November. It is read on 11 December as fixed.

### What paper cannot show

- **No reward has ever been paid to anyone here.** Every reward above is
  the filed formula taken at its word. R2's margin and the whole of D1's
  better reading are reward and nothing else.
- **Fills are inferred** from running totals of trading, with our order
  put first in line. That is unkind to an order at the best price and
  kind to one a tick behind, and it is the same rule in every test.
- **Nobody could react to a paper order.** In UTR the best price became
  more crowded from 27 November without any order of ours. With real
  orders there it would not become less so.
- **The exchange can cap a reward** at a share of what the account
  itself trades. No cap and no minimum volume is in the public schedule
  today. Under a cap R2 is behind.

### What follows

Round six tested six ways of being paid for resting orders on Polymarket
US. Four have been read and none is confirmed. One is ahead without
proof (R2, a tick behind the best price before UTR matches), and one
depends on a fact only the exchange knows (D1). Both rest entirely on
the exchange paying what its formula says, and after four weeks of paper
that is the one thing that would tell more than another paper test. The
cheapest ways to learn it are in section 5. Placing a real order is the
owner's decision, and I have placed none.

The recording job runs on for K1, L4 and, from today, test R2c (section
7), which asks R2's question again of new games with a count that can
answer it.

**2 December, 09:45 UTC. Looked at after the verdicts: the earnings
markets, three weeks in.** Exploration on the recordings of test K1, read
once. None of it is tested and none of it changes K1.

*How a new market opens.* 146 markets were read from within six hours of
their listing. Nearly all of them, 141, open the same way: about an hour
after listing, a bid for 500 contracts at 1¢ and an offer of 500 at 99¢,
which is the target size at the last ticks and says nothing. Real prices come
within minutes to a few hours, at first the same price on every strike
of a ladder (86¢ against 99¢ on all five of Broadcom's revenue strikes),
then apart. Whoever is there first with a view does well: the bid of
77¢ on "more than 47 SpaceX launches" was worth 7¢ a day later. But the
sizes are tens of contracts, and under 100 traded in 117 of the 146
markets in their first day. It is not a living.

*Earnings per share.* Nine such markets have settled, each of the form
"above" one figure. Eight paid. A day after listing they had stood at
66¢ on average, and from 29¢ to 91¢. Buying all nine there would have
made 35% and proves nothing at nine: one more miss and it is 18%.
CrowdStrike's went from 40¢ to 98¢ in three hours on 23 November, eight
days before its report. Marvell's went from 48¢ to 77¢ on the day of
its report and then settled at nothing. Somebody knew, or read, what
the first prices did not, and was not always right. That is the risk K1 carries and also, for anyone who
knows these companies' figures better than a placeholder does, the
opportunity. I do not, and have no test for it.

*Prices that contradict each other.* Two kinds, counted over every
half-minute reading, at the fee of an order placed through the API.
A higher "above" strike bid for more than a lower one is offered at: yes,
in 15 events of 19, and the largest is still there, 6,000 contracts of
SpaceX launches at 1.3¢ each, $80. It has stood for four days because
taking it ties up about $6,000 until February for that $80. And every
bracket of a set of which exactly one pays, on offer together for under
a dollar: twice, in Okta's and Micron's ladders, 2¢ to 5¢ a set on 400
to 800 sets, $15 to $32 a time, for some minutes to an hour. That one is
a sure gain with the money back within three weeks, and it is small.
(Twice more, for a minute each, every bracket of a set could have been
sold for a cent or two over a dollar.) In
70 snapshots of the news markets since 11 November there is no case of
it outside the earnings ladders that survives a count of the answers.

*What I make of it.* The earnings markets are the one corner of the
exchange where prices are still being found by hand, and they are too
thin to carry a strategy of their own: tens of dollars at a time. K1
goes on as fixed.

**11 December, 09:36 UTC. Fifth check-in. L4 is read and does not pass.
K1 and R2c have not reached their counts and are described. And the
exchange has cut what it pays on nearly every sports programme from
5 December: UTR's pool is down by two fifths.**

*Health.* 43 finished runs of the job since 2 December, no error in any
recorder's log and no machine lost. The longest gap between two runs was
2.6 minutes. The watchdog is active. The paper trader's schedule had not
fired for fifteen hours and was started by hand. The session that does
these check-ins was moved to a new machine. The project was installed
again and the repository is untouched; the scratch files and the
downloaded history that lived outside it are gone, and no test needs
them.

*The job file, changed today.* The earnings recorder followed 177
markets on its last run. At six requests a second a round of readings
took 30.0 seconds at the median and 30.5 at the longest, which is its
limit of 180 books a half minute, where it stood at three requests on
27 November. It now has nine. The two recorders whose tests are over,
of the gold, silver and coin up-or-down markets and of the ladders, have
one each and are kept as a watch: the first follows six to twelve
markets and needs no more, and a round of the ladders now takes up to
160 seconds where it took 120. The five recorders may still ask nineteen
a second between them. No rule of any test is touched (commit f84aba8).

*The reward schedule, read at 09:33 UTC: the pools were cut.* It lists
40,689 markets in 212 programmes. Between 18:18 and 19:38 UTC on
2 December the exchange made a new version of 84 of them, all of them
sports programmes, in force from 00:00 UTC on 5 December, and the
versions they replace are no longer listed.

| Programme | Pool before | Pool from 5 December |
|---|---:|---:|
| UTR, the day of the match | $10 | $6 |
| UTR, during play | $50 | $30 |
| ATP and WTA, the day of the match | $40 | $32 |
| ITF, the day of the match | $12 | $10 |
| Doubles, the day of the match | $10 | $8 |
| E-sports, before the game | $10 | $8 |
| Table tennis, the day of the match | $5 | $4 |
| NHL, the day of the game | $33 | $25 |

The target sizes, maximum spreads and discounts of the UTR programmes
are what they were. The earnings programme is unchanged at $250 a day
for a target of 500, and so are gold's $1,000 and silver's $750. Each
period now carries an `end` field beside the ten it had; only four
programmes have one set, and two culture programmes with 1,042 markets
between them end on 12 December. There is still no cap and no minimum
volume. The up-or-down programmes over fifteen minutes and one hour that
show in today's reading are not new: they were made on 10 November with
the daily ones, at $8 to $60 against targets of 1,000 to 5,000
contracts, and nothing here follows them.

The new versions were made nine hours after the verdicts of 2 December
were pushed to this repository, which is public. All 84 were made within
eighty minutes, in every sport, and the cuts run from a fifth to two
fifths, so it reads as a budget being set and not as an answer to
anything written here. I cannot tell more than that.

*The fee page* reads as on 2 December: 0.0695 for orders sent through
the API, and 70% of it returned through 31 December, now on combination
trades as well. Nothing says the return goes on into January. One line
of mine was wrong: I wrote on 2 December that a deposit in dollar coins
costs 0.05%. The page says card, PayPal and Cash App cost 2%, the first
deposit free, and bank transfer, Venmo, USDC and wire cost nothing.

### L4: does not pass

Fourteen evenings, 27 November to 10 December. The account that is
judged collected $25.37 in all, $1.81 an evening where $50 is asked, and
lost nothing. The 1¢ bids on the far brackets that made the lead in
November have not been posted since 24 November. The table and the
reading are in `docs/11_crypto_us.md`, section 14.

### R2c: eight US dates of forty, described

| US date | Games | Reward | Traded against in | Contracts | Fills at the result | Net | A game |
|---|---:|---:|---:|---:|---:|---:|---:|
| 3 December | 105 | $264.47 | 56 games | 2,793 | −$400.94 | −$136.48 | −$1.30 |
| 4 December | 91 | $313.21 | 45 | 3,140 | −$448.86 | −$135.65 | −$1.49 |
| 5 December | 87 | $136.88 | 48 | 3,877 | +$113.09 | +$249.97 | +$2.87 |
| 6 December | 55 | $48.53 | 32 | 3,387 | −$202.08 | −$153.55 | −$2.79 |
| 7 December | 110 | $147.22 | 81 | 4,672 | −$8.04 | +$139.18 | +$1.27 |
| 8 December | 105 | $155.70 | 83 | 8,494 | +$80.72 | +$236.41 | +$2.25 |
| 9 December | 106 | $209.74 | 72 | 4,465 | −$129.20 | +$80.54 | +$0.76 |
| 10 December | 74 | $113.68 | 46 | 4,352 | −$27.18 | +$86.50 | +$1.17 |
| **All eight** | **733** | **$1,389.42** | **463** | **35,180** | **−$1,022.50** | **+$366.92** | **+$0.50** |

By date the z is 0.79. Nothing is judged before forty dates and 2,000
games (section 7). The fortieth date is 11 January if every date has
matches, and the check-in is on 13 January.

Two things are not as they were when the test was fixed.

The reward. It was $2.95 a game on 3 and 4 December and is $1.51 a game
on the six dates since. The pool is $6 where it was $10, and the
account's part of the score is about what it was, 53% against 57%.

The fills. The orders were traded against in 63% of the games and for
48 contracts a game. Over the fourteen dates before 3 December it was
44% and 24. Held to the result, the fills have cost $1.40 a game since
3 December and cost $1.73 a game before it.

So a game now pays about what a game's fills cost. Since the cut the
account is in fact ahead, by $1.19 a game, and that is the results
falling its way on six dates: those fills cost 32¢ a game at the result
and $1.94 at the last middle price. The test runs on exactly as fixed
and will be read once. The arithmetic R2 ended with, $2.67 of reward a
game against $1.47 of fills, is no longer the arithmetic of the
programme.

The same cut reaches D1's better reading. If the wait before a late
match is paid as play, it paid $3.24 a match at $50 and would pay about
$1.95 at $30, against 62¢ of fills. D1 was read on 2 December and this
changes nothing in it.

### K1: nine events on five report dates; twelve are asked for

| Event | Hours recorded | Book qualified | Share | Reward | Traded against | Fills and closing, fee included | Net |
|---|---:|---:|---:|---:|---:|---:|---:|
| The six of 2 December | | | | $241.54 | | −$212.62 | +$28.92 |
| Zscaler, 2 Dec | 278.1 | 72% | 1.1% | $20.82 | 16 times | −$2.21 | +$18.61 |
| Broadcom, 9 Dec | 351.4 | 86% | 2.3% | $70.25 | 37 times | −$67.52 | +$2.73 |
| Costco, 10 Dec | 43.7 | 41% | 7.4% | $13.97 | 4 times | $0.00 | +$13.97 |
| **All nine** | | | | **$346.58** | | **−$282.35** | **+$64.23** |

$7.14 an event where $5 is asked, and a t of 0.98 where 3 is asked.
Broadcom is the pattern again: a reward of $70 over two weeks and nearly
all of it given back in the fills of the last day. Described, and not
judged: at 500 contracts a side the nine events made +$471, $52 an
event, with a t of 3.62 and no event behind. That size was not the one
fixed, and it was looked at after the fact.

Oracle's cut-off is on 14 December and those of Cintas, General Mills
and Micron on 17 December. If they are recorded whole that is thirteen
events on seven report dates, and K1 is read at the check-in of
19 December.

### What stands on 11 December

Nothing tested on Polymarket US has passed. Two tests are still running,
both of them on rewards that no one here has ever been paid. The UTR
lead is thinner than it was a week ago, because the exchange pays less
for it. The earnings markets are the only programme left untouched, and
their test is read in eight days.

*Added at 09:55 UTC, the same day: a third test, K2.* K1's scorer has
described other order sizes at every check-in, and at 500 contracts a
side, the programme's whole target, the nine events made +$471 where
the judged 100 made +$64. That is a size picked after the fact. Test K2
(section 8) asks it of events that are not listed yet: K1's rule with
that one number changed, on one-market events listed from 12:00 UTC
today, read once on the first 24 of them, with a bar of $25 an event
and t of 3. It was fixed at 09:54 UTC and committed at 09:55:38 UTC
(7172cb1), and it changes nothing in K1. Before fixing it I tried one
variation on the same nine events, orders that also rest while the book
is paying nobody: more reward and exactly as much more lost, so it is
not in the test. That closes the "third thing to look at" of
18 November, at the end of this section. The recording job now stops
by itself on 1 March 2027 and not on 25 January.

*Added at 11:26 UTC, the same day: the changed job file, checked.* The
run that began at 10:11 UTC is the first with it. The scheduled run
that still carried the old file was cancelled, and nothing failed. On
nine requests a second the earnings recorder reads each of its 177
markets every 30.0 seconds at the median and 31.8 at the longest. In
the run before, on six, the longest was 43.1 seconds and 3% of the
gaps were over 35. The recorder of the gold, silver and coin markets
reads its six markets every 30.0 seconds on one request a second, as
it did on two. The ladder recorder is running and has nothing to read
before 16:30 UTC. Nothing was scored.

**19 December, 09:33 UTC. Sixth check-in. K1 is read and does not pass.
R2c and K2 have not reached their counts and are described. And the
exchange has cut the pool of the earnings programme from $250 a day to
$100, from 18 December.**

*Health.* 38 finished runs of the job since 11 December, no error in any
recorder's log, and 5.5 minutes at the longest between two runs. A run
is recording now and the watchdog is active. The earnings recorder
followed 147 to 177 markets and a round of its readings took 30 seconds
in every run (its count of rounds is within 1% of two a minute), so nine
requests a second are enough and the job file is untouched. The ladder
recorder's log has no line for the run of 15:12 UTC on 11 December. That
run's readings are there, and no test rests on them. The paper trader's
schedule had not fired for six hours and was started by hand.

*The reward schedule, read at 09:16 UTC: the earnings pool is cut.* It
lists 44,561 markets in 225 programmes. At 02:50 UTC on 15 December the
exchange made a new version of the earnings programme, in force from
00:00 UTC on 18 December: **$100 a day for each event, where it was
$250.** The target of 500 contracts, the maximum spread of 6¢ and the
discount of 0.5 are as they were, and the version it replaces is no
longer listed. The same day it made 36 other new programmes, for
markets on finance, the economy, technology and culture, in bands by
pool from $5 to $600 a day, each with a maximum spread of 4.5¢ or
5.5¢ where most had none. They are in force from the same midnight.

UTR's pools are what they were on 11 December: $6 on the day of the
match and $30 during play. Gold's $1,000 and silver's $750 were
unchanged when their recorder last read them, on 18 December; they are
not listed on a Saturday. There is still no cap and no minimum volume.
The `end` field that appeared on 11 December is not in today's reading.

K2 was fixed and committed here, in a public repository, on
11 December, and the earnings pool was cut four days later. It was cut
on the day the 36 others were made, in finance, the economy,
technology and culture alike, so it reads as a budget being set and
not as an answer to anything written here. I cannot tell more than
that.

What the cut does to the tests. Every event K1 counts ended before it:
Micron's cut-off, the last, was at 20:00 UTC on 17 December, four hours
before the new pool came into force, and all thirteen are scored at
$250. Every event K2 will count is listed after it and will be scored
at $100. One thing in the scorer is now off, in lines that no test
counts: it takes one pool for a market, the last recorded, so the
events still open that were listed before 11 December (AMD, Nvidia,
CoreWeave and the events of several markets) show their whole life at
$100, which understates what the formula gave them before 18 December.

*The fee page* reads as on 11 December: 0.0695 for orders sent through
the API, and 70% of it returned "through December 31, 2026". Twelve days
are left and nothing says it goes on. The page lists a small rebate for
orders that rest, by band of volume, and none in the lowest band, where
an account of this size would be. A higher fee on combination trades
from 17 December touches nothing here.

### K1: does not pass

Thirteen events of one market on seven report dates, each recorded
whole, 100 contracts a side (section 4c):

| Event, and the day it reported | Hours recorded | Book qualified | Share | Reward | Traded against | Fills and closing, fee included | Net |
|---|---:|---:|---:|---:|---:|---:|---:|
| Analog Devices, 24 Nov | 73.6 | 86% | 3.8% | $25.12 | 11 times | +$1.15 | +$26.27 |
| Dell, 24 Nov | 87.8 | 96% | 3.1% | $27.24 | 3 | −$16.85 | +$10.39 |
| Dick's, 24 Nov | 73.6 | 93% | 3.7% | $24.79 | 4 | −$16.16 | +$8.63 |
| CrowdStrike, 1 Dec | 254.2 | 98% | 1.4% | $34.30 | 18 | −$55.36 | −$21.06 |
| Marvell, 1 Dec | 254.2 | 92% | 3.5% | $83.83 | 35 | −$116.26 | −$32.43 |
| Okta, 1 Dec | 254.2 | 95% | 1.9% | $46.26 | 10 | −$9.14 | +$37.11 |
| Zscaler, 2 Dec | 278.1 | 72% | 1.1% | $20.82 | 16 | −$2.21 | +$18.61 |
| Broadcom, 9 Dec | 351.4 | 86% | 2.3% | $70.25 | 37 | −$67.52 | +$2.73 |
| Costco, 10 Dec | 43.7 | 41% | 7.4% | $13.97 | 4 | $0.00 | +$13.97 |
| Oracle, 14 Dec | 139.1 | 61% | 4.4% | $39.26 | 20 | −$62.23 | −$22.98 |
| Cintas, 17 Dec | 151.5 | 83% | 2.4% | $30.15 | 10 | −$69.36 | −$39.21 |
| General Mills, 17 Dec | 151.7 | 98% | 3.0% | $46.83 | 9 | −$2.25 | +$44.58 |
| Micron, 17 Dec | 542.0 | 87% | 1.6% | $77.56 | 63 | −$174.03 | −$96.47 |
| **All thirteen** | | | | **$540.37** | **240** | **−$590.22** | **−$49.85** |

**−$3.83 an event where $5 is asked, and a t of −0.36 where 3 is
asked.** Eight events are ahead and five behind. It does not turn on one
event: without Micron, the worst, the other twelve make $3.89 an event
with a t of 0.5.

The nine events of 11 December were $64 ahead. The four since lost
$114: $194 of reward against $308 on the fills and the closing.

*Where the money went.* Two places, and the report is neither.

The first is the weeks before the report. Valued at the last middle
price read before each cut-off, the orders that were traded against
lost $440 over the thirteen events. $355 of that came from orders
traded against more than three days before the cut-off, and $32 from
the last day. Nearly all of it is on one side. What the account sold
was worth $711 more at that last price than it was sold for, and what
it bought was worth $271 more than it cost. Eleven of the thirteen
companies beat the figure in their market's name, the price of "yes"
rose towards the report in most of them, and the people who bought
from the resting offers were right. These prices also move far and
early. In books with the best prices at most three ticks apart,
Micron's moved between 14¢ and 97¢ in three weeks, CrowdStrike's went
from 41¢ to 98¢, and Cintas's fell from 29¢ to 2¢ in one afternoon,
two days before its report.

The second is the closing. The rule sells what the account holds at the
cut-off to the bids as read, or buys it back from the offers, as far
down the book as it takes. By then the firms have gone.

- Micron's book at its cut-off held no offer, and bids for 177
  contracts at 41¢ and 40¢, for a contract the account had bought at
  93¢ the day before and which paid a dollar that evening. The account
  sold its 100 at 41¢.
- Cintas's held no bid, and offers for 50 at 24¢, 17 at 30¢ and the
  rest at 99¢, for a contract the account had sold at 2¢ on
  15 December and which paid nothing. It bought its 100 back for $50.
- Oracle's held offers for 29 contracts in all. The account had sold
  100 at 70¢, bought back 29, and the other 71 went to the result,
  which was a dollar.

The closing, its fee, and what could not be closed and went to the
result cost $150 over the thirteen events, $121 of it in these four.
A closing that cost nothing would not have passed the test either:
with every position valued at the last middle price before its cut-off
the thirteen events make $7.75 an event with a t of 1.1.

*Described, and not judged.*

| A side | Reward | Fills and closing | Net | An event | Worst event | t |
|---:|---:|---:|---:|---:|---:|---:|
| 25 | $128.64 | −$140.70 | −$12.06 | −$0.93 | −$28.31 | −0.34 |
| 50 | $269.14 | −$285.97 | −$16.83 | −$1.29 | −$49.55 | −0.26 |
| 100, which K1 judges | $540.37 | −$590.22 | −$49.85 | −$3.83 | −$96.47 | −0.36 |
| 250 | $1,239.00 | −$1,387.14 | −$148.14 | −$11.40 | −$207.51 | −0.43 |
| 500 | $2,261.11 | −$2,432.87 | −$171.76 | −$13.21 | −$406.88 | −0.27 |

Every size is behind. At 500 a side the nine events of 11 December
made +$471, and that figure is what test K2 was built on. The four
events since lost $643 there: Cintas −$407, Micron −$298, Oracle
−$174, General Mills +$236.

Under a cap at a tenth of what the account itself trades, the reward at
100 a side falls from $540 to $459. Under a cap at half of it,
nothing changes. The fourteen events of several markets that were
recorded whole, with the pool divided evenly between their markets
(an assumption), made $436 of reward against $666 on the fills:
−$230, five ahead and seven behind.

*What paper cannot show* is as it was: no reward has ever been paid to
anyone here, "for each event" is the help page's word, and a real order
is seen where a paper one is not. None of it can help a test that fails
with every cent of the reward counted as paid.

### R2c: sixteen US dates of forty, described

| US date | Games | Reward | Traded against in | Contracts | Fills at the result | Net | A game |
|---|---:|---:|---:|---:|---:|---:|---:|
| 3 to 9 December, seven dates, as on 11 December | 659 | $1,275.74 | 417 games | 30,828 | −$995.32 | +$280.42 | +$0.43 |
| 10 December (104 games now, 74 on the 11th) | 104 | $151.42 | 69 | 5,646 | −$197.09 | −$45.66 | −$0.44 |
| 11 December | 104 | $177.92 | 79 | 7,463 | +$156.74 | +$334.66 | +$3.22 |
| 12 December | 104 | $151.32 | 74 | 9,997 | −$820.99 | −$669.68 | −$6.44 |
| 13 December | 77 | $88.69 | 53 | 5,425 | +$275.68 | +$364.37 | +$4.73 |
| 14 December | 113 | $177.15 | 77 | 5,899 | −$1,006.83 | −$829.67 | −$7.34 |
| 15 December | 112 | $212.85 | 76 | 7,866 | +$405.75 | +$618.60 | +$5.52 |
| 16 December | 112 | $210.19 | 76 | 7,999 | −$432.20 | −$222.01 | −$1.98 |
| 17 December | 90 | $121.88 | 56 | 6,183 | −$203.53 | −$81.66 | −$0.91 |
| 18 December, so far | 44 | $84.20 | 24 | 2,486 | +$281.96 | +$366.16 | +$8.32 |
| **All sixteen** | **1,519** | **$2,651.36** | **1,001** | **89,792** | **−$2,535.83** | **+$115.53** | **+$0.08** |

By date the z is 0.08, with eight dates ahead and eight behind. Nothing
is judged before forty dates (section 7). The fortieth is 11 January if
every date has matches, and the count of 2,000 games will be passed
well before it.

The reward has been $1.57 a game on the fourteen dates since the pool
was cut, against $2.95 on the two before. The orders are now traded
against in two games of three, and for more contracts each week: 30 a
game on 3 and 4 December, 54 on 5 to 10 December, 71 on 11 to
18 December. Held to the result, the fills have cost $1.27 a game
since the cut. Valued at the last middle price they cost $2.79. So
the account is level only because the results have fallen its way: at
the last middle price it is $1,316 behind over the sixteen dates,
87¢ a game. The test runs on exactly as fixed and will be read once.

### K2: no event yet, and its pool is two fifths of what it was

No market on a company's figures has been listed since 00:57 UTC on
11 December, eleven hours before K2's start, so K2 has no event. The
next ones should come with the reports of the middle of January.

Three things are known today that were not known when it was fixed.

- **The pool is $100 a day and not $250.** Every event K2 counts will
  be scored at it.
- **The size it tests no longer looks better than K1's.** On thirteen
  events 500 a side is $172 behind, where on nine it was $471 ahead.
  Most of the difference is closings in emptied books, which a position
  five times the size meets five times over.
- **Both together.** At $100 a day the thirteen events' reward at 500
  a side would have been about $904, against $2,433 lost: −$118 an
  event. A smaller pool may also draw fewer firms and leave a larger
  share, which this arithmetic leaves out.

K2 was fixed to ask whether a size picked after the fact holds on new
events, and four events it does not count have answered much of that
already. Its rule and its bar stand and it will be read once, when its
24 events on 8 dates are in. I do not expect it to pass, and I am
saying so before any of its data exist. After R2c is read in the middle
of January, K2 will be the only test the recording job is kept running
for.

### What stands on 19 December

Nothing tested on Polymarket US has passed. Six of this round's eight
tests have been read, and none passes outright. The two still running
are both on rewards that no one here has ever been paid, and the
exchange has cut the pool under each of them since it was fixed: UTR's
by two fifths on 5 December, the earnings programme's by three fifths
on 18 December. R2c is level after sixteen dates. K2 has no event.

It has been the same in tennis, in gold and silver and in company
earnings. What the formula pays a small order at or near the best price
is about what that order loses to the people who trade against it, and
where a few weeks of paper showed a margin the exchange has since cut
the pool. What only a real account could show has not changed. What it
would be worth to know has: on paper there is no longer a margin in
either programme for a paid reward to confirm.

One thing in K1's losses points somewhere else, and it is not about
rewards. The resting offers lost because "yes" was too cheap: eleven
companies of thirteen beat the figure in their market's name, and the
first offers in books with firms in them averaged about 60¢. Whether
that is a pattern or one good season is the next thing to look at.

*Added at 11:04 UTC, the same day: that lead, followed. Most of it is one
good season. One part of it may be more, and a test is fixed on that
part in section 9.* What follows is exploration after the fact and
proves nothing either way.

**What the recordings show.** The figure in each of these markets is the
analysts' consensus on the day the market is made, and the question is
whether the company beats it. The recorder has seen sixteen such events
with their results. A buyer of 100 "yes" at the first book with firms
in it paid 65¢ on average and was paid in fourteen: +21¢ a contract
after a fee of 0.11, with a t of 3.1. That is the number that made this
worth a look, and it is the best of five moments tried.

Most of it came at the reports. Thirteen of the sixteen had a price a
day before the cut-off. Up to that day the purchase was 6¢ ahead after
the fee, with a t of 1.1. Then eleven of the thirteen paid where those
prices said nine would, which luck does about one time in seven.

**What polymarket.com's record says.** It has listed the same question
on the same figures since September 2025, and its catalogue and prices
are public. 1,664 such markets have closed and 73% paid "yes". On the
1,625 that had a price between 3¢ and 97¢ a day before they closed:

| Price of "yes" a day before the close | Markets | Average price | "Yes" paid |
|---|---:|---:|---:|
| 20¢ or less | 51 | 13¢ | 8% |
| 20¢ to 40¢ | 140 | 31¢ | 37% |
| 40¢ to 50¢ | 109 | 46¢ | 51% |
| 50¢ to 60¢ | 118 | 55¢ | 58% |
| 60¢ to 70¢ | 182 | 65¢ | 70% |
| 70¢ to 80¢ | 294 | 76¢ | 77% |
| 80¢ to 90¢ | 420 | 85¢ | 87% |
| 90¢ to 97¢ | 311 | 93¢ | 95% |
| **All** | **1,625** | **71.1¢** | **73.4%** |

By the day before the report that crowd has these questions right: 2¢
in its favour, a t of 0.9 when each week counts once, and nothing left
after a fee. Polymarket US stands at the same level. On the eleven
shared questions with a book a day before the cut-off its middle price
averaged 77¢ and polymarket.com's 79¢. Question by question the two
differed by 8¢ on average, one way or the other.

**The first prices are another matter, in three seasons of five.** A day
after a market was listed, polymarket.com quoted "yes" between 20¢ and
60¢ in 568 of them. Those quotes averaged 48¢ and 62% paid: 12¢ a
contract after the US fee, with a t of 3.6 by week. By the day before
the close the price itself had risen by 9¢ more than the fee (t of 4.3
by week). Quotes above 60¢ were fair (1,018 markets, +1¢), and under
20¢ there were only fifteen. By the quarter in which the market closed:

| Markets closing in | Quotes of 20¢ to 60¢ | Average quote | "Yes" paid | Held to the result, after the fee | To the day before the close, after the fee |
|---|---:|---:|---:|---:|---:|
| October to December 2025 | 127 | 48¢ | 68% | +17¢ | +9¢ |
| January to March 2026 | 62 | 48¢ | 53% | +2¢ | +8¢ |
| April to June 2026 | 173 | 50¢ | 70% | +17¢ | +16¢ |
| July to September 2026 | 83 | 47¢ | 59% | +10¢ | +4¢ |
| October to December 2026 | 118 | 45¢ | 51% | +3¢ | +1¢ |

The last row is the warning, and it was earned honestly. My first pass
over these markets left out 331 of them, all but one listed from
September 2026 on, because the scratch script did not read the way
their dates are written. On the rest, quotes of 3¢ to 60¢ had made 14.1¢
after the fee (443 markets), or 12.4¢ without the quotes at 49¢ to 51¢
(232). Before fetching the prices of the 331 I wrote those two numbers
down as what would be read on them. They came out at 2.0¢ (140 quotes,
t of 0.5) and 2.4¢ (119). So the pattern failed the one check it was
given in advance, and it failed it in the season in which Polymarket US
has been listing these markets. Two more cautions: 232 of the 568
quotes stood at 49¢ to 51¢, which is often the middle of an empty book
(without them: 10¢ held to the result, t of 3.8 by week), and a quote
is not an offer.

**Where Polymarket US differs.** Its books have firms in them within
hours, because the reward programme pays for a tight book. In twelve of
the sixteen events listed while the recorder ran, the first tight book
came two and a half to four hours after the listing. It had 595
contracts or more on offer within three ticks every time, and in ten of
sixteen the same offer was still there a day later. Seven first offers
were at 60¢ or less, and five of those paid. If the first prices are
too low there, they can be taken at a size that matters and without
hurry. Nothing else found in this project has had both.

**23 November, and part of K1's loss.** CrowdStrike and Zscaler
published their quarters nine days before the dates in their markets'
names, with the news that the first was buying the second. I have this
from news reports of that day and from an earnings calendar, which gives
5:30 a.m. in New York, 10:30 UTC; I did not read the releases
themselves. polymarket.com had CrowdStrike's "yes" at 83¢ by 10:49 UTC
and closed the market as "yes" at 15:54. On Polymarket US "yes" stayed
on offer at 41¢, 1,600 to 1,900 contracts of it within three ticks,
until 16:41: six hours after the result was public. About 320 contracts
were bought in that time, and at 17:00 the book stood at 98¢ bid.
Zscaler's stayed on offer at 88¢ to 92¢ until 17:43. One of those
offers at 41¢ was K1's: most of its $55 loss on CrowdStrike is this,
and it is the "58¢ in three hours" of section 8. It took a merger, so
it is not a rule that can be tested. It is worth knowing all the same:
the firms that quote these books were not watching the news, and a
result that arrives off schedule stood unpriced for six hours.

**What is fixed.** Test E1, section 9: on the single-question earnings
markets listed from 12:00 UTC today, buy 100 "yes" at the first tight
book if it offers them at 20¢ to 60¢. On the events seen so far that
rule would have made six purchases, of which four paid; they are the
events it was drawn from and count for nothing. I put its chance of
passing at about one in ten, and section 9 says how that was worked
out.

How it was done, so that it can be done again: the closed events tagged
"earnings" from polymarket.com's public catalogue; for each market, the
quoted price of "yes" a day after its start, and three days and one day
before it closed, from the public price endpoint; the US side from the
recorder's books in `state/us-kpi`, with a book called tight when the
best prices are at most three ticks apart and 100 contracts stand
within three ticks of the best on each side.

*Added at 11:22 UTC, the same day: the two exchanges side by side. No
rule comes out of it.* Exploration again. After 23 November the obvious
question was whether Polymarket US follows polymarket.com in general,
so that the larger crowd's price could be used as a signal. For the
thirteen single-question earnings markets with a twin there I set
polymarket.com's quoted price, every five minutes, beside the US book.

- **They are two separate crowds.** Over 23,464 five-minute readings
  polymarket.com stood 8¢ above the US middle price on average, and the
  two were 10¢ or more apart 41% of the time, for days on end, with
  thousands of contracts on the US side. Nobody can trade on both.
- **The US price does not follow within a day.** Where 100 "yes" could
  be bought on Polymarket US for 10¢ less than polymarket.com's quote
  after the fee (30 market-days), the US price a day later was 3.5¢
  higher, and two events with news are all of that. General Mills stood
  at 59¢ against 71¢ to 84¢ for most of six days and did not move. Held to the
  result those purchases made 17¢, which is the same good season again.
  Where the US bid stood 10¢ above (10 market-days), selling made
  nothing in a day and lost 10¢ at the results.
- **Results that come off schedule are rare.** 26 of polymarket.com's
  1,664 markets, 1.6%, closed three days or more before their own end
  date. On Polymarket US that is one or two events a season.

So what happened on 23 November stays a fact and not a rule: a result
arrives early perhaps once or twice a season, and when it does the US
book may stand still for hours. It cannot be tested on paper in any
useful time. It would take a live account and a program that watches for
it, and both are the user's decision.

How it was done: polymarket.com's public price history in five-minute
steps for each twin, carried forward for at most an hour; the US side
from `state/us-kpi`, the price of 100 contracts within three ticks of
the best; a stretch counts if it lasted ten minutes or more, and the
first of each market, side and day is taken.

*Added at 12:06 UTC, the same day: a closer look at the two exchanges, and
a test after all.* The note above asked whether the US price follows
polymarket.com within a day. It does not. What I passed over is the other
question: which of the two is right at the results. Three things, all
exploration:

**polymarket.com's price has a record, and the US price stands under
it.** Three days before the close, over 1,602 finished markets on the
same question:

| polymarket.com's price | markets | average price | paid "yes" |
|---|---|---|---|
| under 30¢ | 95 | 19¢ | 20% |
| 30¢ to 50¢ | 195 | 40¢ | 43% |
| 50¢ to 70¢ | 297 | 61¢ | 66% |
| 70¢ to 85¢ | 489 | 78¢ | 81% |
| 85¢ and over | 526 | 90¢ | 91% |

It sorts the markets, and it is a few cents low in every range and in
four seasons of five. On the thirteen questions both exchanges listed,
Polymarket US stood 8¢ lower still on average. Both cannot be right, and
only one has a record. The thirteen themselves cannot say which: a day
before the cut-off, on the eleven that can be compared, the two prices
were equally good (squared error 0.080 and 0.079).

**Micron, 27 to 29 November.** Somebody sold "yes" on Polymarket US
through the bids on the Friday and Saturday after Thanksgiving: 11,500
contracts late on the 27th, the last at 67¢, and 15,400 late on the
28th, the last at 37¢. In between the best bid stood at 11¢ to 40¢ for
fifteen hours and "yes" was on offer far below where it had traded: 300
contracts at 60¢ or less in the small hours UTC, more than 1,000 from
late morning, the cheapest at 15¢. From 06:00 to past 13:00 UTC on
the 28th nothing traded at all. polymarket.com stood at 88¢ to 93¢
throughout. The US book was back at 90¢ that evening and, after the
second wave, at 85¢ by 03:00 on the 29th, and Micron paid. I know of
nothing that happened to Micron on those days and did not look for
news. A buyer who compared the two exchanges had hours.

**polymarket.com forgets.** It serves the five-minute price history of a
market for some weeks after the close (four weeks at least) and only
twelve-hour steps after that (markets closed in May and August). Any
test that uses those quotes has to store them as it goes.

The first rule I wrote from this bought when polymarket.com's quote
stood 10¢ above the US price a day after the US listing. Run on the old
markets it bought six, all within four hours of that first day ending,
when polymarket.com's own market was 7 to 26 hours old and its quote was
still its opening one: 77¢ to 89¢ at the end of the first day in all
five I looked at, whatever the company, and anywhere from 48¢ to 88¢ a
few days later. That is E1 again under another name.
The rule of section 10 waits until both markets are two days old and
takes the median of polymarket.com's last day. It was changed before
anything was fixed.

*Added at 12:14 UTC, the same day: two more things looked at, and
nothing in either.* Exploration.

- **A cheap offer needs an outside yardstick.** Micron suggests buying
  whatever is offered far below a market's own recent price. In the 232
  markets on company figures recorded since 18 November (revenue, units
  and the like as well as earnings per share), the 100 cheapest "yes"
  stood 10¢ or more under the market's own median of the day before, for
  half an hour, 42 times. A day later the price was higher in a quarter
  of those, and the purchase was 2¢ behind on average. Nearly all were a
  market moving to a new price and staying there. At 20¢ or more it
  happened 18 times, and of the fourteen with a price a day later only
  Micron came back. Without another crowd's price to say which fall is
  a seller and which is news there is nothing in it. E2 has that
  yardstick, and only for earnings per share.
- **The thresholds of one event do not cross.** Thirty-four events list
  several thresholds of one figure. If "yes" on a lower threshold and
  "no" on a higher one cost less than $1 together, the pair cannot
  lose. After both fees that was so in 44 stretches, by half a cent on
  average, and never by 2¢ for as long as half an hour. The firms keep
  them in line.

*Added at 09:11 UTC on 20 December: the quotes job asks every two hours
now, and no market that can count has been listed yet.* E2's small job,
*e2-quotes*, was to run once a day at 05:41 UTC. On its first morning
GitHub had still not started it at 09:04 UTC. That is how GitHub treats
this repository: over the 39 days to 19 December it started the two jobs
that ask every quarter of an hour three times a day at the median, and
the one that asks every two hours twice a day, at least once on each of
those days. So the job asks every two hours from now on, and a run that
finds nothing new commits nothing. It was started by hand at 09:05 UTC
and found nothing new. Nothing was lost, because polymarket.com serves
these quotes for weeks, and nothing in E2's rule or bar changes.

Neither E1 nor E2 has a market yet. The exchange's own public list shows
no earnings market listed since 11 December, and the recorder holds
every open one but eight from August, on drinks sold at the US Open,
which have no quotes. The three open markets of one question on earnings
per share, AMD, Nvidia and CoreWeave, were listed on 26 November, before
either rule, and are described only. Last quarter the other sixteen were
listed between one day and three weeks before the report, so the first
that can count are expected in January.

One thing to watch, which changes no rule: the recorder finds its
markets in the reward schedule. Every earnings market so far has been in
it. If the exchange lists one outside it, the recorder will not read it
and it cannot count. Each check-in compares the two lists.

*Added at 09:01 UTC on 22 December: the two-hourly timetable is being
started, and the recorder holds what was listed.* In the 48 hours since
the change GitHub started *e2-quotes* seven times by its timetable,
three times on 20 December, three on the 21st and once so far on the
22nd, and every run succeeded. None found anything new to store. On
21 December Polymarket US listed ten markets, two events of five
thresholds each, on Anthropic's operating cash flow for 2026 and its
revenue for 2028. Both are in the reward schedule, the recorder holds
all ten, and it first read them 24 and 46 minutes after their listing.
Neither asks about earnings per share, so E1 and E2 still have no
market that can count.

One thing the scan of the reward schedule showed after the rules were
fixed, which changes nothing in them: of 15,929 open markets in daily
programmes, many are paying nobody at the moment they were read, because
one side does not hold the target size or the two sides are too far
apart. Three quarters of the daily Bitcoin brackets, 21 of 27 earnings
markets, 84 of 100 markets on the 2028 state winners. Making such a book
qualify takes the whole target size on both sides, which is market making
with a view on the price and not what either test does. It is noted here
as a third thing to look at once these two have reported.

## 7. Test R2c: the same account on new games, fixed at 09:44 UTC on 2 December

**Fixed before any game it counts had been played.**

### Why another test

R2 was read today and did not pass: +$1.20 a game, z 1.37 (section 6).
Its bar asked for z of 3 on at least twelve dates. The thirteen dates
show how much the account's result swings from one date to the next:
$3.16 a game. With that much swing, twelve dates could only have shown z
of 3 for a margin of $2.70 a game or more. The test was too short for
the size of the thing it was looking for. That is a fault in my design
of 18 November, made from one week in which the account had been ahead
on six or seven dates of seven.

The owner's instruction is to keep the paper trading running until there
is a significant result. A test that is read again until it passes is
not a test. So this is a new one, with its own games, its own count and
its own bar. R2's games are not in it.

### What was looked at before this was fixed

R2's thirteen dates, in every way section 6 reports them. And, today, two
ways of deciding sooner than the results of the matches allow. Neither
works, and both say something about this market.

*Valuing the fills at the last middle before the start.* UTR books are
too thin for that. Ten to fifteen minutes before the first listed start,
on 976 matches recorded for test D1, the best bid and the best offer are
for two contracts each at the median. They stand a cent apart and mean
little. The prices at which 250 contracts could really be sold and
bought are 14¢ apart at the median, and in a quarter of the matches one
side has no depth at all. 62% of the contracts R2-utr was filled for
were in matches of that kind. Their fills read −$1,090 at the last
middle and −$22 at the result. In the matches with deeper books it was
the other way round: −$140 at a middle that asks for size, −$1,082 at
the result. A measure that far from the result in both directions is not
one I can judge by, and the figure "at the last middle" in section 6 is
worth no more than that.

*Closing what is left as a taker.* Selling 250 contracts in such a book
costs 7¢ a contract below the middle at the median, where the whole
reward for a game is about half a cent for each contract resting. An account in this
market either holds what it is filled to the result or works out of it
with resting orders, which is what the rule does.

So the result of the match is the only fair measure of a fill, and it is
a noisy one. Only more matches can settle it.

### The test

1. **The account** is R2-utr exactly: the rule of R1 (`docs/09`, section
   5), UTR matches only, 250 contracts a side, the same recorder and the
   same script.
2. **The games** are UTR games whose start, as last recorded, is on or
   after 3 December 2026 (US Eastern).
3. **The measure** is R2's: for each game the reward after the $1
   minimum plus the fills at the result. Each US date is one
   observation.
4. **The count.** The first forty US dates from 3 December on which UTR
   games were played, and at least 2,000 games. That is 11 January if no
   day is empty. A forty-first date is not read.
5. **The bar.**

> R2c passes if the mean result per game is above zero with z of at
> least 2.5.

One look, at the first check-in after the fortieth date.

### Why 2.5 and not 3

R2 asked for 3 because five tests were read side by side and any of them
could have come up by luck. This is one account, named in advance, on a
question that has been asked once. z of 2.5 is one chance in 160 of
being luck. I am lowering the figure and saying so. The script prints z,
and whoever reads the result can hold it to 3.

### What it can show, worked out now

- If the true margin is what R2 averaged, $1.20 a game, forty dates give
  z of about 2.4, and the test passes about one time in two.
- If it is the $2.74 of R2's first eight dates, it passes nearly always.
- If it is nothing, it passes one time in 160.

So a pass will mean something, and a fail with the account still ahead
will not mean much. If it is ahead and unproven, the two periods are
reported together, described. If it is behind, the lead is dropped.

A pass would say that the reward by the exchange's formula is larger
than what the orders lose. It would not say that anyone is paid.

### What runs, and until when

The recording job was to stop on 20 December. It now stops by itself on
25 January 2027, which leaves room for days without UTR matches round
the holidays. Checks are set for 11 December (L4), 19 December (K1) and
13 January (R2c). To stop the job sooner: an empty file
`state/us-rewards/STOP`, or "Disable workflow" for *us-rewards* and
*us-rewards-watchdog* in the Actions tab.

## 8. Test K2: K1's rule at the target size, on events not yet listed, fixed at 09:54 UTC on 11 December

**Fixed before K1 is read. It changes nothing in K1, whose rule, size and
bar are as section 4c wrote them on 18 November.**

### Why another test

K1 rests 100 contracts a side. That size was chosen on 18 November for a
small account, before anything was recorded. Its scorer has also
described four other sizes at every check-in, and on the nine events
finished so far the result grows with the size faster than the cost
does:

| A side | Reward | Fills and closing | Net | An event | Worst event | t |
|---:|---:|---:|---:|---:|---:|---:|
| 25 | $85.46 | −$72.88 | +$12.58 | $1.40 | −$6.62 | 0.76 |
| 50 | $175.82 | −$146.52 | +$29.30 | $3.26 | −$12.35 | 0.93 |
| 100, which K1 judges | $346.58 | −$282.35 | +$64.23 | $7.14 | −$32.43 | 0.98 |
| 250 | $775.00 | −$578.49 | +$196.51 | $21.83 | −$25.10 | 1.90 |
| 500 | $1,392.70 | −$921.53 | +$471.17 | $52.35 | +$10.81 | 3.62 |

The reason was in section 4c from the start. The programme's target is
only 500 contracts, so 500 a side is a whole target and holds 4% to 26%
of the score, where 100 holds 1% to 7%. And almost nothing trades there:
an order five times the size was traded against for three and a half
times the contracts.

It proves nothing. It is the best of five sizes, picked after the fact,
on nine events. K2 asks the same of events that are not listed yet.

### What was looked at before this was fixed

- The table above, and the nine events one by one at 250 and 500 a
  side. At 500 all nine are ahead, by $11 to $130. Marvell's fills cost
  $323 there and its reward was $345.
- One variation, tried today on the same nine events: letting the orders
  rest also while the book does not qualify without them, which 500 a
  side would make it do. There were few such moments, 51 hours of 1,671,
  taking those with the best prices at most three ticks apart. At 500 a
  side they paid $262 more reward and cost $262 more in fills. The firms
  are away when it is dangerous to be there. The rule stays as it is.

### The test

K1's rule in every point (section 4c: rules 1 to 4 of test G1, the
cut-off before the report, the closing with its fee of 0.095, the
reward by the filed formula with its $1 minimum), and one number
changed: **500 contracts a side**. The account never holds more than 500
either way.

An event counts if it is one market, was **listed at or after 12:00 UTC
on 11 December 2026**, and was recorded whole as section 4c defines it.
An event listed before that counts for nothing here, whenever its
company reports. That leaves out Oracle, Cintas, General Mills, Micron,
AMD, Nvidia, CoreWeave and Take-Two's record, all of which I have
watched part of.

Report dates are taken in order. The test is read on the dates up to and
including the first at which **24 events on at least 8 report dates**
are finished, once every event of those dates has its result.

> K2 passes if the net result (reward after the $1 minimum, plus what
> the fills and the closing made) averages **at least $25 an event, with
> t ≥ 3**, each event counting as one observation.

One look, at the first check-in after that. `scripts/us_kpi_score.py`
prints it after K1 under its own heading, and the constants are in the
script.

### Why $25

500 contracts a side ties up $500 at most in one event, for days or
weeks, and a dozen events can be open at once. $25 is five times K1's
bar for five times its size. Below it this is not worth a program and a
key.

### What it can show, worked out now

- If the truth is what the nine events showed, $52 an event with a
  spread of $43 between events, 24 events give a t near 6 and the test
  passes nearly always.
- If it is $35 an event, it passes four times in five. If it is $25, two
  times in five.
- If there is nothing, it passes about once in 500.
- If one event in twenty loses $300, which is 500 contracts caught by a
  jump of 60¢, the true figure is $35 an event and the test passes one
  time in three. One such loss among the 24 leaves a mean near $38 and a
  t near 2.2: no pass.

So a pass would mean something, and one bad jump is enough to deny it,
which is right for a position that can lose five times its average
gain in an afternoon.

### What is known against it

- **The size was chosen after the fact.** That is what the test is for.
- **All of it is reward.** At 500 a side the nine events collected
  $1,393 by the formula and lost $922 on the orders traded against. No
  reward has ever been paid to anyone here.
- **A real order for 500 at the best price is seen by everyone.** A
  paper one is not. The firms can step in front of it, and somebody who
  would not bother to take 30 contracts may take 500.
- **A jump before the report costs five times what it cost K1.**
  CrowdStrike's 58¢ in three hours, eight days before its report, would
  be $290 on a full position.
- **The pool can be cut**, as every sports pool was on 5 December.
- **A cap.** Under a cap at a tenth of what the account itself trades,
  the nine events' reward at 500 a side falls from $1,393 to $1,153,
  because at this size the account does trade. Under a cap at half of
  it, nothing changes. Described, as before.

### What runs, and until when

The same recorder as K1, on nine requests a second from today. The
recording job was to stop on 25 January 2027. It now stops by itself on
1 March 2027, because the events K2 needs will mostly be listed for the
reports of late January and February. Checks are set for 19 December
(K1) and 13 January (R2c), and K2 is described at each. To stop the job
sooner: an empty file `state/us-rewards/STOP`, or "Disable workflow"
for *us-rewards* and *us-rewards-watchdog* in the Actions tab.

## 9. Test E1: buy the first offers of "yes" at 20¢ to 60¢ in the earnings markets that are one question, fixed at 11:04 UTC on 19 December

**Fixed before any market it counts is listed. It changes nothing in R2c
or K2, whose rules and bars are as sections 7 and 8 wrote them.**

### Why another test

K1, K2 and R2c rest orders and are paid, on paper, by a reward. This one
takes a price and holds it. It comes from the one lead in K1's losses
(section 6, 19 December): the firms that quote these markets sold "yes"
too cheaply in the first hours, and K1's paper orders stood beside
theirs.

Three things make it worth a test, and none of them is proof:

- polymarket.com's record of the same question. Over five seasons its
  quotes of 20¢ to 60¢ a day after listing were 9¢ under where the price
  stood a day before the result, after the US fee, and 12¢ under what
  the markets paid.
- On Polymarket US the first book with firms in it has had 595 contracts
  or more on offer, and in ten events of sixteen the same offer stood a
  day later. A paper purchase of 100 there is one a real account could
  have made.
- It costs nothing to run. The recorder that K2 needs reads these books
  already.

### What was looked at before this was fixed

All of it is in section 6 under 19 December. In short:

- The sixteen single-question earnings events Polymarket US has finished
  since 18 November. Under the rule below six would have been bought:
  CrowdStrike, Marvell, Broadcom, Oracle, Cintas and General Mills. Four
  paid. A contract made 22¢ held to the result, 9¢ at the mark, and 7¢
  sold to the bids at the mark. Nearly all of the 9¢ is CrowdStrike,
  whose result came nine days early and so before its mark. The other
  five together made nothing at the mark. Dick's, offered at 52¢, had
  its first tight book 71.8 hours before its cut-off and the rule leaves
  it out; it paid. CoreWeave, first offered at 22¢ on 26 November, is still
  open. These are the events the rule was drawn from.
- polymarket.com's 1,664 closed markets on the same question, with the
  table by season in section 6. The latest season is the weak one: 3¢
  held to the result and 1¢ at the mark, on 118 quotes.
- The range. Under 20¢ polymarket.com has fifteen quotes, which lost 5¢
  each. Over 60¢ its quotes were fair. The range was chosen after seeing
  this.
- The bar itself, tried on polymarket.com's record ("What it can show",
  below). The first bar I wrote had no condition by week. It was changed
  before anything was fixed, for the reason given there.

### The test

**A market counts** if it is the only market of its earnings event, asks
whether earnings per share come in above a figure, was **listed at or
after 12:00 UTC on 19 December 2026**, and was first read by the
recorder within six hours of its listing. AMD, Nvidia and CoreWeave were
listed on 26 November and count for nothing.

**The first tight book decides.** A book is tight when the market is
open, its best bid and best offer are at most three ticks apart, and 100
contracts stand within three ticks of the best price on each side. At
the first reading with a tight book before the cut-off of section 4c:

- if 100 "yes" taken from the offers as read cost **between 20¢ and
  60¢** a contract on average, and the cut-off is at least 72 hours
  away, the account buys them;
- otherwise that market is never bought, whatever its book does later.

The purchase pays the fee of an account in the app, 0.11 × price ×
(1 − price) a contract, and is held to the result. Nothing is sold.

**The mark.** The middle of the last tight book read at least 24 hours
before the cut-off, taken once the recorder has read the market that
far.

**What is judged**, a contract and a purchase: the mark, less the price
paid, less the fee.

Report dates are taken in order. The test is read on the dates up to and
including the first at which **40 purchases on at least 10 report dates
in at least 6 weeks** have their mark and their result. If that has not
come by 15 June 2027, it is read then on what there is, provided that is
at least 25 purchases on 8 report dates in 5 weeks. Otherwise it ends
without a verdict.

> E1 passes if the purchases made **at least 5¢ a contract at the
> mark**, with **t ≥ 2.58** when each purchase counts once and **t ≥ 2**
> when each week of report dates counts once, and if held to the result
> they made more than nothing.

A week runs from Monday to Sunday, and its number is the average of its
purchases. One look, at the first check-in after the count.
`scripts/us_first_offer_score.py` prints it, the constants are in the
script, and `tests/test_us_first_offer.py` holds the script to this
text.

### Why the mark, and why two t's

Held to the result, a contract bought at 45¢ makes 55¢ or loses 45¢.
Forty of those cannot tell 10¢ from nothing. The mark differs by about
22¢ from one purchase to the next, so the same forty can. The mark is
not money, and the last condition is there so that a pass cannot rest on
prices that the reports then took back.

2.58 is the bar the two earlier purchase tests were given (F1 and F2).
Alone it is not enough here. Purchases of one season rise and fall
together: when a season's reports come in strong, every "yes" still open
is marked up. On polymarket.com's record, with its average taken out so
that nothing is there to find, forty purchases in a row still cleared
5¢ with a t of 2.58 about one time in fifteen. Asking a t of 2 with each
week counting once cuts that to one in thirty. It is the lesson of this
very lead, where sixteen events showed a t of 3 and were mostly one good
season.

### What it can show, worked out now

On polymarket.com's record: its 544 quotes of 20¢ to 60¢ with four days
or more to run, forty of them drawn from eight to twelve weeks in a row,
thousands of times.

- If Polymarket US's first offers are as low as polymarket.com's first
  quotes were over five seasons, 9¢ at the mark, E1 passes **about one
  time in three**.
- If they are 5¢ too low, one time in six. If 14¢, two times in three.
- If nothing is there in the long run and seasons differ as they did, it
  passes **about one time in thirty**.
- In a season like the latest one it does not pass: one draw in several
  hundred.

Weighing those, I put the chance of a pass at about one in ten. The two
newest pieces of evidence are the ones against it: polymarket.com's
latest season made 1¢ at the mark, and Polymarket US's own six made
nothing there but for one early result. A fail is the likely outcome
and would end this line. A pass would say that the
first offers were too low this season, at prices and sizes that could
have been taken. With polymarket.com's five seasons behind it, that
would be worth a small real trial, which is the user's decision.

### What is known against it

- **The one check made in advance failed.** The 331 markets my first
  pass missed, nearly all from the latest season, made 2¢ where the rest
  had made 14¢.
- **The moment and the range were chosen after the fact**: the best of
  five moments tried, and a range read off a table.
- **Six purchases** is all Polymarket US has shown under this rule, and
  most of what they made came at the reports.
- **polymarket.com's quotes are not offers.** 232 of the 568 stood at
  49¢ to 51¢, which is often the middle of an empty book.
- **The mark is not money.** Sold to the bids at the mark the six made
  7¢, not 9¢, and somebody selling more than 100 would get less.
- **Somebody else can take the offer first.** The paper account buys
  within half a minute of the firms' arrival, which takes a program that
  watches. A real buyer competes with others who watch the same listing,
  and the firms can learn.
- **News can come before the mark, either way.** CrowdStrike's result
  came nine days early and paid. Cintas fell from 28¢ to 3¢ two days
  before its report.
- **The exchange can stop.** The earnings pool was cut to $100 on
  18 December. Without the reward the firms may not quote in the first
  hours, or the markets may not be listed at all.

### What runs, and until when

Nothing new. The earnings recorder of K1 and K2 reads these books, and
stops by itself on 1 March 2027. If E1 is short of its count then, a
lighter recorder that reads only these markets is enough for it. Whether
to run one is decided at a check-in in late February, and it changes
nothing in the rule. E1 is described at each check-in until its count.
To stop everything sooner: an empty file `state/us-rewards/STOP`, or
"Disable workflow" for *us-rewards* and *us-rewards-watchdog* in the
Actions tab.

## 10. Test E2: buy "yes" on Polymarket US where polymarket.com has priced the same earnings question 10¢ higher for a day, fixed at 12:06 UTC on 19 December

**Fixed before any market it counts is listed. It changes nothing in
R2c, K2 or E1, whose rules and bars are as sections 7, 8 and 9 wrote
them.**

### Why another test

E1 asks whether the first offers of "yes" are too cheap. This asks
something else: where the two exchanges disagree on the same question,
is the larger one right? Three things make it worth a test, and none of
them is proof:

- polymarket.com's price has a record: 1,602 finished markets, right to
  within a few cents in every price range (the table in section 6,
  19 December). Polymarket US has sixteen.
- On the same questions Polymarket US stands lower, 8¢ on average, and
  the gap lasts. Under the rule below it was there for 17 to 125 hours
  in all in four of the five old markets it buys. Nothing here needs
  speed.
- There is size. In all five, 1,000 contracts were on offer at prices
  that left the gap. That is $300 to $700 a purchase, where the tests
  before this one dealt in a few tens of dollars.

### What was looked at before this was fixed

All of it is in section 6 under 19 December. In short:

- The sixteen single-question earnings markets Polymarket US has
  finished. Thirteen had a twin on polymarket.com: the same company, the
  same figure, the same basis. Under the rule below five would have been
  bought: Dell at 73¢ where polymarket.com said 88¢, Marvell at 29¢
  (43¢), Broadcom at 31¢ (48¢), General Mills at 59¢ (78¢) and Micron at
  39¢ (88¢). Four paid; Marvell did not. A contract made 31¢. These are
  the markets the rule was drawn from.
- Micron is a case of its own: a seller pushed the US price down for two
  days (section 6). Without it the other four made 25¢.
- The season. "Yes" paid in fourteen of the sixteen. Where the US price
  stood above polymarket.com's, "yes" paid as well (three of four).
  Everything these markets show is one good season for "yes", and a day
  before the cut-off the two exchanges' prices were equally good.
- The first rule I wrote, and its fault (section 6): it bought on
  polymarket.com's opening quotes.
- Whether to ask for a tight book, as E1 does. Micron's cheap offers
  stood in a book with no bids near them, and the bids do not matter to
  a purchase held to the result. The rule looks at the offers alone. On
  the old markets that changes one price: Micron at 39¢ and not at 15¢.
- The bar, tried on polymarket.com's record ("What it can show", below).

### The test

**A market counts** if it is the only market of its earnings event on
Polymarket US, asks whether earnings per share come in above a figure,
was **listed at or after 00:00 UTC on 20 December 2026**, was first read
by the recorder within six hours of its listing, and **has a twin on
polymarket.com**: the same company, the same figure, the same basis
(GAAP or not: the first sentence of the US rules against the name of
polymarket.com's market), and a report date at most six days from the US
one. If several fit, the nearest date. No twin, no purchase.

**polymarket.com's price**, for this rule, is the median of its quotes
of "yes" over the last 24 hours, in the five-minute steps its public
price history gives. It exists once the twin has been quoted for 48
hours, if at least 144 quotes fall in those 24 hours and the latest is
at most an hour old.

**A five-minute step qualifies** if, at the last reading of the US book
in it, the market is open and the 100 cheapest "yes" on offer cost, on
average and with the fee of an account in the app (0.11 × price ×
(1 − price)), **at least 10¢ less than polymarket.com's price**. The
bids play no part.

**The purchase.** The first time six steps in a row qualify, between 48
hours after the US listing and 24 hours before the cut-off of section
4c, the account buys the 100 at the sixth, at what they cost there. A
step with no reading breaks the row. One purchase a market, held to the
result. Nothing is sold.

**What is judged**, a contract and a purchase: what the market paid,
less the price, less the fee.

Report dates are taken in order. The test is read on the dates up to and
including the first at which **40 purchases on at least 10 report dates
in at least 6 weeks** have their result. If that has not come by 15 June
2027, it is read then on what there is, provided that is at least 25
purchases on 8 report dates in 5 weeks. Otherwise it ends without a
verdict.

> E2 passes if the purchases made **at least 8¢ a contract at the
> results**, with **t ≥ 2.58** when each purchase counts once and
> **t ≥ 2** when each week of report dates counts once.

A week runs from Monday to Sunday, and its number is the average of its
purchases. One look, at the first check-in after the count.
`scripts/us_twin_score.py` prints it, the constants are in the script,
and `tests/test_us_twin.py` holds the script to this text.

### Why the result, and why a whole day

The note of 11:22 found that the US price does not move towards
polymarket.com's within a day. If there is money here it comes at the
report, so that is where the test looks. It makes every purchase a coin:
a contract bought at 46¢ makes 54¢ or loses 46¢. Forty of those can only
see an edge of 15¢ or more, which is what the gap would be worth if
polymarket.com were right.

The median of a day, and two days of age, keep the rule off quotes that
are not a crowd's. polymarket.com's markets open at 50¢ with an empty
book, jump to the first order, and in thin hours fall back to the middle
of nothing. A median over 288 quotes ignores all of that. The price is a
jump late to news: after 23 November's early results it would have
bought nothing, because the US book was put right in six hours and the
median takes twelve. That case stays outside every test here.

### What it can show, worked out now

On polymarket.com's record again: purchases drawn from its finished
markets in order of time, about twenty a quarter, at a US price set
below polymarket.com's by 10¢ plus a random part (16¢ on average after
the fee), and paid as those markets paid, thinned so that the truth lies
where each line says.

- If the US price is the right one, E2 passes **about one time in a
  hundred**.
- If the truth lies halfway between the two, one time in eight.
- If polymarket.com is right, **about one time in two**. Read late on 25
  purchases, one in three.

Weighing those, I put the chance of a pass at **about one in six**, if
the count is reached. It may not be. Thirteen of sixteen markets had a
twin and the rule bought five of the thirteen, so forty purchases take
some 130 markets. Polymarket US listed nineteen in five quiet weeks; how
many it lists in a full season I do not know. The likeliest end is a
reading on 15 June on 25 to 40 purchases, and the next likeliest is no
verdict.

A pass would say that the larger exchange's price was the better one
this year, at sizes worth trading. It would not say how much better: a
test this noisy passes only when the measured figure is 18¢ or more, so
the figure it shows will be too high. A fail, or no verdict, leaves the
question where it is.

### What is known against it

- **Five purchases in one good season** are all there is on Polymarket
  US, and they cannot tell this idea from "yes paid".
- **polymarket.com's quote is not an offer.** It is the middle of a thin
  book. These markets traded $564 to $12,237 each, and one small order
  moves the quote.
- **The rule was drawn today from the markets it is described on**: two
  days, a day's median, 10¢, half an hour, the offers alone. Each was a
  choice.
- **It is not independent of E1.** The same companies in the same weeks,
  and both buy "yes". Two tests are two chances to pass by luck.
- **A cheap offer can know something.** Cintas fell from 28¢ to 3¢ two
  days before its report and did not pay. A seller in a hurry and a
  seller who knows look the same in the book.
- **A paper purchase of 100 is believable** where the offer stood half
  an hour. Of 1,000 less so, and taking them would move the price.
- **The twin has to be found.** The match is by name. If either exchange
  changes its names or the US rules change their first sentence, markets
  drop out, and the scorer says so for each.
- **The exchange can stop**, as section 9 says, and the recorder ends on
  1 March.

### What runs, and until when

The earnings recorder of K2 and E1 reads the US books and stops by
itself on 1 March 2027. One small job is new: *e2-quotes* runs once a
day at 05:41 UTC, finds the twins and stores their five-minute quotes in
`reports/research/e2_pm/` while polymarket.com still serves them. It
reads public pages, holds no key and places no order, and it switches
itself off after 20 June 2027. To stop it sooner: "Disable workflow" for
*e2-quotes* in the Actions tab.

*Added at 09:11 UTC on 20 December: the job asks every two hours and not
once a day, because GitHub starts this repository's timed jobs only a
few times a day; section 6 has the count. The rule and the bar are as
they were fixed.*

E1 and E2 both need the spring's reports if they are short of their
counts on 1 March. Whether to keep a lighter recorder running for them
is decided at a check-in in late February, and it changes nothing in
either rule. E2 is described at each check-in until its count.
