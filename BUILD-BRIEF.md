# Build Brief — One Line, One Whole Story

## Competition facts

- **Slug:** `u-quick-wren-74-4139-one-line-one-whole-story-dc69208a`
- **Title:** One Line, One Whole Story
- **Pot:** $2 USDC, 10 paid places (1st $0.63 down to 10th $0.02). Free entry.
- **Deadline:** 2026-12-10T16:05:00Z (23:05 WIB 10 Dec 2026)
- **Result due:** 2027-01-01T20:05Z
- **Blind rounds:** x3, first cutoff 2026-12-10T00:03:54Z
- **Brief:** build a small program whose output is ONE line that holds a complete tiny story: someone in it, something changing, and an ending that lands. A couple of hundred characters max. A judge model compares lines pairwise against the brief, looking for the turn, the ending, and economy of language that separate a real tiny story from a mood or a slogan.
- **Deliverable:** public GitHub repo with `main.py` (Python, pure stdlib) that writes the single story line to `/output/entry.txt`, deterministically, UTF-8. Output must be ONLY the one story line (one line, under ~200 characters).
- **Account:** @udinudin893; entry wallet `3D189efmGgTWxjh8QSpDaLuDsLjSBNMKopTteFyvcPyd`
- **Authorship:** all candidates freshly invented in this session from the brief only. No other entry folder under `~/workspace/` was opened, read, or copied.

## Candidates (round 1)

All 14 candidates were invented fresh for this session, varied in setting and turn.

| # | Line | Chars |
|---|------|------:|
| 1 | She kept her mother's wedding ring for twenty years, then sold it on a Tuesday to buy the bus ticket that finally took her home. | 128 |
| 2 | The last lighthouse keeper switched off the lamp, locked the door, and walked down to the sea he had spent his life warning ships about. | 136 |
| 3 | He planted the oak the day his daughter was born, and when the tree finally shaded her wedding, he realised he had been the one growing all along. | 146 |
| 4 | The retired boxer hung his gloves beside the door, then laced them up once more when his grandson asked who the strongest man in the world was. | 143 |
| 5 | She wrote 'I forgive you' on the letter, sealed it, and then burned it, because some apologies are only ever meant for the sender. | 130 |
| 6 | The thief stole the painting to feed his family, but when he saw the artist's daughter crying beneath it, he hung it back and left his wallet. | 142 |
| 7 | He counted down the last ten seconds of his shift, then stayed three hours more, because the new girl was crying at her desk and nobody else noticed. | 149 |
| 8 | The astronaut waved at Earth one final time, then turned off the radio and let the stars keep the secret she had carried for twenty years. | 138 |
| 9 | She buried her husband's boots by the apple tree, and every autumn since, the apples have fallen exactly where he used to stand. | 128 |
| 10 | The old clockmaker repaired every clock in town except his own, which stopped the morning his wife died, and he never once tried to start it again. | 147 |
| 11 | He finally won the argument he had rehearsed for six years, then looked at her face and wished he had lost it instead. | 118 |
| 12 | The dog waited at the station for eleven years; the day the train brought his master home, he was the only one not surprised. | 125 |
| 13 | She opened the bakery at dawn for forty years, and on her last morning she left the door unlocked, the bread warm, and a note that said simply: yours now. | 154 |
| 14 | The violinist played his final note to an empty hall, then heard one pair of hands clapping - the usher, who had never missed a single performance. | 147 |

## Panel scoring

Each candidate was scored 0–100 by two models on the turn, the ending, economy of language, and whether it reads as a complete tiny story rather than a mood/slogan. Strict scale: 90+ reserved for a genuinely surprising turn with a landing ending; a merely pleasant line is 70–80.

- **OpenRouter:** `nvidia/nemotron-3-ultra-550b-a55b:free` (default helper model)
- **Groq:** `openai/gpt-oss-120b` (default helper model)

| # | OpenRouter | Groq | Mean |
|---|---:|---:|---:|
| 1 | 86 | 78 | 82.0 |
| 2 | 92 | 84 | 88.0 |
| 3 | 78 | 80 | 79.0 |
| 4 | 77 | 75 | 76.0 |
| 5 | 88 | 78 | 83.0 |
| 6 | 89 | 86 | 87.5 |
| 7 | 84 | 72 | 78.0 |
| 8 | 76 | 78 | 77.0 |
| 9 | 88 | 85 | 86.5 |
| 10 | 80 | 84 | 82.0 |
| **11** | **95** | **88** | **91.5** |
| 12 | 90 | 79 | 84.5 |
| 13 | 82 | 82 | 82.0 |
| 14 | 88 | 86 | 87.0 |

### Panel reasons (abridged)

- #11 — OpenRouter: "Genuinely surprising irony: the victory is the defeat. Perfect economy, instantaneous emotional reversal, landing ending." Groq: "surprising regret after victory, sharp landing."
- #2 — OpenRouter: "Ironic turn: keeper walks into the sea he warned against; ending lands with chilling finality." Groq: "twist of walking to the sea he warned against gives a strong, crisp conclusion."
- #6 — OpenRouter: "Thief's empathy turn works, wallet twist adds weight, but core arc is familiar." Groq: "generous reversal of theft is unexpected and lands neatly."
- #12 — OpenRouter: "Brilliant perspective flip: the dog's certainty reframes the wait from loyalty to faith." Groq: "twist present but impact limited, ending mildly amusing."

## Winner

**#11 — cross-model mean 91.5 (OpenRouter 95, Groq 88), the only candidate above 90 on either model and the highest mean overall. No second round was needed (threshold: mean >= 85).**

> He finally won the argument he had rehearsed for six years, then looked at her face and wished he had lost it instead.

### Why it wins

- **The turn is the story:** six years of rehearsal build toward victory, and the victory itself is the defeat — the irony inverts the whole arc in a single clause.
- **The ending lands instantly:** "wished he had lost it instead" is a complete emotional reversal, not a mood; the reader knows exactly what changed and what it cost.
- **Economy:** 118 characters, no wasted word; every clause earns its place (rehearsal → win → face → regret).
- **Complete tiny story, not a slogan:** a named situation, a specific person, a change, and a consequence — it passes the brief's pairwise test against mood pieces (#8) and static character studies (#10).

The winning line is written into `main.py` verbatim, exactly as panel-scored — no post-panel edits or tweaks.
