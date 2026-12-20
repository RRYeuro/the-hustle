# The Hustle: open ideas (only what is NOT built yet)
Rule: build only when Chris says "build". Built stuff lives in dev/built-log.md.
Last cleaned: Dec 18 (Chris deleted trailer clips, analytics and UI cleanup; story depth and earned losses are built).

## Open
- Merge the two phone designs: Chris says there are two, but only the home-screen phone shows in play. Waiting on where he sees the other one.

## Heat & hustle pack (Dec 20, from the VICEHUSTLING mod study)
Idea source: the VICEHUSTLING GTA 6 mod (CC BY-NC 4.0). We take the ideas only and write our own code. No samples (Chris said skip).
What we already have: customer line (loyalty, hook, uc flag), texts, "hit me tomorrow", undercover on new numbers, home raids, detective case at heat 55, dealer orders.

1. **Heat tiers (do this first; everything below plugs into it)**
   - One helper `heatTier()` returns cold <25, warm 25-49, hot 50-74, burning 75+. Replace the ~45 scattered `S.heat>=N` checks with it bit by bit, so all heat rules read from one place.
   - The tier shows as a word with a color next to the heat bar. No numbers or multipliers on screen (hidden balance rule).
   - Engineer note: put the cutoffs in one `HEAT` config object at the top of a new skin, so balance is one edit.

2. **Heat per sale scales with weight**
   - Now `serveCusto` adds a flat +1. Change it to grams-based: about +1 for small, +2 for ounces, +4 for QP and up. Add +1 if you served on the same block twice in the same day. Double it while you're wanted or on a case.
   - Engineer note: one `saleHeat(n,g)` function, called from `serveCusto`, dealer orders and runners, so every sale path counts the same.

3. **Undercover odds rise with heat**
   - Now flat 7% on new numbers. Make it cold 2%, warm 6%, hot 12%, burning 20%. Keep the rule that regulars (2+ buys) are never cops.
   - Engineer note: no "something feels off" warning by default. The Smarts check that already exists ("Size him up") stays the counter.

4. **Sales get called in**
   - From warm up, a sale can get called in (warm 8%, hot 18%, burning 30%). That leads into the cops event already in the game, not a new chase.
   - Engineer note: cap it at 1 call-in a day so it never chains.

5. **Stop and search when hot**
   - Hot or burning plus carrying product: when you move blocks there's a chance a cop stops you. Choices: Talk (Talk skill), Run (cop chase mini-game that already exists), Toss it (lose what's on you, heat down). Cooldown of 3 days.
   - Engineer note: we already have stop-and-search for lick loot. Reuse that card and make it general.

6. **Lawyer on retainer**
   - Phone or Services: pay a lawyer to clear heat. Price scales with heat and age, about $2,500-$15,000, paid in clean cash only (ties into laundering). He stays on retainer for your next arrest: the court gives a better outcome once, then he's used up.
   - Engineer note: can't hire while wanted or on a detective case. That keeps it from being an "I win" button.

7. **Laying low counts**
   - The day after a day with no sales, heat cools double. The game already has lay-low actions; this just rewards not serving.
   - Engineer note: track `S.lastSale` (day number) in `serveCusto` and check it in the daily tick.

8. **Grow your own weed (first product chain)**
   - Needs a trap house or your own place. Buy pots ($500) and seeds ($300) from the Cook (new contact) or the plug. Grows in 3 stages over game days; water once per stage. Harvest: about 3 oz, plus 1 oz per watering. Quality goes off how many times you watered.
   - Raids on your place rip the plants out (pots stay). Each plant adds to raid odds when hot.
   - Engineer note: store as `S.grow=[{stage,water,day}]` and advance it in the daily tick. The weed goes in as product with a `paid` cost so profit math stays right. Needs art: a 2x2 for empty pot, young, grown, harvest.

9. **Cooking (after grow works)**
   - Gear bought once (pill press, lab glass), supplies each time. Cook at the trap house: a mini-game with a tutorial card + Start and keyboard keys. Products: percs, lean, crack from snow. Cooking adds heat; leaving mid-cook ruins it.
   - Engineer note: build it on the same pattern as grow (one recipes table), so adding a product is just one new row.

10. **Gangs come back for turf**
    - Every so often, a gang texts you that it's coming for a block you took. You get 1 day to pull up. Show up and you fight the crew card battle; win and you keep the block plus a payout, skip it and the block goes back to them.
    - Engineer note: max 1 retake at a time, and never in your first week owning the block.

**Build order:** 1 → 2 → 3/4/7 (small, same skin) → 6 → 5 → 8 → 10 → 9.
1-7 are one skin (about 15 changes = one bump). 8-10 each need art, so no bump until the art is in. Every piece gets dev menu buttons (set heat tier, force undercover, force stop-and-search, grow a stage, trigger a retake).
