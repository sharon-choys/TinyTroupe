"""Bo's Home PRD — simulated focus-group debate using TinyTroupe."""
import os, json, sys
from pathlib import Path

# Load .env (OPENAI_API_KEY) from repo root
REPO = Path("/Users/sharon/Documents/GitHub/TinyTroupe")
for line in (REPO / ".env").read_text().splitlines():
    line = line.strip()
    if line and not line.startswith("#") and "=" in line:
        k, v = line.split("=", 1)
        os.environ.setdefault(k.strip(), v.strip().strip('"').strip("'"))
os.chdir(REPO)
sys.path.insert(0, str(REPO))

from tinytroupe.agent import TinyPerson
from tinytroupe.environment import TinyWorld
from tinytroupe.extraction import ResultsExtractor

def persona(name, age, occupation, residence, style, personality, beliefs, behaviors):
    return {"type": "TinyPerson", "persona": {
        "name": name, "age": age, "nationality": "Singaporean", "residence": residence,
        "occupation": occupation, "style": style, "personality": personality,
        "beliefs": beliefs, "behaviors": behaviors,
    }}

# --- Five Choys workplace-wellness app users, mapped to the PRD's segments ---
specs = [
    persona(
        "Priya", 34, "HR operations exec at an insurance firm; sits at a desk all day",
        "HDB flat, Singapore",
        "Organised and chatty; likes checklists and things in their place.",
        "Conscientious, routine-driven, mildly anxious about doing wellness 'right'.",
        "Believes a wellness app should make her day feel sorted. Checks in most mornings with coffee.",
        "Opens the app ~15 times a month, logs mood daily, follows HR programmes, likes finishing lists.",
    ),
    persona(
        "Hafiz", 41, "Barista/shift lead at a Kopi coffee chain; on his feet, little screen time at work",
        "Rental flat, Singapore",
        "Blunt, practical, time-poor; no patience for fluff.",
        "Pragmatic, skeptical of corporate wellness, warms up if something is genuinely quick.",
        "Opens the app ~4 times a month, mostly just to let it sync his steps and grab coins. Rarely checks in.",
        "Ignores anything that takes more than a few taps; cares about the coffee/food rewards.",
    ),
    persona(
        "Wei Lin", 29, "Software engineer; privacy-aware and allergic to being 'gamified'",
        "Condo, Singapore",
        "Dry, analytical, a little sarcastic.",
        "Highly skeptical, values autonomy, dislikes being patronised.",
        "Thinks mascots and streaks are manipulative and childish; finds Finch-style cuteness off-putting. Worries the company is tracking her.",
        "Turns off notifications fast; will use steps/coins but resents anything that nags or guilt-trips.",
    ),
    persona(
        "Josephine", 26, "Marketing associate; loves streaks, badges and little characters",
        "Flat with roommates, Singapore",
        "Enthusiastic, playful, social.",
        "Optimistic, competitive, motivated by progress and cute design.",
        "Loves Duolingo-style streaks and collecting things; would name the mascot and show friends. Fears losing a streak.",
        "Opens the app daily, chases every counter, shares screenshots with colleagues.",
    ),
    persona(
        "Ravi", 48, "Warehouse supervisor; comes back to the app on and off",
        "HDB flat, Singapore",
        "Easy-going, forgetful, reward-motivated.",
        "Low-key, drops off for weeks then returns, dislikes feeling behind or judged.",
        "Comes back mainly when there are coins or a voucher worth it. Hates apps that make him feel guilty for being away.",
        "Lapses for 2-4 weeks, returns, collects, lapses again. Won't do long tasks.",
    ),
]

agents = [TinyPerson.load_specification(s) for s in specs]

CONCEPT = """
We are redesigning the Home screen of the Choys workplace-wellbeing app. Here is the new concept, called "Bo's Home". Please react to it honestly as yourself.

- The top third of the screen is a living GARDEN where a friendly mascot named Bo lives. The sky changes with the time of day. Bo waters plants, walks, waves, cheers, or sleeps. A bok choy plant grows as you earn rewards, and a mailbox flag goes up when your company sends you something. Tapping Bo does NOT earn coins.
- Under the garden, a greeting: "Good morning, <your name>!" and ONE progress counter (e.g. "First bok choy, day 2 of 5").
- A slim CHECK-IN row: tap it to log your mood. (Today there are five mood faces right on Home you can tap once; the new design replaces them with this one row, so logging a mood now takes two taps instead of one.)
- A TODAY'S ACTIVITY card: steps, calories and active-minutes as rings, with a "Collect your coins" button right under it. Collecting step coins is the main reason most people open the app.
- A NEXT STEPS list: up to four tasks (HR surveys, programme tasks, a habit), each showing what it earns; the first has a "Start" button.
- Three small TILES at the bottom: My Programs, My Benefits, My Journey.
- Everything sits in the same plain white card style, in the same fixed order every day.
"""

DEBATE = """
You are all in a group discussion about this new Home screen. Talk to EACH OTHER, not just to a moderator. Please react honestly and build on or challenge what others say. Cover:
1) Your gut reaction to Bo and the garden taking up the top third of the screen.
2) Whether making mood check-in a two-tap row (instead of one-tap faces) would stop you checking in.
3) Whether having Collect lower on the screen, under the garden and check-in, bothers you.
4) One change you would most want.
Disagree openly where you genuinely feel differently. Keep each turn fairly short and conversational.
"""

world = TinyWorld("Choys Bo's Home focus group", agents)
world.make_everyone_accessible()

for a in agents:
    a.listen(CONCEPT)
world.broadcast(DEBATE)

world.run(4)

extractor = ResultsExtractor()
result = extractor.extract_results_from_world(
    world,
    extraction_objective=(
        "Summarise this focus group's reaction to the 'Bo's Home' redesign. Capture points of "
        "AGREEMENT and DISAGREEMENT across participants, the strongest concerns, what they liked, "
        "and the single most-requested change. Attribute views to participants by name where useful."
    ),
    fields=["overall_sentiment", "points_of_agreement", "points_of_disagreement",
            "biggest_concerns", "what_they_liked", "most_requested_change", "risk_flags"],
    verbose=False,
)

out = Path("/private/tmp/claude-501/-Users-sharon-Documents-GitHub-TinyTroupe/35172b9a-b291-4be2-bdc5-21fc350789db/scratchpad/focus_group_result.json")
out.write_text(json.dumps(result, indent=2, ensure_ascii=False))
print("\n\n==================== EXTRACTED SUMMARY ====================\n")
print(json.dumps(result, indent=2, ensure_ascii=False))
print("\nSaved to", out)
