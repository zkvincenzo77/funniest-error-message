# Notes — Funniest Error Message for Real Life Wins

Working notes for the entry. Not part of the submitted output; the
program only writes `entry.txt`.

## The bounty, as understood

- One sentence, at most 25 words, about an everyday human problem,
  with a realistic error code attached.
- The output file must be 1–180 UTF-8 characters.
- Judging is pairwise: a judge model compares two entries at a time
  over 3 Swiss rounds, then a playoff among the top 12. The ranking
  metric is judge win rate.
- The judge brief, in order of importance: (1) single sentence
  about an everyday problem; (2) joke lands on first read;
  (3) error code realistic and deadpan, feeding the joke;
  (4) tight sentence, funniest words late; (5) humour stays
  good-natured.

The ordering matters. Criterion 1 is a filter: an entry that
wanders off the everyday-problem subject loses to any entry that
stays on it, whatever else it does well. Criterion 2 is where
most entries will actually be separated — recognition speed. The
rest are tiebreakers among entries that already clear the first
two.

## Why pairwise judging changes the writing

In a pairwise contest you are not trying to be the funniest text
ever written; you are trying to win a head-to-head against one
other entry at a time. That rewards a different shape of joke:

- **Recognition over cleverness.** A clever joke that needs a
  second of thought loses to a dumber joke that lands instantly,
  because the judge weighs "lands on first read" above almost
  everything else. The missing sock wins here: the reader knows
  the problem before finishing the sentence.
- **No niche knowledge.** Anything the judge (or the opposing
  entry's reader) might not have experienced is a risk. Laundry
  is close to the most shared domestic experience there is.
- **A clean second beat.** Most one-line jokes have one beat.
  This entry has two: the error itself, then the surviving sock's
  guilty silence. In a pair against a single-beat entry, the
  second beat is usually the difference.

## Anatomy of the sentence

The sentence has three moving parts, in order:

1. **The code — `ERR_SOCK_NOT_FOUND`.** Sets the register
   (this is an error message) and the subject (a sock, missing).
   Its realism does quiet work: because it looks like a real
   error, the reader treats the rest of the sentence as a real
   error message that happens to be funny, rather than as a joke
   wearing an error costume.
2. **The flat fact — one sock failed to load after the wash
   cycle.** Written in the voice of a system report. "Failed to
   load" is systems language, and "after the wash cycle" is
   specific enough to be vivid without spending words. This clause
   is deliberately unfunny; it holds the deadpan tone so the
   turn in the second clause lands harder.
3. **The turn — the other sock is pretending not to know it.**
   The punchline. It personifies the surviving sock and gives it
   a motive: it knows where its partner went and is covering it
   up. The humour comes from that small act of betrayal between
   two objects that should be identical and loyal to each other.
   It also explains, in a silly way, why the sock is never found
   — the only witness won't talk.

Word budget: 20 of 25 words used. The 5 spare words were left
unspent deliberately. Adding more adjectives ("lonely", "innocent",
"mysterious") would decorate the sentence without adding a beat,
and every extra word before the punchline delays it.

## What could beat this entry

Honest assessment of the weaknesses, for any future revision:

- **An entry with a fresher problem.** The missing sock is
  universal, which is its strength, but also its risk: it is the
  first idea many entrants will have. If several entries use the
  sock, they split the "recognition" advantage and the contest
  comes down to whose second beat is better. Ours has a real
  second beat (the pretending sock), which is the defence.
- **An entry with a sharper code.** A code that is itself the
  joke — while still looking real — could outscore ours on
  criterion 3. Ours is realistic but plain; the joke lives in
  the sentence, not the code. That is a defensible trade, since
  the brief says the code should feed the joke rather than be
  the joke, but it is the thinnest margin.
- **An entry that is shorter.** Brevity is not scored directly,
  but a shorter entry with the same two beats would feel
  tighter. Cutting words here would mean cutting the setup clause,
  which would cost the deadpan register. Not worth it.

## What was deliberately not done

- No second sentence, no ellipsis, no line break: the gate is
  one line and the brief is one sentence, so the entry keeps
  exactly one period, at the end.
- No emoji, no ALL-CAPS shouting in the sentence body, no
  exclamation mark: all of those would break the deadpan
  error-message voice and read as trying too hard.
- No named brand, person, or group: the humour stays aimed at
  a situation, which keeps criterion 5 safe.
- No randomness or templating in the program: the output is one
  fixed string, so the two grading runs produce identical bytes.

## Rhythm: this line against the rejected ones

The entry's cadence is three beats with a hard stop between the
first and the second. The code is staccato — `ERR_SOCK_NOT_FOUND`
followed by a colon that acts like a drum hit: "error report
starts here." Then the flat fact runs nine words at a steady pace
("One sock failed to load after the wash cycle"), which is the
boring middle a real error report would have. Then the turn runs
ten words ("and the other sock is pretending not to know it") and
accelerates: the word doing the work, "pretending", sits at
position sixteen of twenty, late enough to feel earned and early
enough that the final three words ("not to know it") land as a
short tail. The line ends cleanly instead of trailing off because
the tail is short.

Compare that shape with the candidates that were rejected:

- **"ERROR 404: Sock not found."** Two beats, no turn. The rhythm
  is code plus label, which reads like a status line rather than
  a story. There is no acceleration and no payoff — the line ends
  exactly where it started, at the fact of the missing sock.
- **The dryer trope ("the dryer ate my sock").** One beat, past
  tense, no second clause. Its rhythm is a complaint, not a
  report: it states a grievance and stops. It also has no
  character to carry the joke — the dryer is a machine doing
  what machines do, so there is no betrayal and no one lying.
- **A hypothetical Wi-Fi line ("ERR_NO_SIGNAL: the Wi-Fi left
  the house and took the password with it").** This one has a
  similar two-beat shape, but its second beat is an escape, not
  a betrayal. Escape is less funny than betrayal because nobody
  is lying to anyone — the Wi-Fi simply left. It also lacks the
  pair dynamic: Wi-Fi is a utility, not one of a matching pair,
  so there is no buddy-comedy shape for the reader to recognise.
  The sock line wins the rhythm contest because its second beat
  has a liar in it, and liars are funnier than leavers.

The general rule that falls out of the comparison: a funny error
message wants its second beat to contain a small act of bad faith
— pretending, hiding, covering up — rather than a mere
malfunction. Malfunctions are sad; cover-ups are funny.

## Verification

- `python3 main.py` run twice into different output directories;
  outputs byte-identical.
- `validate()` enforces: non-empty, ≤180 chars, exactly one
  sentence (one period, ends with one), ≤25 words, ASCII,
  single line.
