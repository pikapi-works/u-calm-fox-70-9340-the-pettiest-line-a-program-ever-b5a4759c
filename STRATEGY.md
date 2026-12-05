# Strategy note — The Pettiest Line a Program Ever Delivered

## The brief

One line: the pettiest thing a program ever said to you. Judged on the
line itself, so the strategy is compression — a whole betrayal in a
single sentence, under the character limit.

## Approach

- **Petty needs timing.** A program being rude is ordinary; a program
  waiting until the final sentence of an *unsaved* essay to update and
  restart is personal. The pettiness is in the patience: "It waited
  until…"
- **Let the program speak.** The line quotes the program's own cheerful
  sign-off — "You're all set." — instead of describing it. The gap
  between what it did (erased the essay) and what it says (all set) is
  the joke, and quoting makes the reader hear the tone.
- **Escalate in threes.** "updated, restarted, and greeted me with" —
  three beats, each worse, landing on the quote.
- **Nothing wasted.** No setup outside the sentence: the victim, the
  stakes (unsaved work), the crime and the quote all fit in one line,
  so it reads at a glance and rereads well.

## The program

`main.py` is deterministic: it joins the setup and the quoted punchline
and writes the line to `/output/entry.txt`. No network, no clock, no
randomness — the same bytes on every run.
