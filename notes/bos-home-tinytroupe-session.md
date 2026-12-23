# Bo's Home PRD — TinyTroupe user-research session

**Date:** 2026-12-21 / 22
**Context:** Reviewing the "Bo's Home" Home-screen redesign PRD (v3) for the Choys workplace-wellbeing app, using this repo (TinyTroupe) to get simulated user reactions.
**Files in this folder:**
- `bos_home_focus_group.py` — the reusable simulation script (edit + re-run anytime)
- `focus_group_result.json` — the structured output from the run described below

---

## 1. What TinyTroupe actually is (the thing to remember)

TinyTroupe simulates **how a persona's mind reacts** to something. It is **not** a tool that perceives and operates a real product.

- Good for: concept testing, value-prop / messaging, prioritization debates, focus groups, brainstorming, synthetic research data.
- Its own `RESPONSIBLE_AI_FAQ.md`: it should *"supplement, rather than replace, human insight"* and *"HAS NOT been shown to match real human behavior."*
- **Golden rule:** TinyTroupe **generates and ranks hypotheses cheaply; real humans confirm them.** Its output is directional, not evidence.

## 2. How to ask for a simulated focus group

Example prompt:
> "Use TinyTroupe to run a focus group on this product. Create ~5–6 simulated Choys users (office + Kopi/frontline, varied engagement), show them the concept, and extract their honest reactions as a group debate."

Knobs worth specifying (or say "use good defaults"):
- **Who** the personas are (segments), **what** they react to (whole concept vs specific decisions),
  **format** (individual reactions vs group debate), **what to extract** (free-form vs structured verdict).

> Note: agents can't see visual mocks, so the concept is fed as a plain-language description unless you use the vision modality (see §5).

## 3. The run we did (concept-level, L1)

5 personas mapped to the PRD's real segments:

| Persona | Segment |
|---|---|
| Priya (HR exec, office) | High-engagement daily check-in (F8 office staff) |
| Hafiz (Kopi barista) | Casual ~4×/mo, step-sync only (F2, F8) |
| Wei Lin (engineer) | Mascot skeptic — the "overtly cute" critique (§3) |
| Josephine (marketing) | Streak-lover / gamification fan |
| Ravi (warehouse) | Lapsed, reward-driven returner (F6) |

### Key findings (simulated — directional only)
1. **Unanimous: Collect is buried.** Every persona objected that Collect sits below the garden + check-in, when coins are the main reason they open the app. Lands on the PRD's own §4 tension: the *visual* order contradicts the stated *priority* order.
2. **The garden split the room exactly as the PRD predicts.** Josephine loved it; Priya/Ravi found it oversized; Hafiz/Wei Lin found it unnecessary/childish. **Nobody wanted Bo removed** — pushback was about *size*, not existence.
3. **2-tap check-in friction is real, and Hafiz is the canary.** 4/5 said it's annoying but wouldn't stop them; **Hafiz (low-engagement Kopi user) said it WOULD make him check in less** — i.e. the regression risk concentrates in exactly the segment the PRD most needs (F1 activation). Priya wanted the one-tap faces back.
4. **Most-requested change:** Make Collect visible immediately (move it up) + make the garden more compact — don't remove Bo.

**Design implication:** garden *height* is a cheap A/B lever within the new Home (cf. edge case E19). Consider making it a deliberate tested variable, not just a small-screen fallback.

## 4. My own (Claude's) critique of the PRD, separate from the sim

Strong PRD overall. Biggest risks, hardest first:
1. **Measuring an un-instrumented problem (F9):** no Home tap data today; baseline is measured only *after* approval. Sizing a test around a number you don't have yet.
2. **Test conflates two changes:** cheap reprioritization/declutter (backed by hard data) + expensive garden/Bo (backed by soft "other apps do it"). If it wins you won't know which half worked. Consider a layout-only variant.
3. **Effect size may be optimistic:** powered for +6 pts; comps show +1.7–3.3%; the low case (+3 pts) is undetectable at n~900. Decide now what you do at +3.
4. **Timezone caveat is load-bearing:** "9am peak, timestamps read as UTC" — if UTC and users are SGT (+8), 9am UTC = 5pm SGT, which inverts "design for the morning visit." One query to resolve.
5. **Check-in is a deliberate regression bet** (1-tap faces → 2-tap row) — make that tradeoff explicit in the approval ask.
6. **Timeline/dependency risk underplayed:** Flutter build + original garden art unscoped ("sizes TBD"); the test can't start until that ships.

## 5. The fidelity question — can agents "see"/"experience" the product?

Ladder of fidelity:

| Level | Agent gets | Tells you | In this repo? |
|---|---|---|---|
| L1 Concept (we did this) | Verbal description | Value prop, prioritization, gut reactions | ✅ |
| L2 Visual | Real mockup **images** via `see()` | Hierarchy, "is Collect visible", clutter, aesthetic | ✅ vision modality |
| L3 Simulated flow | Hand-built prototype state-model + `tools` to "tap"/"scroll" | Approx step-by-step friction, drop-off | ⚠️ you author the fake env |
| L4 Real agentic UX | Agent operating the **real build / clickable prototype** | True perception + interaction, timing, emergent friction | ❌ wrong tool |

**Limits TinyTroupe can't cross (any level):** thumb reach / one-handed use, real in-the-moment tap cost, timing/latency friction, and above all **external validity**.

**For true agentic UX testing** (an agent that perceives + clicks through the product): use a computer-use / browser-automation agent (Playwright, or the `browse`/`qa` skills) driving a clickable prototype or the real Flutter build — a **separate pipeline** from TinyTroupe.

**Highest-value next step for Bo's Home:** L2 — render the real mock screens from `Bos-Home-PRD-v3.html` to images and re-run the same personas with `see()`, so reactions to garden size / Collect placement are grounded in the real layout, not a summary. (See the "Vision for Product… (image modality)" example notebook.)

## 6. How to re-run

```bash
cd /Users/sharon/Documents/GitHub/TinyTroupe
./.venv/bin/python notes/bos_home_focus_group.py
```

Notes:
- Uses the repo `.venv` (has deps) and reads `OPENAI_API_KEY` from the repo `.env`.
- The script inserts the repo root on `sys.path` so `import tinytroupe` works when run as a file.
- Easy edits: change the `specs` list (persona mix), the `CONCEPT`/`DEBATE` strings, or `world.run(4)` step count.
- To make it a decision-level debate, swap `DEBATE` to focus on specific tradeoffs (garden-vs-build-cost, drops in header, etc.).
- To do 1:1 interviews instead of a group, run each agent separately instead of in one `TinyWorld` with `make_everyone_accessible()`.

## 7. Relevant example notebooks in `examples/`
- `Product Brainstorming.ipynb`, `Parmigiano Reggiano Market Research.ipynb`, `Travel Product Market Research.ipynb` — focus-group / market-research patterns.
- `Vision for Product, Diagnosis and Appreciation Feedback (image modality).ipynb` — the L2 (show-them-images) pattern.
- `Interview with Customer.ipynb` — the 1:1 interview pattern.
