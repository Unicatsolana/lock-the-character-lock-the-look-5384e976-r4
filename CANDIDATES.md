# Candidate angles

Bounty: "Lock the Character, Lock the Look". Deliverable is a formula
text of at most 1000 characters for a beginner creator making AI video
with one recurring character. Judged in this order: character
consistency, sound and lip-sync, visual quality, reusability, clarity.

Scoring weights follow that order: consistency 30, sound/lip-sync 25,
visual quality 15, reusability 15, clarity 15. Each angle scored out
of the weight.

## A. Three copy-paste cards

A character card written once, a shot card filled per clip, a sound
card for voice and export. The beginner pastes the character card
word for word into every prompt and only edits the shot card.

- Consistency 26/30: verbatim reuse is the strongest lock a text
  formula can give. Weak point: no instruction for what to do when a
  clip still drifts.
- Sound/lip-sync 20/25: a dedicated card can carry voice-first order.
- Visual quality 11/15: room for light and lens words, little else.
- Reusability 14/15: swap the bracketed values, reuse forever.
- Clarity 14/15: three labeled blocks, nothing to memorize.
- Total: 85/100.

## B. Drift-repair manual

Organized around failures: face changed, outfit changed, lips off,
voice changed. Each failure gets a cause and a fix.

- Consistency 22/30: fixes drift after it happens instead of
  preventing it. Prevention beats repair for a beginner.
- Sound/lip-sync 18/25: lip fixes are concrete, voice lock is thin.
- Visual quality 9/15: repair steps crowd out look instructions.
- Reusability 10/15: useful every project, but nothing to copy-paste.
- Clarity 10/15: a beginner must first fail, then find the right fix.
- Total: 69/100.

## C. One master prompt template

A single fill-in-the-blanks prompt covering character, scene, camera,
dialogue and style in one block.

- Consistency 20/30: one block invites editing the character words
  while editing the scene words. That is how drift starts.
- Sound/lip-sync 16/25: dialogue inside a visual prompt gets treated
  as decoration by most tools; no voice-first step.
- Visual quality 12/15: style words sit next to the subject, they land.
- Reusability 12/15: fast to reuse, easy to corrupt.
- Clarity 11/15: one block looks simple until a beginner must debug it.
- Total: 71/100.

## D. Per-clip checklist with a QC gate

A fixed sequence per clip: reference image, one action, audio first,
lip-sync, then a three-frame check (first, middle, last) before the
clip is accepted. Reject and regenerate from the reference, never
from the failed clip.

- Consistency 27/30: the QC gate plus "regenerate from the hero
  reference, not the last clip" stops drift compounding across clips.
- Sound/lip-sync 22/25: audio-first order is explicit and sequenced.
- Visual quality 10/15: checklist space goes to process, not look.
- Reusability 12/15: same steps every clip, but no copy-paste text.
- Clarity 12/15: numbered steps are easy to follow in order.
- Total: 83/100.

## Pick

Angle A wins on clarity and reusability, angle D wins on the two
heaviest criteria. The entry takes A's three copy-paste cards and
grafts D's two best moves into them: regenerate from the hero
reference (never from the previous clip) and a reject rule when the
face or outfit changes. B's repair idea survives as one line: when a
clip drifts, delete the scene words that fight the card instead of
adding more description.
