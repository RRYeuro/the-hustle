# Built log (everything already done, moved out of ideas.md on Nov 20)
The open ideas are in dev/ideas.md. This file is history only.

# The Hustle: ideas list (organized Nov 9)
Rule: build only when Chris says "build".
Part 1 = REVAMP (fix and rework what already exists). Part 2 = NEW (new systems, after the revamp). Part 3 = DONE.

# PART 1: REVAMP
All done and live (v201). Nothing left here.

# PART 2: NEW (after the revamp)

## 2A. Big systems
- Reputation by block (feared, respected, trusted) changing prices, safety, events.
  - Add-ons (Nov 15): Muscle ring raises feared, serving fair raises trusted, Business Manager's fronts raise respected. Feared = fewer robberies + higher prices but more cop attention; trusted = Js find you, snitch odds lower. Shows on the Move map as a color ring per block.
- Seasons and city events (holidays, crackdowns, fight night, festival).
  - Add-ons: summer = more Js + more shootings, winter = slower trap sales, holidays = scam ring pays double, tax season = rich customers, crackdown week = Watch network matters. Rap festival in summer (shows pay more, followers spike).

## 2B. Money and world
- INTERACTIVE CITIES: BUILT (walk around out-of-town cities, places per city; depth inside each place unchecked, Nov 11). The world in 2B is INTERACTIVE. When you travel to another city or block, you can walk into places there and do things inside (shops, houses, the pawn spot, the garage, a bar, the courthouse), not just read a pop-up. Each city or block gets its own places to enter, with its own people and things to do inside. Anything in 2B (debtors, pawn and fence, stash spots, impound, bills, bail and lawyers) should live in those places.
- Bills that bite: BUILT Nov 14 (skin43). Missed weekly bills paid in order (food, phone, car, lights, health...), unpaid ones owed +10% late fee. Phone cut off (no plug texts/calls), lights off after 2 weeks (energy -10/day), insurance lapses after 2 weeks (20% tow + $200 ticket on each drive), fronts permits heat, collections. Under 18: guardian covers once per 14 days, takes phone 3 days, trust -8. Catch up on Expenses. Repo swapped for insurance lapse + tow since cars are bought outright.
- Bail and lawyer choice: BUILT Nov 14 (skin43). Lawyer tiers already existed (free / $2,500 / $7,000), now labeled. Cash bail comes back as clean money when you show up; bondsman 10% fee gone; skip with bondsman = bounty hunter heat +10; cash bail with $3k+ street money heat +8; lawyer fee with $5k+ street money heat +5.
- Start screen: BUILT Nov 14 (skin44). HIT THE BLOCK button after loading, siren glow, tips while loading, Enter key, flash on press, starts music.
- Worker plugs push their old menu harder.
- Favors from the barber, cousin on the block at 16.

## 2C. Endgame
(nothing left here, both built)

# PART 3: DONE (kept for the record)
- Nov 10 (v203 candidate, local, art pending): Modern life batch built from 2D and 2E: local heat per block, burner phones, privacy glasses, tracker + mechanic sweep, delivery app shift (clean), SaaS shell front, Go live, cash app loan (clean, 40%/wk, collectors), crypto stash, encrypted crew chat, legal defense pool, bank flag on washing too fast, fake ID (casino), rideshare, social media slip, marketplace buyer, crew tax on their block, product shortage, group chat leak crew story. Clean vs dirty audit: loan, parent gifts, inheritance now clean. NOT built: card skimmers (real fraud), drone drops, cloud subpoena, gift card arbitrage, AI chatbot, BNPL, digital receipts, doorbell cams on house hits, medical bills, informant audit, personal toll. Art keys: g_loan g_crypto g_gig g_slip g_market g_tax g_sleak g_ride g_burner g_glasses g_flag g_short. tests/t_md.py.
- Nov 10 (v203 candidate, local, art pending): Rival kingpin (day 25+, 18+; scout, fight, truce; moves: cops tip, corner cred, undercut). 2026 realism (phone evidence + app payments, plate readers, Narcan, ghost gun kit, FAFSA + student loan; SC minimum wage DROPPED from the list Nov 10 per Chris). Supply chain (Business tab: raw, cut, pack, ship). Daily challenge (menu button, seeded luck per day, copy-for-Discord score, state code in dev). Dynasty (pass it down to a crew member or kid). Art keys: g_chain g_daily g_dynasty g_narcan g_rival g_rmove g_rface g_rdown + the crew/NIL 8. tests/t_big4.py, t_rival.py.
- Nov 10: Crew story missions (fam, beef, tip, ride, steal; stDay every 9+ days, 14% chance) and NIL upgrade (college stage 3, 18+, agent +25%, pulled on arrest or heat 60+). Built locally as v203 candidate, art pending (g_sfam g_sbeef g_stip g_ssteal g_ride g_nbrand g_nlost g_nagent). tests/t_story.py.
- Nov 9 late: Lose the tail, basketball/all-sport training rolls + diminishing returns, plug personalities, Where you stay moved to Spots, 7-day dirty money chart, difficulty dials, block identity, ending story epilogue, inventory capacity bars. Laptop layout checked (no overflow, two columns).
- Nov 9 evening (v198, not bumped): G1 car chase forks + armor; G2 Dial the Safe (quiet heists) + real gym spar; G3 Hotwire (steal car), Strip it fast, Weigh it (cuts), Scope it out/Overwatch (ambush); G4 Work the price (plug haggle), Poker face (connect haggle), Hawk Eye (snitch paper), Count it (worker cash); G5 Yard rules, Dead drop (prison package), Defend the trap (rival hits). 1C: action toast, risk word on licks, Collect all on Expenses, skill numbers, smaller art pops. Still open from G: Tail and lose the car (needs a delivery-tail event), Apex Shift (street race), Clean Paper (laundering rework).
- G1 foot run (Nov 9): on foot a chase is a side-scroll run (jump, hold for tall fences, slide), 2 stumbles = caught, PC keys Space/Up/W jump and Down/S slide, touch buttons. Car chase upgrade (roadblock choice, alley forks, lookout warning, driver widens lanes, armor) is still open in G1.
- G1a foot run (Nov 9): on foot a chase is a side-scroll run. Jump low stuff, hold for tall fences, slide under lines, 2 stumbles = busted, gap to the cops shown, heavy bag / bad knee / low energy / stress make it harder, a lookout shows obstacles early (otherwise they show late). Keys: Space, Up or W jump (hold higher), Down or S slide. Touch: Jump and Slide buttons. Car chase upgrade (G1b) still open; alley fork on hard runs still open.
- G1 foot run (no car = on-foot chase: jump, hold for tall fences, slide, 2 stumbles; PC keys Space/Up/W and Down/S, touch buttons). Car chase upgrade still open.
- F12 connect cool-down (Chris's version): a connect goes dark 1 week to 2 months after a caught shipment (7-28 days) or a raid on your people (14-60 days), with random excuse texts when you reach out. Shipments already ordered still land.
- F4 trap manager, F9 choices come back, F8 prison carries over, barber tips (built Nov 9 ~10:40, deployed with the next push, not bumped).
- Import / export saves: Backup button on the main menu, export file or copied text, 3-digit code good for 10 minutes (live).
- Pro athletes (stage 4+) cannot hustle, heist, lick, take blocks or open traps; quit the sport to unlock (live).
- Distribution needs a car (F5, live). City spots (F6) mostly built.
- F1 plugs remember you, F2 heat tells you why, F3 crew roles, F4 raids and upgrades, F7 turning 16, F10 weekly recap, F11 score (all live).
- Nov 9-10 (v198 to v201): the whole revamp is built and live: all mini-game reworks (car chase, foot run, safe, hotwire, strip, scale, overwatch, haggles, hawk eye, count, yard, dead drop, defend the trap, lose the tail, Apex Shift, Clean Paper, Iron Grip), inventory tabs, Smart Buy, Fast sell, and every tester report (basketball rolls, no shootouts in UFC/boxing, ankle monitor fix).
- Nov 10 (v201 + live ff67735, unbumped): Gang ladder built. Per crew: meet Enforcer at 30 respect on their block, kick it / slide on his opps (real fight) / buy product fills a hidden meter, he vouches to Underboss, then Boss, who can put you on with a connect. Dev button Ladder: unlock, tutorial entry, tests/t_lad.py.
- Nov 10: Hall of the block (plaque per finished run, title screen button, hustle-hall in localStorage, tests/t_hall.py) and The Last Big Deal (Licks, once per game, needs 18+, $250K net, $50K clean, car, driver 5+, lookout 5+; stages: Poker face terms, Hawk Eye setup, chase out; tests/t_lbd.py). Dev button Last Big Deal.
- Nov 10: Debtors (people on the block ask to borrow, 25% interest in 7 days; Money tab: Collect with Ask calm (Poker face) or Lean on him (fight), More time, Forgive; skip town a week late; state S.dtr, separate from plug fronts S.debt) and Corner cred (New face / Regular / Trusted per block, built by serving and Post up in Street business, +4%/+8% on J serves, fades when away). Dev button Debtor. Tests t_debt.py.
- Nov 10: Street news (Spots tab, reacts to arrests, races, big deals, ladder, skipped debts, high heat), Impound (a bust can tow your car 50%: pay fee 400+30/day or sneak it out with Hotwire + chase; auctioned after 21 days), Traffic stop (20K+ dirty and heat 50+: Play it cool / Drive off / Slip him money; 5-day cooldown). Dev buttons Impound, Traffic stop. Tests t_b4.py.
- Nov 10: Contacts web (Doc at hospital: half price at 40 favors, free at 70; Mechanic at car lot: new plates -12/-20 heat every 10 days, hidden compartment +8 stash at 70; Forger at pawn shop: new papers -20/-35 heat every 14/30 days; favors earned by running errands once a day) and Unc's wanted board (pays 115% for one gun, refreshes every 4 days). Stash spots not needed: the stash house, safe and guard dog already cover it. Dev button Contacts max. Tests t_con.py.

- Nov 10 BUILT (local, v203+ not deployed): SC-realistic law and loot, scaled to game days (classes on charges, court costs +107.5%, bench warrant, juvenile = no costs; tests t_crt.py). Original idea: (1) Value threshold: stealing under $2,000 is petit larceny (misdemeanor), over $2,000 is grand larceny (felony). Make bust charges and sentences depend on the value of what was taken or carried. (2) Sentence tiers by crime class: Class C misdemeanor up to 1 yr, Class A misdemeanor up to 3 yrs, Class F felony up to 5, Class D felony up to 15, Class A felony up to 30 (armed robbery, 10 yr minimum). (3) Court surcharge: a fine gets about +107.5% added (a $500 fine costs $1,037.50). If you can't pay, a bench warrant means a re-arrest. Would hook into the existing bust, court date, trial and bail systems. NEEDS CHECK before building: confirm the figures against SC code (scstatehouse.gov) and balance against current fine and sentence sizes.

- Nov 10 (idea from another AI, NOT built, build only on "build"): COURT DRAMA upgrade. We already have: 3 lawyer tiers, strategy choice (alibi witness / family character witness / attack evidence), plea, bail, trial day, snitch. NEW parts worth adding: (1) Court flavor by stage: under 18 = quiet juvenile family court, no jury, probation/community service/parents pay; 18-21 = fast General Sessions, plea pressure; late game = federal court, higher conviction odds, street alibis weaker, only top lawyers/laundering/witness tampering help. (2) More witness types: girlfriend (strong, but sinks you if the relationship is bad), paid stranger ($500, risky), homie (uses loyalty/respect). Witness can crack on the stand. (3) Act III: "Plead the Fifth" (safe) or "Take the Stand" (gamble on Street Smarts/Intelligence). (4) Plea bargain: state offers a lesser charge class to skip trial (fits the new SC class system). SKIP: 95% federal conviction, wiretap system, game-over sentences (clash with strikes).
- Nov 10 (BUILT, silent deploy, still v204): Court drama (plea, stages, witness types, take the stand, 4 pictures) + criminal record (priors add 10% to costs, max 50%; expunge misdemeanors $300 after 60 clean days; felonies stay; juvenile sealed) + pretrial intervention (first offense, nonviolent C/A/F/E, $500, dismissed) + news hooks. Tests t_rec, t_pti. Dev button "Add 3 priors".
- Nov 10 (built local, undeployed): skill hooks on law layer: Talk lowers pretrial fee (500-40/pt, min 250), Business lowers expunge fee (300-20/pt, min 150), Discipline shortens clean wait (60-3/pt, min 40).
- Nov 10 (built local, undeployed): court payment plan (half now, rest +14 days, one per bill, not for juvenile or after a bench warrant). Tests t_plan.
- Nov 10 (built local): OUT-OF-TOWN CONTACTS + DROPS (from Chris + other AI): encounters on trips (buyer builds trust, undercover cop check with Street Smarts, bartender tip sets a price spike), trust raises price bonus up to 20%, at 40% trust a weekly drop (setup cost cut by Business, payout, +3 heat, flip risk cut by Smarts, 18+), news hooks, dev button Charlotte contact 60%. Art keys needed: g_meet g_cop g_tip g_route (DONE, wired) in art list). Tests t_net, t_net2. Interactive home-block places already exist (Spots tab); extra city doors still parked.
- Nov 10 (built local): WALK AROUND CITIES: each out-of-town city has Walk around (60% of trip gas, energy, 5 actions, 3-day wait). Doors: Charlotte bank/courthouse/pawn/barber, Atlanta fence/truck stop/bar/barber, Houston warehouse/flophouse/dockside bar/barber, Miami luxury pawn/members club/bank/barber, plus Your contact. Actions: sell with city mult and sting risk, wash dirty cash (25% or 20%, Business cuts), pay court costs 10% off + expunge, bar fights, flop sleep, club gate (heat 30 or cash 1500), contact orders and drops. Art keys needed: g_cstreet g_bank g_club g_flop (collage in art list). Tests t_city.
- Nov 10 (built, deployed silent): FLY OUT + GANGS + PLUGS: fly-only cities New York, Los Angeles, Chicago (flight+rental, 18+, no product on the plane), fly or drive options for the near four; every city has a plug (needs trust 30%, sells ~30% under street into a local stash sold only in that city) and a local gang (hostility, tribute, talk, fight enforcer, shake-down at 60+). Trust sources: bar, club, barber, tribute, plug buys. Art keys needed: g_plug g_gang g_air g_fence (collage in art list). Tests t_fly. Full-screen city view with switch bar: shipped.
- Nov 10: city + fly art (8 pictures) wired and deployed. Art list empty.
- Nov 10 (deployed silent): Prison fixes (header says Inside, no turf/attention chip; texts and phone messages blocked in prison unless you hold a contraband phone, calls to outside still work). Dev menu redesigned: search box, Quick bar, collapsible groups (Law, courts and cities first), top Close, open state remembered. Tests t_dev.

## Living in other cities (from voice chat, Nov 10) - BUILT as v205 (see below)
- Home screen header shows your location: Columbia, South Carolina (home base). Changes when you relocate.
- Relocating is a real move, not a day trip. You keep ALL tabs and buttons. Each city has its own blocks, spots, studio, plugs, gangs, prices. Columbia stays playable.
- Big cities = luxury tier: higher rent and upkeep, bigger money (penthouses, cars, clubs, rich buyers). Miami house pays more than Columbia.
- Houses buyable/rentable in any city. "Rent out house" button (or via phone) pays weekly, clean cash, only when you press it.
- Gangs: cannot start a new gang in another city. CAN fly out/bring people (buttons: send N people, pick which soldiers to send/remove), recruit locally, take over blocks. Each soldier sent leaves Columbia, so home turf gets weaker.
- Right hand man runs the stash house at home. You text him jobs ("pick up this load", "make this drop"). Loyalty and skills decide if he does it or steals/messes up.
- Skills work everywhere (Talk = trust, Street Smarts = cops, Business = costs, Charm/Luck = meetings).
- Sports = separate legit lane, not a side thing. Sports follows you across cities (fights/games in each city, texts from team/coach/agent). On the sports route: no trapping, no dealing, no shootouts, and NO crew/stash/right hand man (you are out of the streets). Can go back to streets later but not both at once.
- Also: Rival screen and one other screen still have big pictures; shrink to thumbnails/thin strips.
- Add-ons (Nov 15): rings can open a branch in another city (send members), Business Manager runs out-of-town businesses, Right Hand runs home while you live away.

## v205 BUILT: Living in other cities (Nov 10)
Moving between 7 cities with real relocation, per-city block/gang/plug/spot names, price + rent scaling, houses + weekly rent-out (Money/Phone/Spots), crew fly-out/recruit/take blocks, right hand man texts, sports lane away games (no street), no travel cooldown, airport in Downtown, luxury perks in Miami/NY/LA/Chicago (penthouse, exotic car, VIP table), 24+ new faces, thin pictures, wide-layout gap fix, dev menu Cities group.

## v206 BUILT: new game layout
- Dock with code names + plain words, street news ticker, polaroid crew wall (tap to flip), quick glitch tab switch (reduced-motion safe), burner-phone text pop-ups + Phone app grid, crime board map for Move, dev menu "Layout" buttons, tutorial entry.
- Not done / ideas: terminal war room look, vertical swipe deck, real crew face photos on polaroids (now initials), hall/ladder polaroids with more detail, yarn visible between polaroids.

## v207 candidate (built, deployed silent, not bumped): sections moved + real phone (Nov 10 voice plan)
- Done: code labels off dock; ticker wraps + tap for more, What's happening box removed; flip card fixed; Phone = real phone (12 apps in 4 groups, opens inside with Back); Spots folded into Move (Here on block sections), Bag tab hidden (tap character card for fit/ride), Money/Circle/Me/Business sections routed (fight style, jobs to Me; laundering to Business; trap/workers/contacts/crew/family/turf/wallet/backer/side hustles/social/orders/burners to phone apps); plug face + Ride/Stay on each board card; ride picture pops on Ride; hoop row removed from Move mini games; local heat shown on Block.
- Still open: rival card to Your Circle + sweep remaining on-page pictures (street news, rival); in-game text still says "Spots tab" in places; gun on character card; dev menu buttons to open phone apps; real face photos on polaroids; phone dock fits on small screens.

## v207 BUILT (Nov 10): real phone + sections moved. Rival to Your Circle, Street news to Phone News app, gun on character card, dev buttons for phone apps, "Spots tab" text fixed. Still open: real face photos on polaroids, phone dock fit on small screens.

## Nov 10 evening fixes (deployed silent after v207)
- Street news comes from a named person (plug, friend, right hand, a kid, the Js) and pops up with its picture on each new item. Street business moved to Block. Where you stay and Living in moved to Business. Your people moved to Contacts app. Licks moved to a Phone app. Last Big Deal is now a text pop-up from the Right Hand (offered every 7 days when eligible). Jump bars hidden. Next day/Lay low/Nap bar and Time section show only at home. Character card has a "tap for fit, ride, gun" hint.
- Tester bug (assistantcoachricky): manager does NOT sell drugs the trap is not set to (Chris said keep it that way, Nov 10). Fix reverted.
- Nov 10 19:00: trap dealers sell whatever you give them (stash house for managers, their stash, or your bag), no per-trap drug setting and no limit on how many kinds (Chris's call). Moving up a level in sports drops overall by 10 (competition is tougher).
- Nov 10 19:15: moving up in sports now drops overall by 20% (min 10): 100 becomes 80, 60 becomes 48.

## v208 BUILT (Nov 10): fixes after v207. Street news with sources and pop-ups, Street business on Block, Where you stay in Business, Licks phone app, Last Big Deal as a text, home-only time bar, dealers sell whatever you give them, sports move-up penalty.

## Nov 11 ideas (from Trapper RPG update video)
- Loan shark ALREADY IN (Mr. Vi + collector). Only add: due-date texts on phone + calendar countdown
- Spy/lookout: pay crew to scout rival stash (Scout a rival crew BUILT in crew jobs; standing version = Watch network in Crew rings)
- Quick deals: ALREADY IN as plays (Phone tab, they text for product). Not needed.
- Random street events: short pop-ups, 2 choices (tip, cops, friend locked up)
- Enforcer jobs: moved into Crew rings (Muscle + Enforcer powers)
- Customer moods: change price, better dealers read it
- End-of-run replay clip: REJECTED by Chris Nov 11, do not build
- DonMojo (Nov 11): boxing should be its own thing in the Sports tab, separate from school (no school boxing program). Trade offers now skip boxing/MMA/track. Separate boxing path still open.

## Crew jobs by rank (Nov 11, from Gemini list, tweaked; build when Chris says build)
Existing routes (guard/trap/rob/scam, 2 days) stay. Add "Send on a job" per member showing rank-fit jobs; costs the member's time not my energy; risks land on member (busted, hurt, betrayal at low loyalty); result text back.
1 Scrap run (Soldier, Scam ~$150) 2 Fake papers drop (Scam ~$600) 3 Collect protection (Enforcer ~$500 + block rep) 4 Guard poker room (Enforcer ~$900, jackboys) 5 Collect a debt (Enforcer, uses Debtors) 6 Hit rival restock (Stash Leader/Enforcer, raises beef) 7 Move stash before raid (Stash Leader) 8 Bribe drop (Right Hand, cuts heat) 9 Truck hijack (RH/Captain day 40+) 10 Fix a street race (Soldier/Enforcer) 11 Flip a rival soldier (RH, high loyalty) 12 Ghost run (Stash Leader/RH, 18+, big clean money)
Cut: corner watch, drug run, chop shop (already exist).
Crew jobs PRICING (Nov 11, matches game formula: base x (.55+skill*.1) x level x RH 1.12 x loyalty; loy<30 35% skim half): 1 Scrap 120-350 h+2 | 2 Papers 250-700 h+4 cost 50 | 3 Protection 300-800+rep h+6 | 4 Poker guard 400-1000 h+5 | 5 Debt = debt, keeps 15% h+4 | 6 Rival restock 600-1500+product h+10 beef+20 | 7 Move stash cost 200 saves raid loss | 8 Bribe heat-15 cost 800-1500 | 9 Truck 2000-5000 goods h+15 day40+ | 10 Race fix 800-2000 stake 300 h+6 | 11 Flip rival soldier cost 1000 h+5 | 12 Ghost run 3000-7000 clean cost 500, 18+. Top jobs locked by rank/day/age.
- Nov 11 BUILT (skin10, local->live): Crew jobs by rank (Phone > Crew > Jobs, 12 jobs + Scout a rival crew), raid shield from "Move the stash early", 7 random street events (10% a day), dev buttons (Set up crew for jobs, Street event now, Finish all jobs now), tutorial card. Still open from this batch: customer moods, Real estate office place, boxing separate from school.
- Nov 11 BUILT (live, silent): Customer moods (flush +15% / tight -12%, daily per customer, good talkers dodge the tight ones), Real estate office place in Move (buy/sell rentals and move homes only there), boxing/MMA no longer benched for grades and show as "Your gym". Nothing left from the Nov 11 batch.
- Nov 11 ART IN (v209 batch): ev_* and crewjobs pictures wired and live. Nothing pending.
- Nov 11 BUILT (live silent): Phone redesign (skin11): fixed phone frame with status bar and home bar, lock screen once per day, home widget, 14 icons with badges, 4-app dock, open animation, Messages as chat bubbles, Wallet as a bank card (Phone/apps/cameras section moved in from Money), News as a post feed, other apps restyled. Polaroid squares fixed (.ph class clash), card pictures hidden in panes.
- Nov 11 (Messages merge, not built yet; waiting on "build"): one chat screen with Text everybody and Pass out your number on top; animated blast (your bubble, then replies pop in with typing dots); orders arrive as customer bubbles with a Fill button (Orders app goes away). My adds: typing dots and seen ticks; replies depend on customer mood and hook; blasting too many texts raises local heat and a Burner swap clears it; one blast a day for 3 energy; order bubbles have a timer and late means the customer goes cold; quick reply chips (Pull up, Price is up, Not today).
- Nov 11 (idea, not built): Fight rework. Fighting is still the original Dodge/Hit timing game (fighter styles boxer/brawler/street). Rework: tutorial card with Start, 3 rounds, jab/hook/block buttons with enemy tells, stamina, combos, finisher; same game for street fights, boxing, UFC and gym spars.
- Nov 11 (Gemini ideas, not built): FIGHT REWORK: 4 thumb buttons (Dodge L/R, Guard, Strike tap light/hold heavy), enemy tells (red left/right, yellow unblockable, blue opening), 3 rounds x 30s, stamina + gasping, 3-hit combo unlocks finisher, styles (Boxer perfect-dodge counter, Brawler guard/armor, Street dirty tricks), Muscle/Hustle/gear scaling. OLD MINI GAMES: basketball swipe arc with drift, football 3-lane runner, track cadence pulse, talk-it-down aggression vs compliance meter. NEW MINI GAMES: cut and bag (scale), plug negotiation (3 replies by mood), escape a raid (floorplan), lockpick, court appearance, stash hiding (drag items), bribe drop, counterfeit detection (UV), tattoo/barber trace. SKIP: ATM skimming (real fraud). RUN IDEAS: rival takes unattended blocks, Day 15 path (Legit vs Kingpin), daily headlines w/ effects, unlock starting traits, informant burner tip, clean-money legacy 15%, 6 ending tiers, crew betrayal meter, gentrification every 7 days, daily lick contracts. UI: color-code clean/dirty buttons, one Map/Travel place, cards drawer on Block, group phone apps, merge Expenses into Wallet (ask first).
- Nov 11 BUILT: fight rework (20s round), football lane runner, basketball angle+power, track stride pulse (also Run a meet), Talk it down meter. Dev menu has Test buttons for each. Shootout still old.
- Nov 11 BUILT UI pass: compact stats, one goal at a time (mission hides Next), one-row icon tab bar + More sheet (mobile), compact plug card (tap to expand), business cards grid, pop-up pictures capped, clean-cash green/amber ring on price buttons of $5,000+.
- Nov 11 (DonMojo idea, not built): Processing and growing. Weed concentrates (wax, edibles, butter, syrup) as value-add products; coke to crack cook; learn growing from a grower in a legal-state city, closet grow, then grow house or outdoor grow (illegal, raid risk), then brand and dispensary (legit clean-money business). Plan: needs a place (real estate), skill, energy, days, heat; mini game for cooking; 18+.

## Make it (built, Nov 2026)
- Business tab "Make it": closet grow ($200, 4 days, ~80g), grow house per owned property ($1,500, 6 days, ~400g, optional security), raid risk at harvest scaled by heat.
- Javi texts from day 6 and teaches edibles, wax (Press hold mini game) and grow houses for $500. Cook (rock) needs a property, 12 second heat mini game, bad batch chance.
- Products sit in S.mk.pk and are sold from Make it for dirty cash. Mexico connect (Mateo, $4,000 clean): coke at ~70% street, 3 days, 10% seizure. Dispensary at 21+ rep 50: $10,000 clean, wash up to $2,500 a day at 20% fee, $500/day overhead.
- Lost connects now send a text. Dev menu has Make it tests.
- Still to do: shootout rework, restyle Move/Block/Licks, Cuba cut.

## Go inside the spots (Nov 12)
- Keep current Move tab. Tapping a spot you're at opens a small "inside" scene (art backdrop, people, few tap spots) instead of a long button list. Full map view parked for later (map-mockup-8.html is the look). Animated cutscenes = pre-launch polish only.

## Map phase 3 (not built)
- Per-customer and per-cop-patrol positions (the game does not track a block for customers or patrols yet).
- City-specific map art for other cities.
- Add-ons (Nov 15): Watch network reveals patrol positions on the map; customers show as dots on blocks with Js money left (Polish pack). Crew ring jobs show as small icons where they're working.

## Getting attention (not built, waiting for "build")
1. Fast first load: instant title screen, load art in the background, compress the biggest pictures (file is about 19.8 MB). ~1 hr
2. Link previews: picture, title and one-line hook when the link is pasted in Discord, texts, Instagram. ~20 min
3. Share card at the end of a run: picture with name, days survived, cash, rep, one-tap save/share. ~1 hr
4. Daily challenge and leaderboard: same seed for everyone each day, ranked by final cash. Needs a small server or free service. ~3-4 hrs
5. Trailer clips: record real gameplay (map, trap house, mini games) into 15-20 second vertical clips. ~1 hr
6. Listings on itch.io and browser-game lists with the new art as the cover. ~30 min
7. Simple privacy-friendly analytics to see where players quit. ~30 min
Order if built: 1, 2, 3 as one batch (~2 hrs), then 5. Leaderboard only after people are actually playing.
- Add-ons (Nov 15): share card shows your crew rings, followers and ending. Daily challenge seeds a random crew to start with.

## Balance notes (not changed)
- Idle burn about $14-20/day for most characters; Tank burns about $130/day (soldier pay) with no warning; Life starts tight ($1,000).
- Businesses (barber, car wash, laundromat, club) pay back in about 67 days, but a Normal run is 35 days. Check how score counts them, or lower the costs / add a score bonus.

## Business upgrades (instead of only cutting prices) (not built) — each level also unlocks more for the Business Manager (Crew rings)
- Lower base price a bit, add 3 upgrade levels per business paid from clean money (like trap fortify). Each level raises daily pay and unlocks a perk. Each upgrade should pay back in about 10-12 days.
- Club: base $35k. L1 VIP room $8k (+$300/day, VIP sells +30%), L2 security $12k (cannot be shut down, fewer fight events), L3 headliner nights $20k (+$700/day, +fans for rappers).
- Barber: more chairs, then a back room that cleans more money. Car wash: second bay, then a detail shop with a rich-customer bonus. Laundromat: more machines, then a bigger cash-cleaning limit.
- Also: show daily crew cost on the cash display / character card (Tank's soldier costs $150/day). About 2-3 hrs total, test payback with played runs.
- Add-ons (Nov 15): Business Manager (Crew rings) runs each business; upgrades unlock what he can do (L1 restock, L2 wash more per day, L3 handles events). Businesses can be ring HQs (car wash = car ring, club = scam/robbery tips). Protection money: Muscle guards them; unguarded businesses get hit.

## BUILT Nov 13 (skin27, live silent, not bumped, art pending: g_search, g_keypad)
- Licks with real loot: S.loot items (pockets 4, book bag 8, trunk 6), no bag = pocket stuff only, big stuff needs a car. Jewelry sells only at the pawn shop (40-60%, teens 40%), electronics at pawn or a plug with 25+ trust on their block (up to 68%). All dirty. Selling inside 3 days adds heat. Cop stop and search (under $2,000 seized + write-up, $2,000+ busted), home stash (raid takes it), busts take loot, trunk loot goes with the car. Licks app shows what you hold.
- Sort: house alarm panel (40%), store alarm panel (your choice), push-to-start cars (50%), scam buyer's phone, unlocking stolen phones.
- Pin Cracker: house safe, store back-room safe, pharmacy locked cabinet, half of heist safes. Fail = alarm + heat unless the panel was killed first.
- Dev menu group "Licks and loot (new)", 2 tutorial pages. Test: dev/t_l27.py. Source: dev/skin27.html + dev/build.py.
- Not done from the idea: small guns and pills as loot items, daily lick contracts.

## Face audit Nov 13 (live silent)
- One name = one face now (skin29): same-name people in different lists share a picture; workers and people looking for work show faces. Pronoun fixes for female crew/workers.
- Still need art: 18 missing faces, 6 city plugs, 6 look-alike redos, 4 text/brand/scene redos, 16 old-style redos (see art list F1-S4).
- Not checked yet: event, place and scene pictures. Sam's face reads female but text says he: ask Chris.

## BUILT Nov 13 afternoon (skin31, live silent, not bumped)
- Plug rework: plugs call you (trust 40+, new load at 10-15% off, good that day), pull up on you (trust 50, or 40 if they called; +8% price; no day passes; once per plug per day; not when heat 70+, on the monitor or out of town), or you drive to their spot. Block tab lists your plugs with Pull up. Meet screen reuses the normal buy/sell. Dev buttons, tutorial page. Test dev/t_plug.py.
- Bug pass: 8,800 random clicks over 4 characters, 0 crashes, 0 broken popups, 0 money errors; clean-money audit of 28 big purchases found no leaks.
- Balance left for Chris: Unc's wanted board pays 115% of a gun's price (buy from Unc, sell to the board = free money every 4 days). Businesses pay back in ~67 days vs 35-day run. Tank's crew cost has no warning.

## Nov 13 12:15 (live silent)
- Meet the plug: Get introduced on the Block tab (needs a vouch: friend, crew, plug at 60 trust, or rep; fee 100/300/800; Low = pay and you are in, Mid/Big = Poker face; fail = cold 4 days; one a day).
- Balance: wanted board 115% -> 80%; businesses cheaper and pay about double (payback ~23 days); crew pay warning.
- Duplicates removed: Nap (Time tile vs top bar), Licks (Heists tab vs Licks app; now only the app). Loot list sits inside the Licks app.
- Family merged: guardian (chores, give money, car) and family texts moved from Contacts into the Family app.
- Story ties on plugs: a plug you date, or Lucky's ex / cousin's homeboy (Tre), pulls up at any trust with no delivery charge, calls like a trusted plug, and vouches at 30 trust; Slick gets +20% at intro meets.
- Driving: with a car, moving between blocks takes no day ($5 gas, 3 energy). Walking or too tired still takes the day.

## Day and night on the energy bar (idea from Rock Beno + Chris, Nov 13, NOT built, wait for build)
- No new clock. The energy bar IS the day: phase comes from energy spent today (Morning 0-35%, Afternoon 35-60%, Evening 60-80%, Night 80-100%). Bar empty = day over.
- Naps and energy drinks give energy back but never rewind the phase.
- Phase changes things: school/jobs/bank/court/lawyer daytime only; pawn, mall, car lot close at night; club, strip, dice, street race evening and night; houses are empty by day (easier lick) and people are home at night; store and pharmacy licks easier at night; fewer patrols late but stops are harsher; Js pay more at night; plugs pull up any time.
- One tap 'Kill time until night' spends the energy so nobody waits. Header shows a sun/moon on the bar. Sky tint per phase.
- Size: about 3-4 hrs with tests. Gaps found Nov 13 and not fixed: rideshare/bus ignore the ankle monitor, a 14-year-old holding a car can drive, flying with stolen goods, pawn 'Hit a house' lit with no tip, $25 ride offered when you own a car.
- BUILT Nov 20 (skin82): Chris picked the 12-hour clock. 10 AM to 10 PM, energy spent = time (8 min a point), moving blocks 1 hr (30 min with a car), licks 3 hrs, night after 6 PM (darker screen, Js pay 10% more), 10 PM = day over (energy actions ask to end the day), clock chip next to the day, phone shows game time, dev buttons. LEFT: rings working at their own hours.
- PARKED (Nov 13): testers may want a full 24-hour day with nightfall instead. Chris is asking them. Do not build either version until he says. Same choice as the 12-hour clock (Time vote option 4, under Plugs on the Move map): pick ONE time system.
- Add-ons (Nov 15, applies to whichever time system wins): rings work at their own time (robbery and car ring at night, scam ring by day, Business Manager during open hours), animations darken the map at night, Js pay more at night.

## Gaps found Nov 13 (NOT fixed, waiting on Chris)
- Age 14 with money can: rent a stash house, hire soldiers and trap workers, go to war / pay for a hit, buy a getaway car and Pro Pad, drive to Charlotte/Atlanta/Houston/Miami, put a lawyer on payroll, pay an informant on the force, buy a parent a car, throw a $2,000 block party.
- Place gaps: Punch cards (says 'at the mall') works from any block; open a trap house on a block you are not on; Go meet people from the phone anywhere.
- Movement: rideshare and bus ignore the ankle monitor; a 14-year-old holding a car can drive; flying with stolen goods; pawn 'Hit a house' lit with no tip; $25 ride offered when you own a car.
- Not checked yet: prison/jail, energy costs per action, school rules, businesses, relationships.
- Nov 13 12:40: all 17 gaps FIXED (skin33): age limits on stash house, soldiers, workers, war, hits, getaway car, Pro Pad, driving out of town, lawyer, informant, parent car, block party; punch cards only at the mall; trap house only on the block you are on; meet people only at the park; rides and bus respect the monitor; no kid driving; no travel with stolen goods; pawn house button needs a tip; ride with a car = you drive. Test dev/t_gap.py.

## Plugs on the Move map + bulk buying (Chris, Nov 13) BUILT Nov 13 1:50 PM, live silent, v210 not bumped
- Numbers chosen: contact floor 20 trust; 60+ always open; text opens the spot today and tomorrow; going to a spot costs what a move costs (a day on foot, nothing with a car), the meet itself is free; plug comes to you only when they call (8% more) or for story ties (free). Units: Weed Low 0.5 g / Mid ounce / Big QP; Coke and Molly Low 0.5 g / Mid half ounce / Big QP; Xans and Percs Low 1 / Mid 50 / Big 500; Lean Low 1 oz / Mid 4 oz / Big pint. Intro win sets trust 22 (30 with a strong vouch). Move map markers are icons now. Tests: dev/t_plug.py (21), t_tie, t_intro, t_gap, t_fuzz.
- Original notes:
- Remove the plug card from the Block tab (the old per-block plug with Kick it, Ask for a front, Pitch, Slide on opps, Rob her).
- Plugs show on the Move map in their own section, as spots you go to. Their actions (front, pitch, slide, rob) only show when you are meeting them.
- Trust 60+: you can always pull up on them (go to their spot any time).
- Below 60: a plug is a phone contact once trust hits a floor (suggest 20). Text "let me pull up" and their spot appears on the Move map for that day, then you go.
- Buy sizes depend on the plug and the drug: Low plug = grams/pieces (beginner), Mid = ounces, Big = QPs and pounds. Prices and stash space follow the unit.
- Open: contact trust floor, does going to a spot take the day, per-drug unit table, how this changes Pull up (8% markup) and the daily call discount.
- Needs: dev menu, tutorial, plug tests (t_plug, t_tie, t_intro), clean/dirty cash on bulk buys, map tags. About 3-4 hrs, best for Opus/Fable.
- Time vote option 4 (Chris, Nov 13): a short 12-hour clock, 10 AM to 10 PM. Every action costs hours (deal 1h, move 1h or 30 min with a car, job shift 4h, lick 3h, gym 2h). After 6 PM it is night. At 10 PM the day ends. Energy stays as how tired you are; the clock is how much day is left. Not built, waiting on the vote.
- Nov 13 7:35 PM (Chris corrected): size follows plug level only. Low 0.5 g / single pill / 1 oz Lean; Mid ounce (Weed, Coke, Molly) / 50 pills / 4 oz; Big QP / 500 pills / pint. The PRICE of the ounce follows quality (it already did): e.g. Mid plug ounce of Weed about $160 Reggie, $290 Mids, $530 Exotic; ounce of Coke about $1,200 Stepped On, $2,260 Mid, $4,200 Fish Scale. Test dev/t_unit.py.
- Nov 13 7:45 PM balance: Big plugs 10% cheaper (was 15%); bulk discount cut (QP 5% was 10%, pound 9% was 16%, key 12% was 22%; pills and Lean cut the same way); Js money x1.5 plus 1% per rep point up to +50%. Big-plug QP profit to the Js now about 85% on Weed, about 115% on Coke (was 122% and 143%).
- Nov 13 7:50 PM: Home button on the Move map (Rock Beno): 🏠 pin on the map and a Home row on the phone list. Tap = head home (normal move cost); at home it opens Next day / Lay low / Nap and your place. Test dev/t_home.py.

## Who builds what (Nov 14)
- Me (Sonnet): Lockpick, Vault code, Roof run, Memory tiles, Rotating locks (self-contained mini games, each hooks into licks/heists, tutorial card + Start + keyboard).
- Fable/Opus: 1) Heist crew, 2) Police scanner, 3) Legal side gigs, 4) Chains and clothes (status), 5) Jail upgrades. Each needs dev menu, tutorial, tests, clean/dirty cash.
- Already exist, do NOT build: burner phones, chop shop (Strip it fast), car chase, hotwire, street race, crew jobs, Heists inside the Licks app.
- Heist crew = NOT a new system. A Crew Boss tier of crew jobs plus the Licks app heists. Roles: driver, lookout, inside man (from your crew). Prep day to case the place, split of the take, bigger payout and heat, a low-loyalty member can skim or snitch. Two ways: you run it with mini games, or you send the crew (2-3 days, they text back).
- Police scanner: see which block cops are on and heat events before you move. Legal side gigs: delivery, tow, taxi (clean money, mini games). Chains and clothes: rep-based drip raising respect, lowering snitch odds. Jail upgrades: prison already exists, only add jobs, fights, contraband, lawyer cuts sentence if they are not in yet.

## Nov 14 builds (Opus)
- 1) Heist crew BUILT (skin35, live silent). Roles: jewelry = inside man; truck = driver + lookout; bank = all three. Role bonus: driver and lookout +2% odds per skill point over 3, inside man +2.5% per point plus 2% take per point. Case it: takes the day + 10 energy, +12% odds for 3 days. Split per crew member on the job: Low 10% (-4 loyalty), Fair 15% (+1), Big 20% (+5). Send the crew: jewelry 2 days, truck and bank 3 days; needs an Enforcer+ (jewelry) or Right Hand / Block Captain (truck, bank) on the job; truck from day 15, bank from day 30; take x0.85, heat x0.5 (fail x0.4), RH/Captain lead +5% odds. Skim: loyalty under 30, 35% each, takes an extra share. Snitch: loyalty under 20 or snake, 20% when sent (whole crew picked up, heat +20), 15% when you run it (heat +15). Test dev/t_heist.py.
- 2) Police scanner BUILT (skin36, live silent). Patrols: 1 block a day, +1 at heat 40, +1 at heat 75, +1 during a task force (max 4), weighted toward blocks with local heat, your home block in a task force, and where you are when heat is 50+. On a patrolled block: serving the Js +2 heat a sale (and +2 local heat), a lick +4 heat, cop searches on stolen goods twice as likely. Scanner: pawn shop, $350, 16+; shows 🚓 per block on Move, the phone block tabs and the map, plus task force forecasts, raid risk, traffic stop risk and stolen goods warnings; 30% chance to tip you off before a raid (once a day); home city only. Test dev/t_scan.py.
- 3) Legal side gigs BUILT (skin37, live silent). Delivery and tow already existed (no mini game); added mini games and a new Rideshare driver. Delivery: 16+, 8 energy, lane run 20 s (grab orders, dodge), $50 to $150 by score plus $25 with a car. Tow: 18+, 10 energy, hook 4 cars in the green (window 18% plus 1.2% per Muscle point), $70 to $200, 10% glovebox bonus stays (dirty). Rideshare: 18+, 12 energy, own car (not stolen), lane run 22 s, $90 to $230 plus $15 to $45 tips at 70%+ score; carrying 50+ units has a 15% chance of heat +6. Three wrecks ends a lane run. All clean, once a day each, not on the ankle monitor. The two delivery shifts (Side work and the online one) now share one daily slot. Test dev/t_gig.py.
- 4) Chains and clothes BUILT as a status layer (skin38, live silent) on the existing mall jewelry and fits (not rebuilt). Drip = rep of owned jewelry + fit rep. Tiers: Fresh 1+, Flashy 4+, Iced out 9+, Untouchable 15+. Backed when rep >= 3x drip. Backed: snitch odds x0.9 / 0.8 / 0.65 / 0.5 (heist crew rats, crew snakes, snake friends); from Flashy up, the crew that runs your block +1 respect a day (+2 Iced+), your crew +1 loyalty every 3 days (+2 Iced+, cap 75). Fake drip: robbers can jump you at any heat, 1.5x chance. Shown on the character card and at the mall. Test dev/t_drip.py.
- 5) Jail upgrades: NOTHING TO BUILD (checked Nov 14). Already in prison: jobs (kitchen, laundry, law library, maintenance; pay to commissary, laundry hides contraband, library cuts days, maintenance helps drone drops); fights (somebody tests you in the dayroom, collectors for fronts, gang order fights, Yard rules); contraband (phone, shank, drug packs, packages, drone drops, black market, searches and cellblock raids); lawyer cuts sentence (call lawyer $300 for 1 to 2 days, up to 3 calls; retainer lawyer files motions; parole hearing at 60% of the sentence, helped by a job, the library and a retainer). Possible later: keys on the pre-fight 'talk it down or throw down' choice.


## Done (Nov 14, Sonnet)
- Lockpick (back door), Vault logic (safes, half the time), Roof run (alarm run on foot) are in as skin39. Test: dev/t_mini.py. Left for me: Memory tiles, Rotating locks.

## Tester ideas Nov 14 (assistantcoachricky, Chris said "that should work") - NOT BUILT, wait for "build"
- 3D printer (expansion of the ghost gun kit, which is a $350 pawn shop pistol for 18+ today): at 18 buy a 3D printer at the pawn shop, or get offered one on the block in a random street event. Print switches and sell them for a small profit (dirty cash). Should carry real risk: a big charge if you are caught holding them, heat on every sale, raid risk where the printer sits, buyers can be undercover. Needs a place to keep it (your home or a property).
- (Now part of Crew rings: Robbery ring.) Send soldiers on licks, not just heists. Heists already have "Send the crew" (built Nov 14). Licks would work the same way through crew jobs: pick a soldier for a house, store or car lick, they are gone 1 day, bring back cash or stolen goods (into your stash), skim risk under 30 loyalty, can get caught (hurt or picked up), you get part of the heat.
- Nov 14: Sam is a she (Chris). Added to the female name lists for crew, friends and workers. Mission check: all 6 characters' story missions still work after the plug move; first buy works for everyone (text the plug, meet, buy grams).
- Add-ons (Nov 15) for the 3D printer: printer sits in a ring HQ house (Realtor houses). Scam ring can sell the switches online (more money, federal risk). Watch network warns before a raid where the printer is. Upgrades: second printer, better filament (fewer jams).

## Unc's tire shop as the stolen car buyer (Chris, Nov 14) - BUILT Nov 20 (skin77): no chop shop = Take it to Unc's, he keeps 55% at first down to 35% with trust, 8% cop-roll heat, he texts you; car ring Unc sales unchanged. (Car ring sends cars here if you have no chop shop)
- Nov 15: chop shop owners can already park a stolen car on the lot and keep their own car (built). Unc's idea is now only for players WITHOUT a chop shop.
- Today a stolen car just sells on the spot ("Sell it to the chop shop") or you keep it. Change: no instant sale. You drive the stolen car to Unc's tire shop (he is shady) and he strips it down for you, for a cut. Fits the map: Unc's tire shop is already a place on the Block map.
- Unc's strip pays less (he keeps a cut, say 50 to 60%), takes a day or has a cop-roll heat risk, and trust with Unc can raise his cut.
- When you own your own chop shop ($8,000 clean, already built) you strip it yourself with Strip it fast and keep all of it, so it pays MORE (today 1,500 to 3,000 flip, parts by score). That is the reason to upgrade.
- Needs: dev menu button, tutorial line, dirty cash only, age 18+ for the chop shop, keyboard on any new mini game.
- Add-ons (Nov 15): Unc's trust grows with every car (better cut, he starts tipping you on cars worth stealing). He can sell you parts for your own rides. If Unc gets raided he can snitch on where cars came from unless trust is high.

## Who builds what, round 2 (Nov 14, Sonnet's suggestion, Chris to confirm)
- SONNET: Memory tiles (30m), Rotating locks (30m), Unc's tire shop buys stolen cars (40m), Soldiers on licks (about 1h, wires into crew jobs), 3D printer (about 1h).
- OPUS/FABLE: Reputation by block, Seasons and city events, Bills that bite, Bail and lawyer choice, Worker plugs pushing their old menu, Barber favors and the cousin at 16.
- One builder on the repo at a time.
- Nov 14 weak-point fixes (skin40): first-day guide on the Block tab (4 steps that tick off by themselves, then a where-things-are card; only new games, day 2 or less); teens start with a Mid plug instead of a Big one; on phones Plug spots and the scanner fold to one line after the guide (Show / Details); fake drip robbery and unseen patrol heat now say why. Test dev/t_help.py.
- Nov 14 balance run (6 characters, 35 days, simple buy-and-serve bot, 3 runs each): with the Nov 13 Js boost (x1.5, +1%/rep to +50%) day-35 cash was about double the old budgets ($46k to $73k vs $27k to $35k). Lowered to x1.2, +1% per rep up to +25%: now about $37k to $54k, so the $45k and $54k missions are reachable but not easy. Old save (made on the pre-Nov-13 build) loads clean in the new build: all tabs and apps draw, 6 days play, no errors. Tests: dev/sim.py, dev/t_oldsave.py.

## Extra ideas from Opus (Nov 14) - NOT BUILT, wait for "build"
- Pawn buyback: jewelry you pawn can be bought back within 7 days for the price plus 20%, like a real pawn ticket. Gives drip players a way to get cash fast without losing the chain for good. (~30 min)
- BUILT Nov 20 (skin77): Plug family tier (5% off buys, welcome text, task force warning at heat 50+ with heat -4), Undercover J tell row at attention 30+ (Don't serve him = no undercover on that block today, costs 8% of the Js money), 3D printer (pawn shop $1,200 18+, print 2-4 at home once a day for 10 energy, 15% jam, sell ~$200 each dirty, heat +2 each, fed buyer chance = busted).
- Plug family tier: at 90 trust a plug gives family price (5% off), holds a load for you for a day, and warns you when a task force is coming. Lose it if you get caught snitching. (~45 min)
- Undercover Js: now and then a "customer" is a cop. Street Smarts shows a tell ("asks too many questions", "new face, clean shoes") so you can walk away; selling to one is a bust. (~45 min)
- Scanner texts: if you own a scanner, a short text when a patrol moves onto your current block. (~15 min) (Watch network in Crew rings upgrades this)
- Unlock guides: when a new system opens (crew, heists, scanner, plugs calling), a one-time 3-step mini guide like the first-day guide. (~1 hr)
- Nov 14 art in (skin41): 50 new faces wired (F1 to F5, R1 to R3, S1 to S4, plus Big Ray and Uncle Sal for the city plugs, Mr. Dell and Sweets). Held back: La Reina (neon CAFE/BAR signs) and Ghost (looked like a famous rapper), redo in the art list. The realistic heist picture was not used; Chris wants all event art in the hood cartoon style, prompts E1 to E4 rewritten. Test dev/t_art.py.
- Add-ons (Nov 15): Plug family tier also opens fronting bigger loads and their connect's number. Undercover Js get spotted by the Watch network. Pawn buyback ties to drip (Chains and clothes) so you can flex then pawn in a pinch.

## Pounds in the inventory (Chris, Nov 14) - BUILT Nov 20 (main file amt): amounts show biggest pieces first ("1 lb, 1 oz, 24.5g (500.5g)", lean "2 cases, 1 pint (400 oz)"); count stays in grams/oz so quality and fake carry through; buy/sell size buttons already had Zip/QP/Pound. Lean: Gallon (128 oz) and Case (12 pints, 192 oz) sizes, Big plugs only. LEFT: break-down button (not needed while counts stay in grams), scale mini game.
- Keep the real count in grams (or pills). Only change how it shows and moves. Sizes: oz 28g, QP 112g, HP 224g, pound 448g (Chris's numbers, 1 lb = 16 oz of 28g). Pills: packs of 50, 100, boat 500.
- Inventory shows the biggest pieces first, e.g. "1 lb, 1 oz, 6g".
- Break down button per drug: lb to 2 HP or 4 QP, HP to 2 QP, QP to 4 oz, oz to grams.
- Selling: a buyer who wants a pound, HP, QP or oz gets that piece in one tap instead of sliding all the grams.
- All drugs use one shared setup. Quality and fake/cut product must carry through every split (test with cut and fake). Same stash space as the grams. Dev menu button, tutorial line, tests.
- Add-ons (Nov 15): multi-buy steppers use the same pieces (oz/QP/lb buttons). Right Hand Man and Stash Leader move product in pieces. Breaking down takes the scale mini game for perfect weight (bad weigh = customer complaints).
- Lean cases (Chris, Nov 17): lean sells in oz now (1 oz, 4 oz, pint 16 oz, quart 32 oz). Add a gallon (128 oz) and a case = 12 pints = 192 oz. Big plugs only (18+). Same break-down button: case to 12 pints, pint to 4 oz, oz to 1 oz. Quality and fake/cut carry through. Dev menu button and tutorial line.

## Dialogue fix (Nov 14, not built yet; wait for "build")
Problem: everyone sounds the same, stats are inside speech, robot/system lines, no back-and-forth, no memory.
1. A voice for each character: Low plugs loose and slangy, Big plugs short and calm, lawyer formal, judge cold, guardian worried and mad.
2. Numbers out of speech: dialogue is the line, and a small tag under it shows the effect (🔥 Heat +8).
3. Real text threads: chat bubbles with history, typing dots, 2-3 reply choices that change price or trust.
4. Plug meet as a short talk: pick a tone (respect, haggle, flex); Poker face unlocks a bluff line; a bad pick can make the plug walk.
5. Courtroom as 3 scenes: the prosecutor, then your lawyer (quality shows), then the judge rules; choices like "Yes your honor", "Speak up" or "Stay quiet"; the judge brings up your record.
6. Callbacks: people bring up what happened before (short money, getting popped).
7. Trust changes the tone ("my boy 💯" vs "u got my money or nah").
8. Rewrite pass on every robotic line, with Columbia SC street flavor.
Cursing: Chris wants real cursing in the dialogue (shit, damn, ass, bitch, f-word where it fits; no slurs). Add a Settings toggle "Clean language" that swaps curses for clean words (default OFF = cursing on).
Start with 2 + 8 on texting, court and plug talk (~5-8% usage). 3/4/5 are ~10-15% together.
- Dialogue pass 1: BUILT Nov 14 (skin45). Plug voices by level + trust (texts, intro meet, calls, greeting at the meet), crew/heist/connect texts rewritten, numbers pulled out of texts into a tag, court talks (Judge Harlan, Solicitor Price, bailiff, your lawyer by tier), cursing + "Language: Raw/Clean" on the main menu. Still to do: 3 reply choices, 4 plug meet tones, 5 full court scenes, 6 callbacks.
- Add-ons (Nov 15): each ring has its own voice in The Gang chat (scammers smooth, robbers short, drivers hype), and ring leaders bring up past busts and wins.

## Real phone (Nov 14) - BUILT (skin46, see last line)
1. Lock screen with time/day and stacked notification banners; tap to open the chat.
2. Messages app: chat list (last line, unread dot, time) and full threads with bubbles, read receipts, typing dots.
3. Reply choices in threads ("bet", "what's the number", "nah").
4. Incoming call screen (face, Answer/Decline), missed call log; plugs get mad if you dodge.
5. Home screen apps: Messages, Contacts, Bank (clean money only), Map, Camera (loot photos), Settings.
6. Battery and signal: dead phone = unreachable, charge at home; unpaid phone bill shows "No Service".
7. Burner phone for plug business: less heat, breaks, can lose contacts.
8. Notification sounds + buzz on mobile.
- Dialogue pass 2 + real phone: BUILT Nov 14 (skin46). Meet tones (Respect +2 trust, Haggle 5% off, Flex needs 35 rep, Bluff Talk 5+ 10% off), text haggle once a day, typing dots, callbacks (popped, owing bills, long gap, back already, hot), court in session scene (Yes your honor +4%, Speak up +8%/-6% + $250 contempt, Stay quiet), battery (texts -4, calls -3, replies -2, recharge at home with lights on, -30 a day without), No Service when dead/cut, missed calls, Decline = trust -2 + voicemail text, ring + buzz, text ping. Lock screen, Messages threads, reply choices and apps already existed.
## Plug actions move to the phone + Street business redo (Nov 14) - BUILT (skin51 + Street business on Block)
- The plug card buttons (Kick it, Ask for a front, Pitch him your stuff, Ask for something else, Slide on his opps, Rob him) become texts in that plug's Messages thread, sent as reply choices.
- The plug answers in his voice ("Woah, I ain't giving you no front"), then a small gray line from the game says why (trust 47/100, need 60; you still owe him; you're too new, under 10 days with him).
- Rob him: you can't just tap Rob. Text to set up a meet ("let me grab a QP"), pick the day and the spot, then the robbery happens at the meet (bring crew or a gun for better odds, the plug can bring backup, and if it fails the plug is now an enemy and puts word out).
- The plug card at the spot keeps only Buy/Sell plus the prices.
- Street business moves to the Block tab as its own clean card: corner cred and block rep bars on top, then the actions (Pass out your number, Post up, Cookout, Guard dog) as small buttons with cost and effect, with no repeat of info shown elsewhere.
- Rank ladder locks: BUILT Nov 14 (skin48). Runner orders (Dre/Moe/Tasha) none at Corner Boy, 1/4 unit Petty Dealer, 1/2 Middle Man, 1 Supplier, up to 2 Connect, up to 3 Kingpin. Mid plugs meet you at Petty Dealer (lvl 3), Big plugs at Middle Man (lvl 6). Nobody starts with a Big plug at any age. Ladder card on the Me tab (done/current/locked, NEW for 2 days), rank-up popup lists what unlocked.
- Runners are recruited: BUILT Nov 14 (skin49). No free Dre/Moe/Tasha (old saves cleared if never recruited). Put a friend on (close 40+) from Phone > Dealer orders > Your runners; 1 runner at Petty Dealer, +1 per rank (max 5); Cut off button. School/college Lunch after class: 70% meet a classmate (friend, close 30, tagged from school).
- Friends are contacts you text: BUILT Nov 14 (skin50). Friends show in Contacts and Messages with their face; Contacts card has one Text button; the thread has text options (Wanna kick it?, You need anything? $200, Put them on, About that thing, Join the gang?, We done) and they text back.
- Plugs by text: BUILT Nov 14 (skin51). Plug card at the meet is one slim line (face, level, trust, Text button). Thread options come from the old buttons (front, pitch, ask, opps, flirt, recruit, pay). Away from their block: they say pull up + open their spot; front no = gray reason (trust/owed). Rob = set up a buy by text, go next day, Rob button at plug card/meet; miss it = trust -5. Every known plug is a contact. Texts to answer section removed (answer in Messages). Street business only on the Block tab.
- Money draws attention: BUILT Nov 15 (skin53). Street money held (dirty cash + safe + stash house cash): $5k Block talking +1 heat/day, $15k Watched +2, $40k Detective +3, $100k Federal file +5 (plus 2 to beat the normal cool-down); clean money covering half takes 1 off. Popup the first time each tier hits, row on the Money tab. Sim: heat now 30-45 by day 35 instead of 0-6.
- Phone looks like a phone + text options everywhere: BUILT Nov 15 (skin54). Inside apps: small rounded iOS-style buttons (blue/green/red), no uppercase, plain section labels, long explainer rows fold into 'ⓘ How this works'. Threads: family (check on her/him, send $100, can't talk), crew/workers/runners (you good?, bonus $100 +5 loyalty, how's it moving / stay low), once a day each, they type back.
- Contacts + Maps apps: BUILT Nov 15 (skin55). Contacts: one A-Z list with faces, search bar, group chips (Plugs, Friends, Family, Crew, Runners, Customers, Connects), tap a name for a contact card (big face, Text, Call for plugs, Spot, info like trust/closeness/loyalty); old manage stuff folded under 'Manage people'. 'Turf & prices' app renamed Maps: city map with tappable blocks, your plugs pinned, patrols pinned if you own a scanner, turf and prices under it.
- Phone full screen on mobile + apps unlock as you grow: BUILT Nov 15 (skin56, skin57). On phones under 700px wide the Phone tab hides the top stats so the phone fills the screen. Apps: Side hustles + Social day 2, Licks day 3, Crew/Burners at Petty Dealer (Crew also if you have crew), Trap house + Backer at Middle Man (Trap also if you own one); NEW tag 2 days, text when it unlocks, '🔒 N more apps unlock as you grow' on the home screen; tapping a locked app says when it unlocks.
- Cleanup: Nov 15. Speed checked (load 0.7s, a screen redraw 2-10ms, a new day 7ms, save 10KB, nothing slow). Removed dead runner code in skin48 that skin49 replaced. Wrote dev/code-map.md: every skin, what it wraps and adds, and the functions wrapped by 4+ skins (devPanel 17, render 15, openPlace 7, modal 6, paneBlock 5). Full fold of all skins into the main code left for its own session if bugs start showing.
- Travel asks first: BUILT Nov 15 (skin58). Tapping Go / a block / a place on another block opens 'Go to X?' with Drive ($5, 3 energy, 16+ car), Ride ($25, 18+), Bus (3 energy with pass, $30 pass) or Walk (takes the day; teen free move), plus Stay here. Mis-taps never cost the day.
- OG post rule: rewrite og-post.md fresh each time with only what is new since the last post, new header each time. See dev/og-rules.md.
- Licks on the map + burners at the mall + phone Maps look-only: BUILT Nov 15 (skin59). Red pins on the Move map (store Southpark, pharmacy, car 16+, tipped house/strap on a random block); tap pin -> card -> go there first (travel chooser) -> Do it. Licks and Burners phone apps removed; lick list in panes points to the map (loot + heists kept). Burner $40 at the mall (evidence wipe + spare) + Swap to a burner; corner store no longer sells it. Mall: big glasses/jewelry pictures removed from the list, picture pops up after you buy. Phone Maps: tapping a block only offers a $25 ride (18+). Fix: Real estate office 'move' was blocked even when you were there (tester bug).
- Big pictures sweep: Nov 15 (skin60). Scanned every tab, phone app, thread and place for pictures over 120px. Fixed: Javi and Mateo text cards showed the whole 2x2 collage (now a small round face cut from it), wide pictures inside the car lot, pawn shop and hospital pages are now thin 84px strips. Place background scenes left alone (they sit behind the page).
- Trap house moved to the map: BUILT Nov 15 (skin61). Run it in person on one of your blocks: Block tab row 'Run it' or the 🧺 pin on the Move map (away = go there first). Opening traps, hiring, stock, upgrades, firing all there; page refreshes after each action. Trap house phone app removed. Workers text what they're holding; text them 'Bring me the money' to collect. Burner phones moved back to the corner store (Chris: gas station), mall keeps the small-picture fix.
- Dedupe + manager: BUILT Nov 15 (skin62). Crew, Family (and Orders) phone apps removed; Your crew, Family, Your people and Your runners now show in Your Circle (router + NEED). Crew/family stay as contacts you text. Make manager button always shows; when blocked it says why (needs 10 work days X/10, needs a stash house, 2 managers max, 16+). Trap page shows the last thing that happened.
- Stay in place after actions: BUILT Nov 15 (skin63). A redraw keeps the page scroll, phone app scroll and popup scroll when you're still on the same screen; switching tabs or apps still starts at the top.
- Nov 15 tweaks (skin59/61/64): removed my extra 🧺 trap pins (map already has trap houses) and the store/pharmacy lick pins (you rob them inside the place); lick pins are now cars + tipped houses/straps. Added ⏩ Skip time next to Next day / Lay low / Nap: popup with Lay low for a week, Skip to your birthday, Skip to the next event (they were folded inside a closed Time section on the Move tab).

## Connect says no → talk or go to them (Chris, Nov 15) — BUILT Nov 20 (skin78): laying-low connect shows Talk your way in (Talk + trust odds), Talk + 10% extra (better odds, next order +10%), Fly out ($500+, takes the day, best odds, trust +8); miss = trust −5, one try a day; dev button. LEFT: bring-it-back-yourself routes (stash car, mules, freight) and checkpoints.
- When a connect refuses a deal, don't dead-end. Two options:
  1. Talk your way in: a short talk mini game (Talk skill, trust, rep, cash shown). Win = deal at normal or slightly worse price; lose = trust drop + cooldown. Offer sweeteners: pay upfront, buy bigger, put a soldier up as collateral.
  2. Go to them in person: travel to their city (flight/drive, costs time + money). They respect you showing up = better odds and price. But nothing ships for you: you have to bring it back yourself.
- Bringing it back (pick one, each with risk/cost): drive it in a stash car (hidden compartment upgrade, checkpoint chance; Car ring can build stash cars), mules (cheap, can flip/snitch/get caught), mail/freight (slow, seizure chance), your Right Hand Man drives it (see Crew rings: Right Hand powers), fly with it (fast, highest bust risk).
- Bust = lose the load + heat/court; success = cheapest product in the game.
- Clean vs dirty cash, dev menu (force refusal, set trust), tutorial line, keyboard on the talk game.
- Add-ons (Nov 15): a ring at Kingpin rank can open your own connect line (no talk needed). Muscle can escort the load home (lower robbery risk on the road). Watch network checks the route for checkpoints first.

## Polish pack (from outside spec, Nov 15) — BUILT Nov 20 (skin75)
- BUILT: block prices drop up to 50% when oversold (recover ~45%/day), extra heat when a block is badly oversold, ▼ trend on the Block card ("Js got $X" was already there); shortcut chips at the top (crew holding cash → Collect, runner order → Open, rings made today → Crew Ops, high heat → Lay low, oversold → Move), ✕ hides for the day; floating +$/−$, shake + red edge on heat spikes, buttons press in, respects reduced motion; sounds: text ping, deal thud, heat pulse, car ring engine, spend blip (same Sound switch); street event buttons show exact results; dev buttons; tutorial page.
- LEFT: 3-tap audit; exact results on the other popup events (family, pop-ups); sounds per other rings.
- Block prices drop when you oversell: each sale on a block lowers its price a little (cap about -50%), and it recovers over a few days. Pushes you to move around the map. Show a ▲/▼ trend on the block, plus "Js here have about $X left today" (moved here from Opus extras). Same build: heat per sale grows with volume on one block (balance run showed heat under 12 while serving hundreds).
- Notification stack at the top: one tap jumps to the thing or fixes it inline ("Dre holding $400 → [Collect]", "Mya says pull up → [Go]"). Pulls from The Gang chat + plug texts (no new messages, just shortcuts).
- Juice: floating gold "+$" (bills flying into the cash number) when paid, red "-$" when spending, buttons press in on tap, screen shake + red edge on heat spikes or failed mini games.
- Sounds made in code (no files): cash chime, text ping, deal thud, low pulse on high heat. One mute switch in the menu.
- 3-tap rule: any main action (buy, sell, collect, assign crew, answer an event) takes 3 taps or fewer. Audit screens that break it.
- Event buttons show exact results, e.g. "Pay bribe: -$1,200 dirty · -40 heat".
- Clean vs dirty cash, dev menu toggles (mute, reset block prices), tutorial lines, tests.
- Add-ons (Nov 15): oversold blocks hurt corner cred a little (Reputation by block). Notification stack also shows ring results ("Car ring: 2 cars on the lot"). Sounds per ring (engine for car ring, phone ring for scams). Event results show crew effects too ("Dre loyalty +2").

## Roadmap order (Nov 15) — do areas in this order so new stuff plugs into working stuff
1. Clarity (always know what to do next) · 2. Core loop (buy/sell/move) · 3. Feel (juice, animations) · 4. Middle game (crew runs itself = Crew rings) · 5. Late game (money sinks, goals, endings) · 6. Balance pass (sim day 1-200) · 7. New chapters (grow op, dispensary) last.
## Crew cleanup — BUILT Nov 15 (skin68): short crew cards, tap name for actions, Make manager on the worker card, Collect all, Restock all, keep-stocked auto refill
- Left: auto-run switch per worker. Now covered by Crew rings (Block Captain + Stash Leader keep traps running).
## Crew group chat — BUILT Nov 15 (skin68): The Gang thread, crew posts, Bring the money / Re-up / Lay low / Good work.
## Animations (no new art) — BUILT Nov 20 (skin76)
- BUILT: popups slide in like a comic page; square 2x2 pictures reveal one panel at a time; your face rides across the top bar when you travel (from → to); cop lights sweep on every siren; hot blocks glow red on the Move board; small faces bob in texts and meets; reduced-motion respected; dev buttons.
- LEFT: (night tint now done by the clock), ring icons moving on the map, walk-in scenes (need art).
- Map travel: your face pin rides the streets to the next block (car / walking / bus, matches how you chose to go).
- Places slide open like a comic page.
- 2x2 event art reveals one panel at a time.
- Faces bob / lean in when talking in scenes.
- Cop lights sweep the screen on raids and chases.
- Map by time of day (darker at night, lights brighter; follows whichever time system gets picked); red glow on hot blocks; pulsing dots on the map where a notification-stack item waits.
- Later (needs art): walk-in scene strips, characters walking (needs consistent poses, hit or miss with Gemini).
- Add-ons (Nov 15): crew ring icons move on the map when they work (car pin drives to the chop shop, robbery crew pin to the house), cash bag animation when Collect all fires, comic panel reveal for ring busts and big scores.

## Life paths — every path needs a start, middle, end goal and crossovers — PART BUILT Nov 20 (skin81)
- ALREADY THERE (checked): open mics + rap ladder, features, labels, tour, merch; licks + pawn + heists; jobs; college + student loans; girlfriend, kids; endings.
- BUILT: job promotions every 4 weeks with heat <50 (Shift lead, Assistant manager, Manager; +20% per level paid clean), fired at heat 80+ (20% a week), legit job cools ring heat; college majors (Business +10% business pay, Music +3% fans a week, Nursing unlocks Nurse $1,500/week, Criminal justice heat −1 a day) shown on the Me tab under Your path; rap mixtape every 4 new songs ($1,500, fans +15%, hype +20) on the Studio tab, platinum plaque at 50k fans (rep +10); jack-boy rep at 15 licks (plug buys +5%); partner texts worried at heat 60+ and gets closer when you keep a legit job. Dev buttons.
- LEFT: snatching as a first robbery step, partner running a business, kids needing money, ending check for go legit / legend / die young.
- Rap: recording, diss, shows, signing, tour, merch and own label ALREADY exist. Missing: early steps (open mics, mixtape), features with other artists, beef/heat killing a deal, a platinum goal. Posting songs and going viral lives under Social media (one home).
- Robbery: licks, loot + pawn fencing, crew heists, Last Big Deal ALREADY exist; the crew side is the Robbery ring (Crew rings). Missing: snatching as the first step, jack-boy rep (plugs scared, prices/fronts change).
- Work: promotions, raises, a boss who notices; good shifts = raise, missed = fired. Legit job = cover (less cop attention, nicer apartment). End: manager or your own small business.
- College: majors unlock careers (business = better fronts, music = rap skill, nursing = steady pay), student loans, campus hustle temptation, graduation day.
- Relationships/family (thinnest now): dating, main partner, kids, family needing money, someone at home who worries when heat is high. Reason to go straight or keep going.
- Endings: score, ending epilogue, Hall of the block, Dynasty ALREADY exist. Check they cover go legit / legend / die young; switching paths always possible.
- Add-ons (Nov 15): each path has its own crew tie: rap (your crew becomes your entourage, Muscle as security at shows), work (a legit job lowers ring heat a little as cover), college (business major = better Business Manager, criminal justice = lawyer discount), relationships (partner can run a business or be a weak point if the opps find out). Endings count your rings (Kingpin ending needs 4+ rings running).

## Social media tied to your whole life — BUILT Nov 20 (skin80)
- BUILT: page grows daily toward a target from rep (x5), owned blocks (150 each), running rings (200 each), a real car (100), rap fans; "free me" bump while locked up; drops 2%/day if 1.5x bigger than your life (not with fake followers); followers raise Js money up to +15%; 20k+ page = +1 heat a day unless legit job, plus a "we're watching" text. Dev buttons. LEFT: post big ring scores, online beef → street beef, scam ring fake followers.
- Followers come from everything: street rep (~5 per rep point, 200 rep ≈ 1,000), rap drops/shows/features, flexing (car, chain, apartment posts), big moments (beat a case, big heist, beef, winning a game), jail ("free me" bump but can't post).
- Followers do things: more rap streams and show pay, customers find you (sell faster), easier recruiting, but cops and jack boys watch big pages. A known crew (Crew rings) raises followers too.
- Followers can drop: snitch rumors, losing a beef, going quiet, a flop.
- Rap tie-in: drop a song then post it, content between drops (studio clip, snippet tease), viral chance, online beef/diss that can turn into real street beef, flexing stash/guns/cash on your page raises heat, fan comments show if a song hit or flopped.
- Add-ons (Nov 15): posting a big score from a ring gives followers but raises heat; scam ring can buy fake followers (risky, they drop later); Watch network catches opps watching your page; followers raise recruiting quality for rings.

## Realtor houses: pick what each house is for — BUILT Nov 20 (skin79)
- BUILT: each house you own (Real estate office → What each house is for): Rent (weekly rent), Live (no rent, less stress, stash space; one home), Stash (extra stash space by size), Ring HQ (pick a running ring, ↻ cycles: +15% money, 35% of busts avoided). Size: duplex small < row house medium < apartment building big. $500 to switch. Selling a house you live in moves you back. Dev button. LEFT: trap use (traps stay block-based), neighborhood heat by location, raids/robbery on houses.
- Houses bought at the Real estate office get a use you choose: Personal home, Stash house, or Trap house. Can switch later (takes a day, costs a little to set up).
- Location matters: hood blocks = cheap, more foot traffic (trap sells more) but more heat; nice areas = pricey, low heat, quiet (good home or stash), bad for traps (neighbors call cops).
- Size matters: small house / apartment / big house = stash space, how many workers fit in a trap, and how much the home helps stress.
- Home: lowers stress, family/partner can live there, flex for followers.
- Stash house: big storage, cops need a warrant (raid chance low unless someone snitches), lets you make managers. Any house can also be a ring HQ (Crew rings).
- Trap house: workers sell there; more space = more workers and more product; heat builds on that block.
- My add-ons: reuse the existing safe / guard dog / trap upgrades per house (don't make new ones), a "lay low" option to hide product at a quiet house during high heat, houses can get raided/robbed/burned in beef, and a house on a block you don't own pays a cut to whoever runs it. Renting out houses ALREADY exists (v205).
- One home for this: houses live in the Real estate office + Block tab, no repeat lists. Clean cash to buy legit, dirty cash = cash buyer with more attention. Dev menu: give a house, tutorial line, tests.
- Add-ons (Nov 15): a 4th use: Ring HQ (scam call center, car garage with a lift, robbery safe house). House size = how many ring members fit. Location = which rings work best (garage in an industrial area for cars, quiet suburb for scams).

## Crew rings: every role and skill becomes its own operation (Chris, Nov 15) — BUILT Nov 20 (skin74)
- BUILT: Crew Ops screen (Block + Circle tab), 5 rings (Car, Robbery, Scam, Muscle, Watch) + Trap ring links to Run the operation; 1-4 members, best fit leads, equipment + 3 upgrades each, daily run, The Gang reports, 20% wages, skims <30 loyalty, snitch <20, busts lock a member up 3-6 days, scam fed file, rank gates; crew on a ring cannot take one-off jobs. Roles: Right Hand (rings run while you are locked up, +10%), Enforcer (Muscle +25%, ring loyalty), Stash Leader (daily restock to keep-stocked levels), Block Captain (daily Collect all), NEW Business Manager (daily wash at 8%). Dev: 5 crew + Supplier + $60k, Run rings now.
- LEFT: Right Hand picking up connect loads / standing in at meets; ring HQ bonus from Realtor houses; ring icons on the map.
Big idea: your crew isn't just strength and 2-day routes. Each skill (Trapper, Robber, Scammer, Shooter, Lookout, Driver) can run a RING: a standing job you set once, buy equipment for, upgrade, and that feeds the rest of the game. Each rank role (Right Hand, Enforcer, Stash Leader, Block Captain, Business Manager) gets real powers. You manage it all from one Crew Ops screen (next to Run the operation, same style: one row per ring, tap for details, Collect all).

How a ring works (same for all):
- Assign members by skill (good fit = more money, bad fit = mistakes). A ring needs a leader (best skill) + 1-3 members.
- Set it and forget it: it runs every day, results come by text (The Gang chat).
- Equipment you buy (dirty cash) and 3 upgrade levels (clean or dirty, says which). Upgrades raise pay, lower bust odds, unlock new jobs.
- Risk scales with size: heat, busts (member picked up → court/bail for them), skims under 30 loyalty, snitch under 20.
- Rings need a place: a house or business you own (ties to Realtor houses: choose a house as "ring HQ").

The rings:
- 🧠 Scam ring (Scammers): equipment = laptops, burner phones, card printer/encoder, mail drops. Jobs: phone scams, fake checks, fake online stores, romance scams. Upgrades: call center house, better scripts (Talk skill), clean-up guy who launders the take. Feeds: clean money via fronts, Forger contact discount. Risk: federal file faster (ties to Money draws attention tiers).
- 🔫 Robbery ring (Robbers + Lookout): equipment = masks, scanners, lockpick sets, bump keys, gloves, a "work car". Jobs: house licks, store licks, jewelry, cargo. Upgrades: tip network (more house/strap tips on the map), fence deal with the pawn shop (better loot price), case-it crew (better odds). Feeds: loot into your stash/pawn, tips into the lick pins on the Move map, heists crew (built). Covers the tester idea "send soldiers on licks".
- 🚗 Car ring (Drivers + Robbers): drivers steal cars on their own every day, cars go straight to YOUR chop shop lot (built Nov 15) or to Unc's if you don't own one. Equipment = key programmer, tow truck, plate press. Upgrades: respray booth (flip pays more), export container (big money, big risk), street racing team (Driver skill, race wins). Feeds: chop shop strip/flip, getaway cars for heists, stash cars with hidden compartments for connect runs.
- 💊 Trap ring (Trappers): this is Run the operation (built) + managers. Upgrade: Block Captain auto-hires/fires workers and keeps traps stocked from the stash house.
- 🛡️ Muscle (Shooters + Enforcer): equipment = guns, vests, cars. Jobs: guard traps (fewer robberies/raids lost), collect debts (ties to Debtors), protection money from businesses on your blocks, answer beef automatically. Upgrades: armory (stash guns), safe houses.
- 👀 Watch network (Lookouts): equipment = burners, cameras, scanner. Jobs: watch blocks for cops and opps. Upgrades: more blocks watched, earlier raid warnings, scanner texts (ties to Police scanner + Opus "scanner texts" idea), spot undercover Js (ties to Undercover Js idea).

Rank roles get real powers:
- Right Hand Man: moves REAL product (your stash ↔ trap houses ↔ stash houses), picks up connect loads so you don't travel (ties to Connect says no: he can bring it back), runs things while you're locked up or out of town, can stand in for you at meets. Skim risk under 40 loyalty, loses the load if caught.
- Enforcer: leads Muscle, handles beef and collections, keeps crew loyalty from dropping.
- Stash Leader: runs the stash house(s), auto-moves product to where it's needed, cuts raid losses, makes managers possible.
- Block Captain: runs a block: workers, traps, corner cred, taking new blocks.
- Business Manager (NEW role): auto-runs your businesses (barber, car wash, laundromat, club, chop shop, dispensary): restocks, pays bills, handles business events, launders a set amount a day at a lower fee. Business skill = more pay, low loyalty = he steals. Ties to Business upgrades idea (each upgrade level unlocks more for the manager).

How it all connects (examples):
- Drivers steal cars → chop shop lot → strip/flip → parts and cash; respray upgrade → better flips; stash car → Right Hand drives a connect load home.
- Robbers hit houses → loot → pawn fence deal → dirty cash → Business Manager washes it through the car wash.
- Scam ring makes money → federal attention climbs → Lookouts + lawyer + Enforcer matter more.
- Muscle guards traps → fewer robberies; losing a beef can hit any ring's HQ (house burned/raided, ties to Realtor houses).
- Followers (Social media idea) go up when your crew is known; cops and jack boys watch bigger crews.
- Rank ladder gates rings: Scam/Watch at Petty Dealer, Robbery/Car at Middle Man, Muscle at Supplier, multiple rings of one kind at Connect/Kingpin.
- Crew jobs by rank (built) stay as one-off jobs; rings are the standing version.

Build order if Chris says build: 1) Crew Ops screen + ring basics (assign, equipment, daily result, text) 2) Car ring (chop shop is ready) 3) Robbery ring 4) Scam ring 5) Right Hand / Stash Leader real product moves 6) Business Manager 7) Muscle + Watch. Each: dev menu buttons, tutorial lines, clean vs dirty cash checks, quick test.

## Spotlight walkthrough tutorial (Chris, Nov 15) — BUILT Nov 20 (skin73)
- Real walkthrough: screen grays out, one button lights up with a glow + short bubble ("Tap here to text your plug"), game moves on only when you tap it.
- First loop, 12-15 steps (~2 min): stats (cash, dirty vs clean, heat) → Phone → text a plug → multi-buy → Move map → go to a block → serve the Js → Next day → collect → Block tab → Skip time.
- When you start a character: a choice card "Play the tutorial" / "Skip tutorial (I know the game)". Also Skip + Back on every step, Enter = next, Esc = skip. Replay from the menu.
- Short 3-step spotlights the first time you unlock crew, trap house, heists, Run the operation, Crew rings.
- Bubble moves so it never covers the button; works on phone and laptop.
- BUILT: Play/Skip card on every new character (replaces the 80-page book popping up), 15-step walkthrough (money, heat, energy, Move, Show plug spots, text, meet, buy, done dealing, Block, sell, next day or head home, Phone, More), only the lit button works, Back/Skip/Next, Enter/Esc, popups pause it, folded sections get opened first, Replay tutorial in the main menu, dev buttons, 1-step spotlights when Heists/Studio/Sports first open. Old first-day guide turned off for new characters.
- BUILT Nov 20 (skin83): How to play is now a topic list grouped by area (Start here, Money, Plugs, Crew, Licks, Heat, Phone, Places, Rap), tap a topic, ← Topics goes back; nothing deleted.
- LEFT: spotlights for crew/trap/Run the operation unlocks.
- Replaces the 80-page text tutorial as the main way to learn: old book becomes ~10 short topics (Money, Plugs, Selling, Heat, Crew, Places, Phone, School, Rap, Licks); details stay in each screen's "ⓘ How this works". Old first-day guide (skin40) folds into this (no duplicate).

## Code cleanup (Nov 15) — PART BUILT Nov 20 (~1-2 hrs, its own session, Sonnet paused)
- Today: main file + ~68 skins that wrap old functions (render wrapped 15+ times, devPanel 17, openPlace 7). Works, but bugs hide (one layer undoes another: the move-in and silent Mexico load bugs were this kind) and dead code piles up.
- Do: fold each skin into the main code so every feature lives in one place; delete dead/replaced code (old menus, removed apps, duplicate buttons); group by area (money, plugs, crew, phone, places, school, rap, licks); update dev/code-map.md.
- Safety: full test suite + random-click crash test after each area; old saves must still load; no gameplay changes.
- Best time: before Crew rings, so new systems go in clean. Nobody else pushes during it.
- BUILT Nov 20: 41 style blocks merged into one (game-css); 11 dead functions removed (old shootout, old hack game, unused panes); dev/ tidied (tests in dev/tests, feature copies in dev/skins); deploy.sh picks up new features on its own; code map rebuilds itself on every deploy, grouped by area. Crash test: 0 errors.
- STILL OPEN: fully folding the features into the main code. They are tightly linked (later ones reuse earlier ones), so do it one area at a time later, not in one go.
- BUILT Nov 19 (skin71): Heists tab lists today's licks with Go there / Open (ricky's bug: tips came but nothing in Heists).
- BUILT Nov 19 (skin72): runner orders always show Fill it / Price is up / Not today in the text thread, even when the runner is also a friend (ricky's bug).
- Nov 20 (skin84): Snatching built: 14+, any block but home, once per block a day, 6 energy, heat +3, community -2, 62% base (street skill up, heat/attention down), $40-180 dirty + 40% a phone (pockets), miss = foot chase, first clean snatch opens the Heists tab, counts as a lick. Block tab before robbery opens, Heists tab Licks today after. Dev reset button, tutorial page.
- Nov 20 (skin85): Block rep follows real rep (moves 25%/day toward 10 + rep x 0.4, Block tab says so); rap and page tied (followers stream songs: fans +fol/2500 a day x hype, new fans follow the page 30%, tours give followers); big ring days and big licks ($5k+) auto-post (followers + heat 2); online beef event at 5k+ followers (clap back / diss track / let it go). Dev buttons.
- Nov 20 (skin86): licks can find Percs (25%) or a pistol (12%); lick contracts by text every few days (house pinned, bonus $300-800 same day); pawn buyback for your own jewelry (50% now, 60% to buy back in 7 days); Memory tiles + Rotating locks on 40% of safes (keyboard, tutorial card). Dev buttons.
- Nov 20 (skin87): Right Hand halves shipment seizure + texts when loads land; ring voices in The Gang (car/robbery 'last night', scam by day, past busts, best days); ring icons + 🚓 patrols (scanner) + $-$$$ Js money on Move board tiles; Ring HQ raid at heat 70+ (4%/day, ring paused); partner 60+ closeness = businesses +10%, threatened in hot beef (protect her $500 or keep her home); kids ask for money (exact results on buttons); scam ring phone sound; first-time spotlights for Run the operation and Crew Ops. Dev buttons.
- Nov 20 (skin88): shipments: hidden compartment (fly mode), Muscle ring, Watch network each cut seizure 30% (Right Hand already halves); Kingpin = connects never lay low; houses can be Trap (daily dirty sales by size, +1 worker slot, heat, raid at 60+), neighborhoods shown (Eastside hood / Westgate / Downtown quiet) with heat; Legend ending (platinum or sports fame 80+), 4+ rings + $300k = Kingpin road, ending story counts rings.
- Nov 20: Chris said no to itch.io. Do not suggest it again.
- Nov 20 (skin89): ring branches in other cities (Crew Ops ring page → Branches, $5,000, Supplier rank, free crew member, pays by city size, 6%/day member locked up out there, close any time); Quick re-up row on Block tab (90+ trust drop-off cart = 3 taps, 40+ pull up, else text + go). 3-tap audit: sell 3, collect 1 (chip), assign crew 3, events 1, buy now 3 with Quick re-up.
- Nov 20 (skin90): every choice popup (2-5 buttons with direct handlers) labels its buttons with real results: each button is tried 8 times quietly on the real state, changes recorded (cash, heat, rep, stress, health, community, relationship, trust, energy, takes the day), state restored in place (same objects), 'maybe' / 'to' for random results. Day buttons (Next day, Lay low, Nap) and menus skipped.
- Nov 20 audit (prison/jail, energy, school, businesses, relationships): jail = prison mode hides all new buttons (OK); 63 actions checked, none pay without energy or the day (OK); fixed: Pro Pad + steal from the car lot were open at 15 (now 16+), branches now 18+, teen jobs top out at Shift lead, mixtape costs 10 energy, partner threat text uses the right he/she, losing your job when locked up. Businesses: no teen buys found.
- Nov 24 fold, phone: one chooser (skin91, hooked into the thread builder) picks every thread's reply buttons; removed the patch-after-redraw parts from skins 50, 51, 54, 70 and deleted skin72. Same priority as before. Tests: 7 thread types, phone 17/17, runners 14/14, crew 14/14, old saves, crash test clean.
- Nov 24 fold, plugs: meet screen built slim from the start (skin51 l51slim used by skin31 builder, render patch removed); plug price modifiers in one place (skin77: family -5%, jack-boy +5%; skin81 wrapper removed). Synced stale tools copies of skin31/66.
- Nov 24 fold, crew: The Gang chat buttons come from the phone builder (skin91); Run the operation, Workers and Crew Ops rows are built with the Block/Circle tabs (paneBlock/paneBeef) instead of patched in after render; clicks delegated. Crew card collapse unchanged.
- Nov 24 fold, licks: undercover J, 3D printer, snatching, lick contract and Quick re-up rows are built with the Block/Heists tabs (paneBlock/paneRob) instead of patched in after render. Duplicate removed: Move tab had Lay low twice (quick button + its own row); row removed, quick bar always shows Lay low with the explanation on hover.
- Nov 24 fold, money: block price trend line built into the block name card (main code + l75trend), follows-your-rep line built into the Block reputation row (main code w4Spots); both render patches removed. Duplicate check: no tab or phone app repeats cash.
- Nov 24 fold, places: removed apps live in one GONE list in skin57 (burners, licks, trap, crew, family, orders); the 3 extra l57open wrappers + render icon deletions in skins 59/61/62 removed; skin61 dead if(false) block removed; 'Bring me the money' for any worker comes from the phone builder. FOLD DONE: phone, plugs, crew, licks, money, places. Render patches removed today: 14.
- Nov 24 UI set (v216): plug meet is a text chat (face header, bubbles, menu as his message, tone replies, one Done; skin31 drawMeet rebuilt); Street business folds into one row on Block (stays open/closed); red count on Phone tab = people waiting; day recap card after Next day (dirty/clean, heat, rep, top 3 things, tomorrow tip, can turn off); Break down in Stash (bag 1 lb at a time, 1 hr + 10 energy, grams +15% / eighths +10% / ounces +5% on J sales, bonus is dirty cash); Retire moved into Menu; extra '· Day' label removed; top line fits; buttons 44px; ride bar hidden during meets. skin92.
- Nov 24 UI set 2: main menu fits one screen (Continue, New story/sandbox/life, Daily/Load/How to play/Replay, thin Discord line, small settings row, Retire as red link; language + replay buttons built into the menu, 2 old wrappers removed); How to play opens the topic list; tap your face = profile card tiles (fit, jewelry, ride, gun, home, drip, stash); Stash has Active/Storage/On the way tabs + Smart Buy switch. Also fixed: place background art invisible (skin76 reveal skipped for scene art), Menu retire glitch.
- Nov 25 fix: Messages app crashed ('t.n.toLowerCase') when a message had no sender; thread builder now skips nameless messages and never makes a thread with no name. Test t_ph_noname.
- Nov 25 bug sweep: day recap no longer pops during Skip time (it was cutting week skips short); Break down only at your place and not locked up; phone red count hidden when you have no phone (jail); texts with no sender are dropped at phoneMsg; profile gun tile says too young under 18. Fixed stale tests t_drive (GO button) and t_tie (new chat header). New t_deep: random lives, opens every tab, phone app and thread.
- Nov 25: Custom group chats (Messages > pencil > New group chat, 2-6 people, link-up / stay low / $100 / what's good, delete), friends pinned in Messages, dev menu 'Make a test group chat', how-to-play entry. Fix: friend texting swallowed by plug handler.
- Nov 25: Group chat fixes: blocked when phone dead/cut off/guardian has it/jail; cut friends leave groups; members banter with each other; planned link-up gives +3 close when you actually kick it with them; plugs in groups cost -2 trust (once a day per group).
- Nov 25: The Gang (crew chat) folded into group chat system: pinned in Messages once you have workers, locked when phone is dead/cut off/jail, history survives inbox trimming, worker names styled like other groups.
- Nov 26: Rides app header showed 'Energy undefined' before first energy spend; now shows real energy. Phone app sweep (14 apps) found no JS errors.
- Nov 26: v217 bump (no new art): group chats, friends pinned, The Gang integrated, phone rules, Rides energy fix. OG post sent.
- Nov 26: People & events: shared event helper (EV93: once-only, cooldowns, history, save-safe queue), worker personalities (Loyal/Ambitious/Wild card) + reliability + experience that grows Hustle, 5 worker events (raise, overlooked, buyer, more responsibility, wild day), relationship memory flags (MEM93), friend debts from group chat (pay back within a week), weekly recap people line, dev menu 'People and events (new)', how-to-play 'Your people'. Known: fuzz showed 1 stuck 'Stick up the register' popup (not from this change).
- Nov 26: Event helper (window.EV: queue/resolve/tick, exactly-once, cooldowns, expiry) + worker personalities (loyal/ambitious/unpredictable, reliability, loyalty, experience=sales) + 5 worker events (raise, overlooked, recommend, day off, promotion). Dev menu 'Worker events (new)', how-to-play entry, dev/tests/t_events94.py (35 checks). Not yet bumped.
- Nov 26: Removed duplicate event helper (ev94js) that overlapped the EV93/MEM93 system (wk94js). Kept wk94js. Added dev/tests/t_wk94.py (15 checks). Defensive filter ignores old queue entries without a kind.
- Nov 26 #1 Ledger (lg95): every money change is booked at click/overnight boundaries as income, spending or transfer (wallet/safe/stash house/crypto/laundering swaps). Transfers and crypto gains never count as income (crypto gain = trading). Exact posts via L95.post (J sales). Money history at top of Expenses tab (7-day in/out/net by source, transfers, Recent list); day recap + weekly review show income/spent/moved line. Old saves get S.lg95 on load; loading is never booked. Caps 250 entries / 60 days. Test t_lg95 (13 checks).
- Nov 26 #2 Business performance (bp96): demand, rep, capacity (old upgrade level), quality, marketing, manager, reserve per business, all capped. Sales = demand capped by capacity; daily costs (upkeep, manager, ads, quality) come out first; net shown on each business. Reinvest menu replaces Upgrade: expand (reuses bizup), quality, ads, manager, save up (reserve = transfer, covers bad days), take out; every choice shows profit before/after in words, then a confirm. Ledger books business sales and costs (clean). Test t_bp96 (15).
- Nov 26 #3 Day engine (dy98): one nextDay wrapper rolls up to 5 beats a day (personal, block, money, problem, relationship), ~2-3 typical, some lucky, cooldowns via EV93, one-time beats via EV93.once, people memory via MEM93 (lend/refuse/payback/stiffed). Beats change real numbers (cash, energy, stress, heat, rep, business demand, plug stock, block values via N97 when present) and show in a Today card on the Block tab; choices inline (flat tire, phone, friend loan). Problem beat can open an existing street event (streetEvent) only when no popup is up. No beats during skip time or jail. Ledger posts each beat (loans = transfers). Test t_dy98 (14).
- Nov 26 #4 Neighborhoods (nb97): every block has Busy, Wealth, Rivals, Cops (0-100) + shop count, shown under the block name with 3-day arrows. Values drift back to each block's normal (8%/day + small noise), so skipping never punishes; heat from heavy cops only on live days. Shops open where wealth is high and close where it drops; rival fights pull cops in. Real effects: J prices x0.85-1.15 by block, business sales by home-block wealth (bp96 hook), beats bump values. Ticks from the day-engine wrapper (no new nextDay wrapper). Test t_nb97 (12).
- Nov 26 #5 Music loop (mc99): Save for later puts a recorded song in the vault; promo from street team (street rep), social push (followers), radio pitch (70% hit); release from vault gets up to +80% fans + a week of extra streams, then promo mostly resets; shared rapDrop() is the one place songs go out (Drop now uses it too). Book club/theater/arena with deposit and lead days; show day runs from the day-engine tick, pays by turnout minus venue and label cut, deposit back, missed show loses it, beef can crash it. Fans never multiply non-music income (tested vs business + J prices). Ledger tags music. Test t_mc99 (18).
- Nov 26 v218 bump: ledger, business performance, day engine, neighborhoods, music loop (+ Sonnet's worker personalities since v217).
- Nov 26 #6 Case file (cf100): evidence 0-100 from same-block selling streaks, big dirty cash, heat 60+, low-loyalty Js (+2) and undercover buys (+6); shrinks with lawyer (-1.5/day), lay low (-3), no sales, natural decay; sources fade 5%/day. Stages: asking around 30, open investigation 60 (a little heat), warrant 85. Home raids now only fire at 85+ (35%/check), then case drops to 40; HQ raids need 60+. Case row on Block tab from 30 with a detail popup. Ticks from day-engine wrapper. Test t_cf100 (16).
- Nov 26 #7 Books must add up (bk101): each owned business can believably wash sales x (1.5 + rep x 2.5) a day (shown as 'Looks normal up to $X today' on its wash row). Washing past it adds books suspicion (and a little case evidence); suspicion fades 4/day; at 70 the existing IRS audit is scheduled 2-4 days out and suspicion drops to 40. Ticks from day-engine wrapper. Test t_bk101 (11).
- Nov 26 #8 Rivals react (rv102): each live crew (40%/day) pushes Rivals +1-3 into a block it doesn't own, leaning to blocks where you're weak (owned, home, trap, soldiers lower it). Home block 60+ poaches low-loyalty Js. Block tab row at 60+: undercut 3 days (J -10%, rivals -6/day), send soldiers (-20, beef +15, 25% soldier hurt), pay off (1000+str*100, -12, beef -20); each shows result first. Owned block at 85+ for 3 live days flips after a warning; never during skip. Ticks from day-engine wrapper. Test t_rv102 (13).
- Nov 26 #9 Managers run it (mg103): assign workers as street lieutenant (collects worker cash, re-ups one product from the cheapest plug with trust 30+ when under a set amount, 8% delivery), business manager (ads when demand <45, expands when busy with clean cash to spare, keeps a reserve, rep grows), accountant (washes through each business up to its safe limit and daily cap). Traits: personality (Loyal/Ambitious/Wild from wk94) + job trait (Careful, Hustler, Smooth talker, Book smart, Flashy) assigned automatically for old workers; levels 1-5 by days on the job. Cuts 5%/5%/2%, loyal x0.7, ambitious x1.2; ambitious with loyalty <5 can skim. Daily report in Today. Managers section on top of the Crew/traps pane. Test t_mg103 (18).
- Nov 26 #10 Worker ambition (am104): daily loyalty from pay vs fair (40+hustle*25+50+level*20) and uncollected cash; underpaid ambitious drop fastest. Loyalty <4 skims held cash; <=1 can quit keeping what they hold; ambitious <=2 with 18+ sales can walk off and start a real rival crew (CREWS + S.crews, restored on reload, raises rivals on their block). Loyal 9+ vets on a trap with 18+ sales run the block (rivals -1.5/day). Mood + fair pay on each worker row. No quits/skims during skip. Test t_am104 (10).
- Nov 26 #11 Supply ripples (sp105): rumor (2 days to stock up) then one product dries up city-wide 5-9 days: plug buy x1.25-1.5 (sell to plug +60% of that), J price x1.15, 25%/day Js switch to a product you hold, trap workers selling it skip ~40% of days. Starts 3%/day (12-day gap) or when a block drought starts. One at a time. Test t_sp105 (11).
- Nov 26 #12 Seasons (cs106): summer/fall/winter/spring (calendar month in calendar mode, else 28-day cycle) + holiday weeks. J price by season and product (hot +8%, cold -8%, season x0.94-1.08, holidays +10%); business sales by season (car wash summer +25% / winter -25%, laundromat winter +15%, clubs, barber fall); chip under block name; Today note on change. Stateless. Test t_cs106 (9).
- Nov 26 #13 Clean credit (cr107): 18+ score 300-850 (start 520) from clean income in the ledger (+1/+2 a day), on-time payments (+6, payoff +15), big dirty piles (-0.5/day), misses (-40). Bank loans in Expenses: 600 $5k @4.5%/wk, 680 $20k @3%, 740 $60k @2%, 4 weekly payments from clean cash; miss = late fee, second miss = collectors take 10% of cash. Loans are transfers in the ledger. Test t_cr107 (13).
- Nov 26 #14 Family needs (fm108): partner, parent (while living at home) and kids under 18 have time (-6/-7 a day) and money (-4) needs; safety from heat, serious beef and case 60+. Avg <30 drops rel/trust/bond 2/day with a warning on day 3; avg 70+ raises it and lowers stress; partner can slide cash. Partner leaves at rel <15 after 5 neglected days (not during skip). Spend time (10 energy, 2 hrs, at home except partner, once a day) and help out ($150-200). Your people button on the profile card; Block tab row only when someone needs you. Test t_fm108 (13).
- Nov 26 #15 Reputation per person (rp109): REP109.get(name) = respect/fear/trust/loyal built from existing numbers (plug trust, J loyalty, worker loyalty, friend closeness, partner/parent bond, MEM93 flags) plus earned deltas (robbing a plug: that plug fear+25 respect-15 trust-40, other plugs fear+5 trust-5; fights won: fear+10 respect+5). Read by plug prices (respect, fear discount, capped 0.92-1.08), J price (respect, capped 0.96-1.04), new hires' loyalty (rep). Shown on the plug chat header (built in drawMeet) and worker rows. Test t_rp109 (12).
- Nov 26 #16 Lifestyle goals (lf110): Home / Whip / Drip, 3 stars each from what you own; perks while held: home stress -1..3/day + family safety, whip respect +4/star, drip respect +3/star and J price +1%/star; first time per star = Today note + rep. On the profile card. Test t_lf110 (12).
- Nov 26 v219 bump: managers with traits, worker ambition, supply ripples, seasons, credit, family needs, reputation per person, lifestyle goals, case file, books, rivals.
- Nov 27 SAVE FIX + bug sweep (sv111): save() can't be skipped by a render error (render finally-save), saves on pagehide/visibility/beforeunload, quota errors trim history and retry, failure shows a one-time warning, per-slot backup copy each new day used by readSlot/load when the main save is missing or broken, boot check warns if the browser blocks storage. Guarded 12 popup button hooks in new skins (recap error when a popup was replaced). Friend row safe if trait missing. Replay tutorial only shows with a real game. Fixed stale tests t_drive, t_tie (deploy was copying old copies over fixes). Sweep: 69 test files, deep 8 lives, long-run 9 lives x 150 days with all new systems on, fuzz x6. Test t_sv111 (11).

## v221 (phone fixes from Chris's iPhone run)
- VPN maze rebuilt for phones: swipe anywhere, arrow buttons, arrow/WASD keys; dot slides to the next turn, no wall strikes, timer only (Smarts = more time)
- Tutorial: Buy step can't get stuck (taps near the lit button count, any popup moves it on, Skip step after 7s)
- Popups: cards no longer squash, so text stays inside (character picker etc.)
- More sheet: School tile no longer blank when class is due (red dot kept)
- Circle: crew photo wall only shows when you have crew; Hall/Ladder get icons instead of letters
- Managers only show once you have workers
- Bottom bar fills the width and is solid; top info line wraps

## v222 (themed screens round 1)
- Rank skins: Corner Boy/Petty Dealer = gritty default, Middle Man/Supplier = Boss look (slate + ice blue), The Connect/Kingpin = black and gold. Unlock note in the news when it changes. Dev menu: force any look.
- Circle tab opens on the crime board: you, your crew (real faces), gangs you have beef with or who run your block (icons), string between them (dashed red for rivals), sticky notes for blocks held and the gang ladder. Tap a photo to flip it. Board material changes with rank (cork, whiteboard, black glass).
- Heists on a blueprint planning board: floor plan, ✓/✗ checklist of what you still need, take/heat/odds sticky note, Plan it button.
- How to play: "Rank looks". Test: t_rk222.

## v223 (themed screens round 2)
- Scams run on a laptop (Move tab): menu bar with wifi (neighbor's wifi to private line by rank) and notoriety, each scam group in its own window, ghost work in a green terminal, dock. Cracked screen at Corner Boy, silver at Boss, black and gold at Kingpin.
- Studio is music software: REC transport bar, hype and voice meters (old hype bar removed so it isn't shown twice), songs as colored track lanes with waveforms (green hit, purple ok, blue weak, red diss). Follows rank looks.
- How to play: added to "Rank looks". Test: t_lp223.

## v224 (themed screens round 3, all rounds done)
- School tab on notebook paper (blue lines, red margin, red-pen headers, doodles)
- Expenses as bills stuck on the fridge with magnets (stainless at Kingpin)
- Business as a green ledger book (black and gold at Kingpin)
- Jail on the cell wall: concrete, tally marks for days down and days left
- Styling only around the tab content (top day buttons untouched, map routing untouched). Test: t_th224.

## v225
- Fix: tapping "Bus pass $30 · Go" only bought the pass and left you where you were. Now it buys the pass and takes the ride (3 energy). Test: t_bus.
- (after v225) Fix: money history no longer shows the starting cash setup as $1,600 spent on day 1.
- (after v225) Logic: you can't sign a record deal until 18 (Studio row says so). The "sign today" fake label contract advance is capped at $20,000 (it used fans x 0.3 with no cap).
- (after v225) Saves get a second copy in the browser's database (IndexedDB) and the game asks the browser to keep its storage. If the browser wipes the normal saves, they're restored the next time you open the game. Test: t_fx226.
- (after v225) Trap houses: a locked row on the Block tab explains how to get one (16+, a block that's yours or nobody's turf), Business tab points there, How to play entry "Trap houses".
- (after v225) Fix: weekly recap could crash on an empty log line.
- (after v225) Record deals: haggle and lawyer can each only be used once per offer, the advance is capped at 2.4x the label's base, you can't sign twice, and saves with a broken owed advance (over $150k) get repaired to the real max on the next stream day.
- (after v225) Hotkeys (skin230): B Block, M Move, U Business, P Phone, O More, N next day, K skip time, H hotkey list, Esc or X closes a popup, 1-9 picks a popup button, Enter on a one-button popup. Off while typing or in a mini game. Test: t_hk230.
- (after v225) Tougher cops (skin231): arrests scale with heat. 40+ heat seizes extra cash (dirty first) and costs rep; 65+ can raid a trap house and scare off a soldier; 60+ no house arrest; 70+ weaker lawyer odds; 85+ cops stay on you; sentence length grows with heat. How to play: Heat and arrests. Test: t_cop231.
- (after v225) Story moments (9, by level L2 to L20), first-time tips (sale, heat, dirty cash pile, first strike, low energy, high stress, rank up, laptop keys), and 13 season events once a year on the calendar (July 4th, summer league, heat wave, backpack giveaway, homecoming, Halloween, Thanksgiving, Christmas, New Year's, snow day, tax season, spring break, 4/20). One popup at a time, never in a mini game, jail or the tutorial. Existing saves skip old tips and story beats. Art keys se_* and sb_* are on the art list. Dev menu section added. Test: t_se232.
- (after v225) Fix: Buy on a big plug now explains why it fails (money, stash space, stock, age). Roof run lands on fast falls. New games only start knowing Low plugs. Friend menu shows why Put on is locked. Typo "in him face" fixed.
- skin233: phone/connect deliveries now popup (order placed with catch odds, arrived, no room, caught); dev menu buttons + how-to-play entry. Reta3rd 'orders vanish' report [silent]
- skin233: delivery popups also show while in prison/jail [silent]
- skin234: Big plugs (Ms. Lee) chase fronts: texts, higher threat, small debts not shrugged off [silent]
- skin235: 11 season event pictures wired (ART2); art list now 11 missing [silent]
- v226: all 22 season/story pictures in, art list empty, version bumped
- skin236: partner pronouns follow the partner (playing as Val), studio opens the Rap tab without travel [silent]
- skin237: Raj (Corner store) is a phone contact at relationship 60+: text him to order imported vest, weekly 15% off gun special, Glizzy w/ Switch anytime, Imported AK (75+), Plate carrier (80+, 50% less damage, S.vest=2). Orders land next day with a popup, held while in jail. Same stock sold in person at the store. Dev menu section + how-to entry. [silent, change 4 toward next bump]
- cooking rock now works from any rented or owned place (not family house, couch, or gf place), not only bought rental property. Cook-friend idea logged. [silent, change 5 toward next bump]
- skin238: raids, ambushes and busts say why they happened and how to avoid next time (heat sources, crew snitch/loyalty, neighbors, community love, beef). Next day the closest person (girlfriend, parent, loyal crew) texts and it moves relationship/stress. Dev menu + how-to entry. [silent, change 6 toward next bump]
- skin239: trap houses in small/medium/big (gang + hired spots, expand later), hired hands at sweatshop/standard/premium pay (cheap skims and talks, premium never does), 8 selling techniques per house (hand to hand, drive-thru, pizza front, ice cream truck, dead drop, motel rotation, front business, coded text menu) with speed/heat/raid/cost tradeoffs. House button on each trap, dev menu + how-to entry. [silent, change 7 toward next bump]
- skin239: trap houses show as 🧺 markers on the city map (size letter, green ring when cash is waiting); tap for a popup with worker, helpers, style, cash, Collect / Give product / Change worker / Staff and style. [silent, change 9 toward next bump]
- skin239: removed duplicate map pin/popup; the existing trap pin popup now carries a Staff and style row (change 10 of ~20)
- skin240 Payback (rivals poach crew/workers/regulars, hit back/buy back/let go) (change 11)
- skin241 Story moments (gf/crew/parent choices that come back later) (change 12)
- Revamp: 96 faces + 12 guns replaced with new Gemini art (change 13, art partly in: drug packages still old)
- Revamp: all 36 drug package pictures replaced (change 14)
- skin242 shop thumbnails + 57 shop/property pictures (change 15)
- change 16: keyboard controls for haggle/talk-it-out (1-9, arrows, A/S/D); buy/sell/haggle checked, no bugs
- change 17: 13 new story moments tied to plugs, Raj, Cole, Marisol, Mom, old friend, crew (with follow-ups) + small event pictures; scene art master prompt + cast reference sheet
- change 18: character story pictures (9 scenes per playable character: Casper, Val, Slick, Shade, Lucky, Tank) shown for the character you pick
- v227: version bumped after ~21 changes: Raj, loss reasons, trap house sizes/staff/styles, Payback, story moments (+13 tied to people), new faces/guns/packages/shop art, haggle keys, character story pictures (6 playable), 52 faceless scene pictures, 25 title-based popup pictures, cook-from-rentals, pronoun/studio fixes. Fresh og-post written.
- skin248 (change 22): the 7 random street events now have named people and memory: tip can be real or a scam, a friend you help pays you back (or does not), a wallet owner vouches for you, the same cop (Officer Banks) shows up again, a fight you break up earns respect, a neighbor (Ms. Dee) looks out for you. Follow-ups return days later. Dev menu section. [silent]
- skin249 (change 23): warnings before losses. When a raid, ambush or crew turning is getting likely, the closest person warns you with a real choice (lay low, pay a lookout, squash beef, pay or talk to the crew member). Listen and the raid or ambush can miss; ignore it and the loss says you were warned. Dev menu section. [silent]

- Dec 20: skin250 heat & hustle pack (from the VICEHUSTLING mod study): heat tiers on the bar, heat per sale by weight + same-block repeat, undercover odds and call-ins by tier, stop and search on block moves when hot and carrying (Play it cool / Run / Toss it), quiet days cool faster, Cole stash-defense retainer (clean cash, keeps product on next bust), grow room (6 pots, 3 stages, water for bigger harvest, raids rip plants), kitchen (Lean, Percs with pill press, Molly with lab glass; cook mini game with tutorial card and keys), gangs come back for blocks. Dev buttons added. Art: make-heat-pack.txt (54 panels) pending, so no bump.
- Dec 20: heat pack art in (54 panels, 6 characters; Shade's set is the fallback for custom characters).
- Dec 20: grow rebalance (28 g + 14 g a watering, 3-day stages) with Fertilizer/Speed Grow/PGR; 11 core heat checks now read the tier cutoffs (HTC); missed stop and search waits for the popup to close; skin251 runners get caught (hustle + heat), county, books, bond, court, snitch or hold it down.
- Dec 20: Cole can take a runner's case (clean cash; halves the sentence, lowers snitch odds, better shot at walking); visit popup when you put money on books (line depends on loyalty); hire list shows catch risk (Careful/Average/Sloppy); skin252 one-time guide cards (Hot heat, grow/cook unlocked, owning a block, first trap worker). Art pending: dev/make-cole-runner.txt (h252_cole).
- Dec 20: v228 bump (heat & hustle, runners and jail, grow and cook, gangs come back). Cole runner art in.
- 2026-12-20: runners unlock at 16 (was 18): hire button, dealer orders, runners list, canPut
- 2026-12-20: real music (skin253): 4 tracks by mood (menu, day, heat, raid), crossfade, volume slider, old synth as backup, dev menu Music buttons, music on by default for new players
- Dec 20: crew events tested with a real 8-person crew (no errors, no NaN cash). Crew popups show that member's own face; the fight popup shows both fighters. All 28 crew faces checked: all different, all match their names.
- Dec 20: new sound effects (register, text ding, door knock, police bang, stronger siren, rank-up stinger), music ducks under popups, rotating title-screen tips, Sound effects (new) section in the dev menu. Rank titles already match Discord names, so no change.
- Dec 21: full art check. Fixed in code: rent popups use he/him for Pops, Papá, Dad; famkit shows the real guardian portrait for Casper, Shade, Slick, Val, Lucky until remakes land; Lucky's rich dad never short on rent; Tasha, Marisol, Ms. Lee, Tasha K, Auntie Pat, Mya, Nadia read as she. Remake batch in dev/remake-shade-women.txt (4 grids). Open: ~30 unsliced 2x2 collages (sb_/se_ season and story beats, ev_obeef, ev_kid, ev_plat, ev_gfthreat, endlegend, mateo) with a generic guy, not the picked character.
- Dec 21: 41 remade pictures wired in (Shade skin, Val plus-size, Lucky, Casper gray hoodie, 4 family rent popups, Sam). Cole retainer popup shows Attorney Cole. Popups crop from the top so heads show. Attorney Cole is the LAWYER (Black man, navy suit), never the teen runner. The last 4 lawyer pictures (h252_cole_shade, country, slick, h250_lawsave_val) landed too.
- Dec 21: online beef and Mateo pictures cut from collages to one panel. Guardian tag no longer wraps. Waiting on dev/story-prompt.txt (3 grids of 12): grid 1 = se_backpack, heatwave, nye, league, springbreak, tax, thanks, snow, halloween, homecoming, 420, xmas. Grid 2 = se_july4, sb_hurt, sb_3am, sb_oldfriend, sb_name, ev_kid, ev_plat, sb_tahoe, ev_gfthreat, sb_table, sb_shoes, endlegend. Grid 3 = sb_mirror then sb_top, each per character: shade, val, lucky, country, slick, tank.
- Dec 21: story moments use the right he/she for guardians (Pops, Papá, Dad, Granddad), partners (boyfriends of Val and Lucky) and women plugs/crew, including saved moments. Popup pictures are 2:1 at any screen width so faces are not cut.
- Dec 21: relationship popups (found out, pregnant, out the streets) use he/she right for boyfriends; Val and Lucky get their own pregnancy text.
- Dec 21 PART 1 (skin257): be at the place. S.place turns the Block tab into School / store / home / any place (built from the old popups by docking them into #pane). Map is the hub on phone and PC: trap icon per block (gold = here), pins, lick pins on phones, phone map slides sideways. School and Spots tabs gone; students can ride to school from any block. Phone: slim bar (#hud257, tap opens the rest), Circle and Me fold. Call home + $500/other amount are in the family contact in the phone; chores only at home. Dev menu "Places (new)". Keys: 1-9, M.
- Dec 21 tester bugs: grounded blocks posting up, selling, snatching, re-up, licks, passing your number; roof run AC units only on long roofs where a hop can land; meet tone once a day per plug; cell search popup names what was taken; removed the wrong picture on passing your number.

## Dec 21: the law rebuild (skins 257 to 261, shipped in v229)
- 257 places: the block turns into the place you go to, map icons, slimmer phone screen, lick pins on phone.
- 258 law: 25 charges, evidence per charge, one Case file (old detective case merged in), record that follows you, expunge, fear.
- 259 lawyers: Harper, Cole, Marlow, Okafor, Sinclair & Brandt. Deals, bail, trial with a verdict per charge. Marlow can fold unless he fears you.
- 260 prison: who picks up your money, books, who runs the outside, skip a week to a year, appeals, give it up or keep playing.
- 261 police: 5 levels by rank, bait cars, title checks, task force sweeps, RICO on the same Case file, two stolos into one, stolos from 14, middleman favors.
- Fixes: case could stick at 98 and never arrest; button preview was test-clicking court buttons; jail followers no longer explode; no street tips in jail.
- Law art is in (12 pictures, Dec 21).
- v229 bump (Catch a case). All story art in: 24 season and story pictures, sb_mirror and sb_top per character (skin262).

## After v229
- Dec 21: skin263 Lose the cops, silent. Top-down driving chase replaces the 3-lane car chase everywhere (stops, bait cars, licks, sweeps). Sight cones, green hiding spots, spike strips at police 4, helicopter at 5. Dev menu: Lose the cops.
- Dec 21: skin264 character creator, silent. Look drawn in SVG layers (tools/look264.js + skin264.part.html, joined by add264.py). S.custom.look holds it, PORTRAITS.life is the picture. 25 hairs, 9 beards, 13 tops, 6 pants, 6 shoes, hats, chains, glasses, masks, tattoos, 6 backstories, 2 skill points. Barber and mall change it, mall outfits and jewelry change it, beards grow, jail = orange. Per-character scenes use the custom person. RICO now counts jewelry (S.jew).
- Dec 21 (late): creator art swapped to 60+ Gemini pieces in the game style, silent. Atlases in art/ (face, hm, hf, ex, hc, top, back, bg), cut by dev/creator/cut.py, placed by cal.js, stacked on a canvas in skin264. Waist up, no pants or shoes. Old looks convert by norm().
- Dec 22: skin265, silent. Firewall (Pac-Man) game rebuilt for phones: turns while the thumb is down, big buttons, 4 lives, slower traces, green dots freeze them. Foot run and roof run replaced by a 3-choice run with odds shown (old ones only in the dev menu). Skip button with odds on the driving chase. FIXED: stops and sweeps had win and loss backwards in skin261. Cop sight stops at walls, car parks straight in green spots.
- Dec 22: skin266 On-foot run, silent. Top-down like the car chase but you get TO a place: last bus (timer), safe door (must be unseen), or your ride (pulls up, waits, moves). 3 times of day, random map, 3 twists (new spot, more cops, lights out). Fences, trash cans, yard dogs, crowds, shops with 2 doors, Burst. K9 at police 4. Skip button. The 3-choice version in skin265 is only a fallback now.
- Dec 22: skin267 Fights you can see, silent. First person, opponent painted with the creator art (same name = same face). Red lean, yellow lean only, blue block, no color = fake. Counters, combos, finisher per style, get-up mash, crews send a second man, twists (bottle, his boy, mad, sirens). Old ring is only the fallback.
- Dec 22: skin265 firewall maze: new map every run, 3 jobs (files, keys + door, moving file), twists (walls move, lights out, extra trace). Phish the login pads fixed (were thin strips).
- Dec 22: skin268 Tunnel the VPN remade from his reference video (mechanic only, own look): signal never stops, steer to the green port, walls kill, checkpoint halfway, dead ends, power cut and surge twists.
- Dec 22: skin267 fights now use his 6 Gemini pose grids (dev/creator/cut_fight.py): your own arms plus 5 fighters x 12 poses, recolored skin and clothes, cloth masks.
- Dec 22: BUMPED v230 Hands up (skins 263 to 268).
- Dec 22: OG tester posts turned off at Chris's request. Bumps send ONE post: patch notes only (discord.yml). Old og-post.yml is in git history.
- Dec 22 (after v230, count toward next bump): creator faces no longer cut off by long hair, neck line and collar holes fixed (dev/creator/fix_seams.py). skin269: a made-up character shows up in 30 story pictures, built from his 2 place grids and 3 headless pose grids (dev/creator/cut_scenes.py, scene() in look264.js, SCN = the scene list).
- Dec 22: scene heads resized to fit the bodies (.425 men, .405 women). skin270 Break-ins: top-down dark house, random every time, real loot in rooms, sleepers, people walking, dog, loose boards, closets, storm / somebody comes home / somebody gets up. Used for house licks (sneak in), caught lacking, sneaking out when grounded. Home invasion still uses the old grab game.
- skin271: Stake it out. Watch a house, store, pharmacy or plug spot before the lick. Skill, trait and character based, no mini-game. Findings carry into the break-in.
- skin272: one shared table (L272) that feeds skills, traits and characters into break-ins, fights, court, scams, prison and car stops, and prints 'What you bring' on the start cards. RULE: every new system adds its rows here.
- Fix: school lunch opens before class (class ends the day, so it could never open). College class days work in the School tab (clsWeek). Lunch odds use Charm, Talk, traits and character.
- Fix: under-18 daily buy limit now says so (buy popup, size hint, text-a-plug) instead of 'can't afford it or hold it'.
- skin273: plugs size you up under 18 (Low/Mid/Big tiers by units moved, trust, vouch), carry limit by pockets/bookbag/duffel/car with bag stops on foot and bus, two Glizzys (S.twin), machine gun charge. Inventory split into on you / at home / total. Safe base 20 to 60. Daily buy count is per plug now.
- skin274: new shootout. Drawn first-person hands and guns, 4 shooters with poses, boss, crew, breakable cover, 6 places; 13 cards, enemy tells, Low/Up, reload; goals drop / hold / get out; skills, traits and characters feed in (sht area). Fits short screens.
- Fix: 10 event buttons (turkeys etc.) had an old price in the name; now only the real price shows.
- skin274: real full auto (switch 12 rounds, rifles 10), semi guns fire 3, own gunshot sounds, Drako/AK family now show the AK in hand and ARP/Rifle the AR. Bloodhound list picture fixed (was a scoped pistol). Waiting on 2 gun grids.
- skin274: each long gun has its own hands picture, sleeves and bare arms (g0/g1, dev/creator/cut_guns.py). Banner moved to the top. Dev button per gun.
- Fix: cars to steal show in the Heists tab and on the map from 14 (was 16, but the lot already let you at 14). 1 a day under 16, 2 from 16, +1 with Street Smarts 6.
- skin275: buy and sell is one panel under a live scene: plug in his spot (6 spots), line on your block (6 blocks, day and night), items land on the table, deal plays out. Js: lowballers, tips, cops (area srv in L272). Scenes on/fast/off, keys, dev buttons. No more 'Anything else?' popup. On you moves up on the Block tab.
- skin276: Shilla the arms dealer under the bridge on Westgate (18+, a gun, rep 25), guns up on a stand, trust gates, shipments, Scar 17 + Predator skin, Bonnie & Clyde story (one try), Ride with me, credits page. Partner is now a real contact in Phone, Contacts. Unc still sells pistols.
- skin277 (Reta3rd bug report): no street guns, crew or shootouts while locked up; jail fights are hands or shank, set and cellmate back you. No jumps, hits, indictments or relationship scenes in a cell; block attacks go to your people. Dayroom popups no longer fire on release day. Bus button says why it is greyed out.
- Pictures: checked all 259 popup picture spots against their text, swapped about 40 that did not match (school lookout, 12 street events, crew drama, indictments, businesses, dice and more). All art was already in the game.
- skin278 quick taps: one tap travel (hold to choose), bus pass with auto-renew in Rides, Again row (R key), small results slide in, greyed-out buttons say why, texts open their thread, 44px buttons, sticky main button, Enter hits main button. Main menu has Quick taps On/Off. Drone drops pick product, survival kit or a strap.
- Dec 23: BUMPED v231 Shipment has arrived (skins 269 to 278).
- After v231: trap screen uses the sunset house (stash_out), or the worker counting money (stash_in) when somebody works there, as a thin strip. Old green trap scene no longer used. Removed the repeated Trap house titles.
- After v231: block signs on the map have a drawn mousetrap with cash bait (skin257 TRAP), trap house badge sits in a gold circle.
- After v231: map icons about 30 percent smaller with full size tap areas, home moves to open space instead of sitting under the hospital, extra trap pins removed (the sign badge shows it).
- skin280 (Dec 23): spots come alive. Every place on the map (17 spots plus the nightclub) opens on a live room with your character and the worker, 27 action scenes play when you tap (cut, lift, spar, buy, eat, rob, car, fly, keys...). Clothes, chains, muscle, heat and rep show. Uses S.dl275 (scenes auto, fast, off). Map emojis unchanged (he likes them).
- skin280 turned OFF Dec 23 (he said the cutout people and emoji props look goofy). Source kept in dev/skins/skin280.html. Being remade in the deals style: first person, big worker across from you, drawn items and hands, only shows on tap.

- skin281: spots up close (deals style) with the 12 new grids. Built on branch spots-preview, waiting on Chris to OK the preview before it goes live. Cutter: dev/creator/cut_spots.py

- skin281 v2: items are put down, slid, picked up (no fades), barber stands behind you, mirror shine reveal, one line of talk at a time. Still on spots-preview, not live.

- skin281 v3: driving part taken out (Chris), custom characters fixed in the barber mirror, unlock tips wait for scenes to end. Live as v231f.

- skin282 (v231g): the feds board. RICO = crew + pattern, 10 kinds of dirt, opens from Middle Man at 18+, big sales count, 12 to 20 years by counts, tied to smarts, discipline, traits, characters, lawyer, burners and songs. From fullydrizzy39 report.

- skin283 (v231h): no energy bar. Clock is the budget, trips by map distance (walk, bus, ride, car), tired never blocks (slower, lower prices, weaker, stress), out past 2 AM = wake up late, sun up at 6 AM ends the day, lights out at midnight in prison. S.en is now freshness, 12 min a point. Edits to old code came from a patch, so skins outside addall changed only in index.html.

- skin284 (v231i): school on the clock. On time by 11, late = half credit, doors closed at 1 PM, out at 3 PM same day, halls empty at 4. College 3 hours before 6 PM. Football practice 2 hr 30, once a day.

- skin285 (v231j): everything on the clock. Licks 3 hr, heists 5 to 6 (casing 4), shows 4, songs 3, collabs 3, flights 6, scouting 4, cookout 4, tribute 1, run with a crew 5, post up 5, kid's school 2, chores 45 min. Caps per day: 2 licks (Shade 3), 2 songs (Discipline 7: 3), 2 scams (Smarts 7: 3), run with a crew once. Smarts, Shade and getaway car speed up licks and heists. At 6 AM jobs stop until you sleep. Still move the day: sleep, lay low, detox, tour, hospital, jail.

- skin286 (v231k): phone pack. Full screen button (Android) and Add to Home Screen card (iPhone), real sideways layout (tabs on the left, slim top bar, two column mini games and scenes), no page bounce, page locked behind popups, quick actions in More, clock first in the top bar. Settings page: Auto / Smooth / Full performance (saved per device), custom keys on laptop (H). Phone sideways rule: (max-height:500px) and (orientation:landscape); min-width 900 rules also need min-height 501.
- skin287 (v231k): surprise prison riots, bids of 15+ days, about 3.5 to 5.5% a day, 14 days apart. Two choices, odds from skills, set, cellmate, character. Then lockdown.

- music (v231l): 3 songs from +$HILLA with his OK (Chris, Dec 24): Temptation (day), Undercover (heat), Toxic (raid). Two songs per mood, they alternate, a song ending plays the other one. Now playing line with his name and a skip button in Settings.

- v232 bump (Dec 24): ON THE CLOCK. First patch notes with a poster (dev/posters, render.py). Every bump: make dev/posters/vNNN.jpg first, the Discord post picks it up.

- skin288 (v232b, silent surprise, not announced): the city has people. 30 regulars + 14 real ones (OG testers, looks are made up, not their photos) + 3 officers. "Who's here" strip on spots and blocks, walk up scene, talk (4 tones), press, rob, favors that get paid back, revenge visits. One memory (S.m288) shared by people, officers, plugs (each plug likes one tone and hates one) and your partner (lies catch up). Testers cannot be robbed. Faces: dev/creator/npcs.py paints art/np_*.webp. To change or remove a tester: the REAL list and RL in skin288, then rerun npcs.py.

- skin289 (v232f, silent): THE EMPIRE part one. Unlock call at level 6 (16+, stash house, 1 block; level 10+ gets it anyway). Desk = map, cameras (2 spots), money (level 10), laptop. Types: stash, grow, chop, trap (cities only), studio. S.emp.sp. Pictures drop into PIC{} at the top of skin289. Also: tips no longer block taps while the desk is open, "You're a The Connect" fixed, Euro's clean $250 is clean now.

- v232g (silent): OG testers + 3 officers use Gemini painted portraits (og_cut.py). Scenes came back with the wrong people, waiting on a reprint from OG-scenes-prompt.txt.

- v232h (silent): Sdozier41 uses the look he posted (locs, freckles, dark hoodie, two chains). Painted one comes as IMAGE 3 of OG-scenes-prompt.txt.

- v232i (silent): Ricky asked for a black hat, done. Shilla asked for: bald, dark skin, full beard, salt and pepper goatee, gold ankh, black suit with gold trim. Swap skin276 A.face, shilla0, shilla1, ship when IMAGE ONE comes back (panels 4,2,3,5; 6 = the first phone call; 1 = np_dozier).

- v232j (silent): OG scenes live (art/og_*.webp, sliced by og_scenes.py) when they have something for you, Kessler scene on stops, group picture for meeting all 14, OGs you met text you when they are out. Shilla new look everywhere (art/sh_*). Sdozier painted. fdrwetr feeds you now, Sdozier pays you to move a car. Front group shot not used: it repeats some people and misses others.

- v232k (silent): Empire art live. On a computer: painted desk (em_desk) with the live screens fitted into the monitors, pick one to pull it up; starter kitchen laptop (em_start) until 2 spots or level 10. Painted US map, building outsides, camera insides, attack pictures, city skylines. em_s_* story scenes: only "plug" used so far; sit, truck, tail, robbed, take, feds, top wait for part two.

- v232l (silent): six OGs got looks from their profile picture vibe (og_looks2.py): rock, otto, mojo, fdr, figgy, lack. Group shot with all 14 (og_crew front, og_all from behind). og_crew is the pick for the next bump poster.

- v232m (silent): THE OPENING (skin291). 8 second intro once per device (em_s_top, em_s_feds, "11 years earlier"), face picker with difficulty on it, empty slot picks itself, no confirm screen, no "New here?" question for new players, plug pulls up on you (S.meet how 'pull'), tutorial starts in the deal and the reading cards come after the first money (skin73 FAST). First day weed buys at $6 or less and sells at $13 base. No family money asks before day 11. Unknown number texts after night one. S.o291: 1 = day one, 2 = after.
- skin290: Came From Nothing or broke in the tutorial: plug fronts a quarter, $42 or less, due tomorrow. S.fr1.
- skin90 no longer test-presses the character picker. Tutorial box no longer covers Buy.

- v232n (silent): THE EMPIRE part two (skin292). Trucks (S.emp.tk): load product, sells in the city, brings back spot cash with no runner cut, ride it (highway/back roads, troopers, tail, robbers, real driving game) or send a driver. Live attacks at home spots (S.emp.atk, queue S.emp.q): pull up and fight, guards, let go; police version. First attack about 5 days after a home spot has something in it. Rival spots weekly (S.emp.rv), one hit a day, take the building (p.hot = 8 days of extra risk). em_s_top is used in the opening, em_s_sit still unused.

- v232o (silent): Achievements (skin293). 63 of them, 8 groups, bronze/silver/gold points, player titles. Saved for the player in localStorage tl-ach, not per life. Pop in the bottom right (#ap293). Ways in: main menu, More, Me tab. Old ACH badges still fill X8().ach for the final score only. S.c293 = counters from skin292. Raid picture sideways fixed.

- v232p (silent): FIRST WEEK (skin294). Goal bar shows one next step with a Show me button that lights up the real button: first money, (pay your plug if fronted), re-up, school, talk to somebody, bold move, stack $600. S.wk1, runs while S.o291 is set, day 16 or less, not sandbox. Then unknown number texts again. Also: Yesterday box repeated lines two days in a row (fixed), 2 lines max in week one, no phone texts in it. First missed school day is a warning, not -7. "Weekend almost over" text only sometimes.
- v232q (silent): logic pass. Front can only be taken once on a double tap. Can't sell a spot while it's being hit. Truck never loads more than you got.

- v233 bump (Dec 25): THE EMPIRE. Poster = og_all from behind. Plug screen: Street price is now for that exact batch, so Deal and Overpriced always match it; New load only shows a percent when there is one.
- v233b (silent), from Chris playing: DICE (skin295) hold to shake, let go to throw, 3D dice off the wall, same odds; first game 40 min, reruns 10. Hang outs on the clock (skin285 PT list): plug 40 min, partner 1.5 to 2 hr, friend night 3 hr, kid 1.5 hr. Pharmacy grab: bags stay up longer, Street Smarts now helps instead of hurts, staking it out gives up to 6 more seconds. School + grounded (skin296): School card, Go home row, goal bar knows you are grounded, first two weeks max 3 days, chores cut a day. Show me no longer kicks you out of school. "Pull up" call while grounded closes the plug screen.
- v233c (silent), from Chris playing: STUCK MESSAGE fixed (skin90 test presses froze timers, toast and l73mini are stubbed there now). Street business moved off the Block to the Business tab, age locked rows go under Not yet, only Post up stays on the block. Walking into a place with a popup open left the block on screen: now the place always draws (skin257 dock). "From other" heat says "the streets".
- v233d (silent), from Chris playing (skin297): the "Walked, hold a block" box (#q278) ate clicks on top of mini games, now every pop up waits while a game or its Start card is up (body.mg297). Car lick pin leaves the map once taken, all lick pins go after 2 licks. Start card pictures are a thin strip. STRIKING scales with S.cs297 (cars taken): 20 s down to 12, 3 wrong taps then 2 = alarm, faster wires, owner comes outside 4 to 35% (pull off, fight, leave). Slick +2 s and +1 mistake, Shade and night seen less, Street Smarts helps. Pay not changed.
- v233e (silent): THE GARAGE (skin298). Stolos are real cars (model, color, day struck, tracker). S.g298 = {st, mg, bd}, w4().lot kept in step. Merge two: pick body, paint, worker (weld it yourself $300 and 4 hr with the weld game, Rosco, Miss Ivy). Merged cars: drivable from 14, no heat, -1 heat a day, cameras x0.6, own as many as you want, switch any time, 15 min. Old Two into one screens replaced (garage() in 261 is not reached anymore).
  Getting caught, from research (CBS: under 7% of thefts get a suspect, ~6 in 10 cars recovered; cops use plate readers, bait cars, GPS, helicopters, spikes, teens caught off livestreams): rarely caught taking it, caught riding it. Stop chance per trip grows with days since struck and on Downtown/Northline, trackers on newer cars (18/30/42%), helicopter after a won chase (sky), Go live in it (+3 rep, 32% stop).
- v233f (silent), from Chris playing (skin299): GROUNDED is one rule now. L299.ask(cont) is the only popup, caught on window capture before every other handler, and sneaking out runs what you were trying to do. 1 turn = half a week for kids, so lengths are capped: 2 turns, 3 if locked up, no new grounding for 4 turns after (S.gf299). Caught at the window = +1. TALK OUT rebuilt: moods are never named, 4 real answers a turn, repeating is weak then backfires, timer. Two sets: street and price (haggling). Measured: 10% ask 48 to 79% if you read him, 1 to 4% spamming. Talk, Slick, tongue give free reads.
- v233g (silent): GETTING AWAY (skin300), from research: parked about a week = case goes cold (S.g298.st[].pk/.cold, not during a crackdown, twice as fast in a busy week). Chase called off 3 to 40% (never if murder/attm/rob evidence 20+ or heat 70+). Ditch it same day: heat −9, gta evidence −14. Chop it in the garage (strip game, about 3.5% of car price, gta evidence −18). Court: no live and no owner who saw you = gta becomes receiving stolen property (10 vs 16 weeks base). Busy weeks (S.wk300) stops x0.5, crackdown x1.7.
- v233h (skin301): whole game check. News, tips and plug calls show in a bar (Answer button on calls), one ask per day, level perk asks once, phone opens straight to apps, shorter Me page, Head home button on Block, Mr. Vince loans and court costs back (Expenses), map and phone fit the laptop, old tab names fixed, events no longer pop over the Empire desk.
- v233j (skin302): the look. Picture icons on every row, bag with item slots, new press-down buttons, picture tiles on Business and Map, thin banners on Heists, Cards, Sports, Bag, Business, Studio readable, paper pages gone on Business and Expenses, colored icons in More. Map pins unchanged.
- v233k: less text. Rows show 2 lines (tap for more), time on its own line, bag item card with plain buttons, Business intro text gone, Snatch line short. 16 icon pictures in (art/ic_*.webp): bag, cities, cards, chores, cameras, getaway car, guns.
- v234 GET AWAY (bump): skin303 What's new button on the main menu (list N in skin303, edit each bump; 'Look out for' list). const FIX next to BUILD is the silent update letter (v234b), set it with every silent deploy.
- v234b (silent): HOOPS rebuilt (skin304). Hold to load, let go in the green, 5 spots, you and him take turns, last ball 2 points, tie = next bucket, one run it back. Green about 0.13 s at the line (muscle, Tank, percs, stress change it), he hits 54 to 68%. S.park once a day is checked in hoops() too. S.pk304={d,n}. FIX letter now shows on the menu.
- v234c (silent): THE STREETS (skin305), tab key 'str'. City map in 6 zones (Z paths), Gangs or Prices, gang page with ladder faces (FC, swap for art/gb_*.webp when Chris sends them), every old gang button is lifted out of paneBeefCore so rules did not change. Sections moved by title: Circle = people, growing/cooking/jobs/side work = Business, stash house/test/cut = bag page (tab bag, in More), loans = Expenses, merch store = Studio if rapping. Phone Maps opens The Streets prices; Backer and Side hustles icons gone. Crew Ops only in Circle, Next day row only on Block and Map, Street talk only on Block, Vince Marlow is Nico Marlow.
- v234d (silent): finding OGs (skin306, real() in skin288). One OG you have not met is out most days (S.r288.a), he posts on Social or somebody texts where he is, Pull up goes there. Social app shows all 14. About 14 to 17 days to meet all if you go every time. No Are you an OG button, Chris said anyone could press it. 3D printer row no longer lands in story popups.
- v234e (silent): CREW RESUMES (skin307). S.ap307 applicants every 4 days, m.rz={age,b,past,plus,flag,ref,see,main,lie}. Info by rep 15/45/100, Street Smarts 7 adds one. Hire button is Who wants to work. Crew in Circle is cards, tap = resume with every old button lifted from crewHTML.
- v234f (silent): Rival people: rosters, files, tail game, intel (skin308, L308)
- v234g (silent): Grab, question, payback (skin309, L309)
- v234h (silent): City gangs and the SC takeover (skin310, L310); fixed crash when taking a load
- v234i (silent): 30 Gemini faces for every gang's boss, underboss and enforcer; ages match the pictures
- v234j (silent): 56 foot soldier faces, informant and walk-off faces
- v234k (silent): Last 4 rival faces, all 88 done
- v235 TAKEOVER (bump, ping): resumes, rivals, grab, city gangs, 88 faces, Streets, hoops. What's new in skin303 updated.
- v235b (silent): New Me page: you up top, skill tiles, story and record (skin311, L311)
- v235c (silent): Garage bottom buttons were cut off (Merge, Take it out, Sell, Chop)
- v235d (silent): Know your customers: likes card and offers in chat, one honest phone number (skin312, L312)
- v235e (silent): Houses to hit: more tips, find one yourself on the Map, cars not every day (skin313, L313)
- v235f (silent): Story texts answered in chat (skin315), plug screen and map pin fixes (skin314)
- v235g (silent): Crew list crash fixed when a member works a block; scroll arrow no longer covers buttons on phones
- v235h (silent): Clean look for the Block, left side and More; on you and at home are real and separate
- v235i (silent): City gang fights balanced at every crew size, sending soldiers has real odds and losses, car lot pays the difference on trade-ins (skins 274 298 310)
- v235j (silent): Whole game cleanup: Bag, Money, Circle, Streets, Map, Studio, Heists, Mall, Car lot, Pawn and Unc's use picture tiles with a back button
- v235k (silent): Prison page rebuilt, tutorial fixed on phones, calmer first two weeks, real odds on case file moves, legal aid for teens, phone app touch ups
- v235l (silent): Ball out in Business, hacking your file from the case file, Shade's laptop from day one, wipe your record now drops the case
- v235m (silent): Getaway gear: gloves, throwaway clothes, fake plates, cleanup kit. Mask really hides your face
- v235n (silent): Plug houses on the map you can tap, no more plug list. Every store organized: getaway gear, Pro Pad, glasses and ghost gun kit at Unc's, mall is clothes, jewelry, bags and safes
- v235o (silent): Texts no longer disappear. Customer questions stay in the chat, one person quitting does not wipe everybody else, last 30 texts kept per person
- v235p (silent): Your people stay pinned in Messages no matter what block you are on. Tap the pin in a chat to pin or unpin anybody
- v235q (silent): Real talk with plugs: every plug has their own voice, you talk in person, price talk needs a real reason. Messages cleaned up: I'm open, one pencil, groups that make sense
- v235r (silent): Random people can become customers, workers or homies. Kicking it is a real talk, you can sit and talk at home and with Raj, and people call your phone
- v235s (silent): Phone apps upgraded: Social is a real feed, News has stories and hints, Wallet is only money, new Settings, Maps stays in the phone, call your people, getaway ride
- v235t (silent): Homies have real lives: goals, trouble, jail, jealousy, beef with each other. You can lose one for good: the service, his mom, the wall on the block, and what you do about it
- v235u (silent): Being 15 got more to do: put on one friend, get a lookout, and the Marketplace app to buy and flip stuff
- v235v (silent): Photos app saves your big moments, Calendar app keeps your dates
- v235w (silent): Your family and Raj show their real faces when you talk
- v235x (silent): Pop up phone: phone button in the corner, page stays usable behind it on laptop, key letters on buttons, new keys for messages, bag and I'm open
- v235y (silent): Home you can fix up and use, Job Center on the map with real shifts, bosses and coworkers, every block remembers you, Music app, your case at the lawyer, 14 new pictures
- v235z (silent): Music app: the play button works on every song
- v235za (silent): All 6 characters have their own pictures for the service, the wall, jail visits, getting jumped, meet ups and break ins
- v236 REAL LIFE (bump, ping): everything from v235b to v235za. What's new in skin303 updated.
- v236a (silent): Car licks rebuilt: walk the street, pick from three real cars, watch first, choose how you get in, pay goes by the car, Unc orders. Pharmacy picture fixed, tips no longer cover buttons
- v236b (silent): Crew are people, crew hold the real guns in shootouts, handle a rat, phone buttons work again
- v236c (silent): Keep a rat close and use them, press their close friend
- v236d (silent): Your girl and kids are deep: talks, dreams, promises, memory, pregnancy, kids by age
- v236e (silent): 14 endings, the way out, where they are now
- v236f (silent): Skills, traits and characters feed girl, kids, crew and endings
- v236g (silent): Faces for 132 people, the kids and 16 ending scenes
- v236h (silent): Last 9 faces: 4 redone, 5 prison guards
- v236i (silent): 96 new scenes, DMs are back, ask for a baby
- v237 WAY OUT (bump, ping): everything from v236a to v236i. What's new in skin303 updated.
- v237a (silent): RICO and murder are harder to beat
- v237b (silent): Final score: money, family and your ending count
- v237c (silent): Every new life starts at 18: high school start removed, who were you in high school, bills at home
- v237d (silent): Who were you in high school: 15 picks instead of 4
- v237e (silent): Block tab reordered: alerts, on you, actions, people, today. No more holes on the right
- v237f (silent): Achievements start empty in a new life, only what you do counts, free day-one ones taken back
- v237g (silent): Full screen plug meet with bubbles and hand-off, plugs notice changes, map keeps plug houses, room pictures, Raj face
- v237h (silent): Plugs know you because somebody been watching, big plugs say why they will not sell yet and what it takes
- v237i (silent): Dodging works in fights, workout counts the press, every tap faster, plugs show what an ounce costs
- v237j (silent): Drugs on the table: arrow keys or mouse, he tells you where it moves and which crew to watch
- v237k (silent): Black market: guns, getaway gear, car stuff, laptop, scanner, printer in one place. Scams has its own page
- v237l (silent): New hotwire game: find the hot wires, twist them, crank it before the owner gets there
- v237m (silent): Studio: pick a beat you can hear, rap it word by word, punch in the bad bars
- v237n (silent): Studio: write your own lyrics and rap them
- v237o (silent): Saved songs in Your songs, mixtapes and albums, reviews, features, award night, setlist tours, cheaper weight [silent]
- v237p (silent): Song rows clean on phones [silent]
- v237q (silent): Sell choices, word on the block, laptop screen at home for scams, home recording [silent]
- v237r (silent): Scams play inside their own laptop apps [silent]
- v237s (silent): Mall checkout for card swiping [silent]
- v237t (silent): Rebuilt mini games: gym, talk price, poker face, phones, alarms, safes, weigh, count, stick up, shelves [silent]
- v237u (silent): All old mini games rebuilt, delivery and rideshare road fixed [silent]
- v237v (silent): Weigh and bag moved to the trap house [silent]
- v237w (silent): v237w: rob screen with intel, race by car, strip parts, harder safe, dev search [silent]
- v237x (silent): v237x: your character lifts in the gym [silent]
- v237y (silent): v237y: first person money count, hand-off and new store clerk [silent]
- v237z (silent): v237z: plug talk and rob screen without the boxes [silent]
- v237za (silent): v237za: first person gun hand in the stick up [silent]
- v237zb (silent): v237zb: full screen talking for everybody [silent]
- v237zc (silent): v237zc: more dialogue, dirty cop contact, street business moved [silent]
- v237zd (silent): Social rebuilt as one app: feed from your real life, posts from what you own, crowd answers live, DMs in the app, old layers removed [silent]
- v237ze (silent): Rap about what you did, licks on Social, drugs shown on you in lb and oz, ask a friend to join your crew, block text readable [silent]
- v237zf (silent): Rap game: timing matches your speakers, hit and miss sounds, burst when you nail it [silent]
- v237zg (silent): Build your car: engine, tires, gearbox, nitro. Five street racers, last one races for keys [silent]
- v237zh (silent): Garage: merge button no longer hides behind the menu, real painted cars, car upgrades live in the garage [silent]
- v237zi (silent): City seasons: drought, flood, feds, bad batch, block war, check season, blackout. Plugs do not run out anymore [silent]
- v237zj (silent): Cards are out: fights, blocks and houses give extra money instead. Season tag on top on phones [silent]
- v237zk (silent): Messages show up on time: no more waiting in a long line [silent]
- v237zl (silent): Customers want what you got, lock in while you sell with real lines, I'm open is one tap, skill point pop-up [silent]
- v237zm (silent): Hidden case file, the dirty cop comes to you, detectives call, customers tag you, season pictures [silent]
- v237zn (silent): Plugs come to you once they trust you: some drive, some send somebody, Lil Dre has no ride. Quick re-up is gone [silent]
- v237zo (silent): Runners are one group now, on a corner or in a trap house. Your bag shows the 3 places your work can be [silent]
- v237zp (silent): Everything has one home: no More tab, no Business tab, your bed, go home or stay out, homeless sleep [silent]
- v237zq (silent): Fix place pop-ups that could miss their picture [silent]
- v237zr (silent): Your name on the block: ask to sell, learn prices, plugs hear everything, shops go on a block, college team, who you are, life picture [silent]
- v237zs (silent): Put back what the zp update knocked out, gang lines and block scenes, shop and draft scenes [silent]
- v237zt (silent): Fix a text event when the person already left, notes [silent]
- v237zu (silent): Guns live at the black market only, renamed everywhere [silent]
- v237zv (silent): Gangs come to you, your name keeps people off you, no more pushing on alerts for blocks you do not own [silent]
- v237zw (silent): Messages one at a time, shootout and fake gun sale full screen, real street for delivery and rideshare [silent]
- v237zx (silent): Casino on the map, trips at the airport, short money, own a block, a team, an island, run for mayor [silent]
- v237zy (silent): Taps fixed: popups kept their buttons, grey buttons say why, stuff moved card [silent]
- v238 RUN THE CITY (bump, ping): everything from v237a to v237zy. What's new in skin303 updated.
- v238a (silent): Bond your runners out from their page, popup takes you right there [silent]
- v238b (silent): Put back things the cleanups hid: hits, bodyguard, stolen goods, Last Big Deal, Ball out, friend set ups. New missing stuff check in dev/check
- v238c (silent): First person family house, dev menu only. Bagging up at home
- v238d (silent): Dev menu done over
- v238e (silent): House: no icons, point at a thing to light it up, first time tour, clean day yard. Soldier contact opens the right soldier
- v238f (silent): break-in full screen, real item pictures, safe inside the house; house props
- v238g (silent): trap house in first person (dev menu only), nothing pops up over a room
- v238h (silent): trap house pictures, every home in first person, furniture shows when you buy it (dev menu only)
