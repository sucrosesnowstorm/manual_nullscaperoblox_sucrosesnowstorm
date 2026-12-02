# Nullscape (ROBLOX) Manual APWorld
### **<ins>By StudMuffin and sucrosesnowstorm</ins>**

Manual APWorld for Nullscape \[DELUSIONAL DESCENSION]. Recommended to have most if not all classes unlocked, designed for both solo *and* co-op.
Programming by StudMuffin, Designed by sucrosesnowstorm (of whom also wrote this very readme).

1) [Summary](https://github.com/sucrosesnowstorm/manual_nullscaperoblox_sucrosesnowstorm#gimme-a-quick-summary)
2) [Unique Options](https://github.com/sucrosesnowstorm/manual_nullscaperoblox_sucrosesnowstorm#yaml-options)
3) [Item Codex](https://github.com/sucrosesnowstorm/manual_nullscaperoblox_sucrosesnowstorm#item-codex)
4) [Locations Codex](https://github.com/sucrosesnowstorm/manual_nullscaperoblox_sucrosesnowstorm#locations-codex)


</br></br></br>


## "gimme a quick summary"
Players start with all classes (but one) locked, may not purchase any upgrades, and cannot access Level 5 and beyond until unlocking each as [items](https://github.com/sucrosesnowstorm/manual_nullscaperoblox_sucrosesnowstorm#progression). All Upgrades are spread into seven sets of "[Seeds](https://github.com/sucrosesnowstorm/manual_nullscaperoblox_sucrosesnowstorm#upgrades)", which each are progressive unlocks for a certain *category* of Upgrade (e.g. the 4th *Seed of Control* unlocks purchasing Ice Skates).
The goal is to reach a set "final level" (or defeat the Celestial) with a class that you have its respective "[ROOTS](https://github.com/sucrosesnowstorm/manual_nullscaperoblox_sucrosesnowstorm#bloom)" item in (optional) and a prerequisite amount of "[*FRAGMENT OF BLOSSOM*](https://github.com/sucrosesnowstorm/manual_nullscaperoblox_sucrosesnowstorm#bloom)" (also optional, usually 20 of 30 total).



</br></br></br>



## YAML OPTIONS


- ***Randomize Lategame Upgrades*** (`randomize_lategame_upgrades`, default: `true`)
> By default, all obtainable upgrades are randomized as Seeds. Disable to exclude upgrades that only appear at Level 15 or later. <br>
> Upgrades excluded by this option are written in italics in the [Item Codex](https://github.com/sucrosesnowstorm/manual_nullscaperoblox_sucrosesnowstorm#upgrades).

- ***Randomize Difficulty Selection*** (`randomize_lower_difficulty`, default: `true`)
> Adds 2 '[Progressive Lower Difficulty](https://github.com/sucrosesnowstorm/manual_nullscaperoblox_sucrosesnowstorm#progression)'s. When included, the player starts on Extreme, and can lower difficulty when the items are collected.

- ***Starting Class*** (`starting_class`, default: `prisoner`, other choices: `wanted`, `charger`, `glider`, `grappler`, `spirit`, and `diver`)
> Choose which class the player starts with.

- ***Goal Type*** (`goal`, default: `reach level 10`, other choices: `reach level 15`, `reach level 20`, `celestial (through practice)`, and `celestial`)
> What is required to goal the game, once meeting all other requirements. (We STRONGLY discourage playing with Celestial proper as your goal.)

- ***Total FRAGMENT OF BLOSSOM*** (`blossom_fragments_total`, default: `30`, range of `0`-`40`)
> How many [FRAGMENT OF BLOSSOM](https://github.com/sucrosesnowstorm/manual_nullscaperoblox_sucrosesnowstorm#bloom) are randomized.

- ***Required FRAGMENT OF BLOSSOM*** (`blossom_fragments_required`, default: `20`, range of `0`-`40`)
> How many [FRAGMENT OF BLOSSOM](https://github.com/sucrosesnowstorm/manual_nullscaperoblox_sucrosesnowstorm#bloom) are required to goal. (Recommened to be ~10 less than total).

- ***Randomize ROOTS*** (`randomize_roots`, default: `true`)
> Include a ROOTS item for each class, which are a requirement for a class to goal. See [summary](https://github.com/sucrosesnowstorm/manual_nullscaperoblox_sucrosesnowstorm#gimme-a-quick-summary) and [Item Codex](https://github.com/sucrosesnowstorm/manual_nullscaperoblox_sucrosesnowstorm#bloom) for more info.

- ***Randomize Fast Track*** (`randomize_fast_track`, default: `Disabled`, other choices: `Fast Track Only`, and `Full`)
> Adds 'Progressive Fast Track' item(s). 'Fast Track Only' adds one copy, 'Full' adds two. See [Item Codex](https://github.com/sucrosesnowstorm/manual_nullscaperoblox_sucrosesnowstorm#progression) for more info.

- ***Classes Excluded*** (`class_exclude`, default: none)
> Exclude specific classes from the randomizer (except Charger/Diver).<br>
> These are "`grappler`", "`spirit`", "`glider`", "`prisoner`", and "`wanted`" (case sensitive).<br>
> Each class contains a significant amount of locations, so avoid removing too many without also removing items to compensate.

- ***Celestial Quests*** (`celestial_quests`, default `false`)
> Adds locations to the Celestial fight (through practice or otherwise). See [Locations Codex](https://github.com/sucrosesnowstorm/manual_nullscaperoblox_sucrosesnowstorm#celestial) for more info.

- ***Allow Celestial Pratice*** (`allow_celestial_practice`, default `true`)
> When disabled, Celestial quests must be completed in a non-Practice run. We STRONGLY recommend playing with this enabled.

- ***Celestial Practice Requires FRAGMENTs*** (`celestial_practice_requires_FRAGMENTs`, default `false`)
> Requires the player to have collected the *Required FRAGMENT OF BLOSSOM* before they can access Celestial Practice.

- ***Celestial Practice Requires Ungates*** (`celestial_practice_requires_ungates`, default `false`)
> Requires the player to logically be able to reach a level Celestial can be fought in before they can access Celestial Practice.

- ***Celestial Practice Requires ROOTS*** (`celestial_practice_requires_roots`, default `false`)
> Requires the player to have collected a matching class and ROOTS item before they can access Celestial Practice. (Does nothing when Randomize ROOTS is disabled.)

- ***OSTsanity*** (`ostsanity`, default: `Disabled`, other choices: `Levels <15 Only`, `Levels <30 Only`, and `Full`)
> Includes a location for listening to each and every song in the soundtrack.<br>
> (NOTE: Some songs in 'Full' only appear past Level 50. <br>*We STRONGLY discourage playing with Full OSTsanity unless you are ABSOLUTELY CERTAIN you (or your group) can handle it.*)

- ***Cursanity*** (`cursanity`, default: `Disabled`, other choices: `Levels <15 Only` and `Full`)
> Includes a location for selecting each and every curse (Does not include Greater Curses.)


</br></br>



## ITEM CODEX


### <ins>*Upgrades*</ins>

- ***Seed of Potential*** (Progression): Progressive Economy Upgrades
> 1) Paycheck
> 2) Business Liscense
> 3) Medal
> 4) Fanny Pack
> 5) Health Insurance
> 6) Altar Boons
> 7) *Gift Magnet*
> 8) *Aggro Magnet + Debuff Magnet*
> 9) *Gift Idol*
- ***Seed of Control*** (Progression): Progressive Mobility Upgrades A
> 1) Double Jump
> 2) Grace Wings
> 3) Pocket Bell
> 4) Ice Skates
> 5) *Matrix Tetrahedron*
> 6) *Jet Boosters*
> 7) *Quixotic Wing*
- ***Seed of Celerity*** (Progression): Progressive Mobility Upgrades B
> 1) Adrenaline
> 2) Swiftness Rings
> 3) Spring Shoes
> 4) Advanced Gravity Coil
> 5) *Sport Shoes*
> 6) *Fleeting Fate*
> 7) *Transient Pennon*
- ***Seed of Nullscape*** (Progression): Progressive World Upgrades
> 1) Better Jump Pads
> 2) Grapple Points
> 3) Tria Orbs
> 4) Star Marts
> 5) Birthday Pony
> 6) More Altars
> 7) Larger Grapple Points
> 8) *Soul Tracers*
> 9) *Magnified Levels*
- ***Seed of Introspection*** (Progression): Progressive Class-Specific Upgrades
> 1) Helmet
> 2) Ninja Belt
> 3) Propeller Hat
> 4) *Shark Tail*
> 5) *Miniature Hourglass*
- ***Seed of Omnipotence*** (Useful): Progressive Radar
> 1) Radar
> 2) Radar Module: Enemies
> 3) Radar Module: Tripmines
> 4) Radar Module: Altars
> 5) *Radar Module: Instruments*
- ***Seed of Immortality*** (Progression): Progressive Defense Upgrades
> 1) Defuse Kit
> 2) Final Stand
> 3) Subspacial Barrier
> 4) *Shield*
> 5) *Panic Necklace*
> 6) *Shadow Cloak*
> 7) *Drowned Aegis*
- ***Extra Upgrade Stack*** (Useful): You may purchase an extra stack of any Upgrade for each copy of this item you have. 5 copies. </br>

### <ins>*Progression*</ins>

- ***Progressive Ungate Levels*** (Progression): Unlock Levels past 4
> 1) Ungate Levels 5-9
> 2) Ungate Levels 10-14
> 3) Ungate Levels 15-19
> 4) Ungate All Levels
- ***Progressive Lower Difficulty*** (Progression): Unlock difficulties lower than Extreme. [Can be excluded](https://github.com/sucrosesnowstorm/manual_nullscaperoblox_sucrosesnowstorm#yaml-options) to allow play on any difficulty.
> 1) Standard Difficulty
> 2) Casual Difficulty </br>
- ***Progressive Fast Track*** (Useful): Unlock Fast Track. [Excluded by default.](https://github.com/sucrosesnowstorm/manual_nullscaperoblox_sucrosesnowstorm#yaml-options)
> 1) Fast Track
> 2) *Fast Track+*

### <ins>*Class Unlocks*</ins>

- ***Diver Class*** (Progression): Unlock Diver. [May be given by default if set to be so](https://github.com/sucrosesnowstorm/manual_nullscaperoblox_sucrosesnowstorm#yaml-options).
- ***Charger Class*** (Progression): Unlock Charger. [May be given by default if set to be so](https://github.com/sucrosesnowstorm/manual_nullscaperoblox_sucrosesnowstorm#yaml-options).
- ***Grappler Class*** (Progression): Unlock Grappler. [May be given by default or excluded if set to be so](https://github.com/sucrosesnowstorm/manual_nullscaperoblox_sucrosesnowstorm#yaml-options).
- ***Spirit Class*** (Progression): Unlock Spirit. [May be given by default or excluded if set to be so](https://github.com/sucrosesnowstorm/manual_nullscaperoblox_sucrosesnowstorm#yaml-options).
- ***Glider Class*** (Progression): Unlock Glider. [May be given by default or excluded if set to be so](https://github.com/sucrosesnowstorm/manual_nullscaperoblox_sucrosesnowstorm#yaml-options).
- ***Prisoner Class*** (Progression): Unlock Prisoner. [May be given by default or excluded if set to be so](https://github.com/sucrosesnowstorm/manual_nullscaperoblox_sucrosesnowstorm#yaml-options).
- ***Wanted Class*** (Progression): Unlock Wanted. [May be given by default or excluded if set to be so](https://github.com/sucrosesnowstorm/manual_nullscaperoblox_sucrosesnowstorm#yaml-options). </br>

### <ins>*Traps*</ins>

###### (As always with Manual traps, feel free to reinterpret each trap however you wish. The listed effects are just our recommendation.)
- ***Flesh Trap*** (Trap): You may not use your ability next level.
- ***Oblivion Trap*** (Trap): You may not use extra jumps next level.
- ***Prisoner Trap*** (Trap): You may use neither extra jumps nor your ability next level. </br>

### <ins>*No Category*</ins>
- ***ummm you get \*nothing\*! lol*** (Filler): you're gonna have to guess what this one does. </br>

### <ins>*BLOOM.*</ins>

- ***ROOTS IN VERSATILITY*** (Progression): Allow the player to select Diver as their class of choice when aiming to goal. [Can be excluded](https://github.com/sucrosesnowstorm/manual_nullscaperoblox_sucrosesnowstorm#yaml-options).
- ***ROOTS IN PERSISTENCE*** (Progression): Allow the player to select Charger as their class of choice when aiming to goal. [Can be excluded](https://github.com/sucrosesnowstorm/manual_nullscaperoblox_sucrosesnowstorm#yaml-options).
- ***ROOTS IN TRUST*** (Progression): Allow the player to select Grappler as their class of choice when aiming to goal. [Can be excluded](https://github.com/sucrosesnowstorm/manual_nullscaperoblox_sucrosesnowstorm#yaml-options).
- ***ROOTS IN SELF-AWARENESS*** (Progression): Allow the player to select Spirit as their class of choice when aiming to goal. [Can be excluded](https://github.com/sucrosesnowstorm/manual_nullscaperoblox_sucrosesnowstorm#yaml-options).
- ***ROOTS IN BRAVERY*** (Progression): Allow the player to select Glider as their class of choice when aiming to goal. [Can be excluded](https://github.com/sucrosesnowstorm/manual_nullscaperoblox_sucrosesnowstorm#yaml-options).
- ***ROOTS IN CERTAINTY*** (Progression): Allow the player to select Prisoner as their class of choice when aiming to goal. [Can be excluded](https://github.com/sucrosesnowstorm/manual_nullscaperoblox_sucrosesnowstorm#yaml-options).
- ***ROOTS IN DEFIANCE*** (Progression): Allow the player to select Wanted as their class of choice when aiming to goal. [Can be excluded](https://github.com/sucrosesnowstorm/manual_nullscaperoblox_sucrosesnowstorm#yaml-options).
- ***FRAGMENT OF BLOSSOM*** (Progression): Allow the player to attempt to goal if a certain threshold of duplicates are acquired. Total amount, and amount required to goal will vary on [player preference](https://github.com/sucrosesnowstorm/manual_nullscaperoblox_sucrosesnowstorm#yaml-options). [Can be excluded](https://github.com/sucrosesnowstorm/manual_nullscaperoblox_sucrosesnowstorm#yaml-options). </br>


</br></br>


## LOCATIONS CODEX


### <ins>*Any Class*</ins>
###### Can be completed as any class.

- ***Encounter Voidbound Enemy***: Be in the same level as a Voidbound Baby, Voidbound Operator, Voidbound ICBM, or Voidbound Guardian.
- ***Survive Voidbreaker Encounter***: Have a Voidbreaker attack you and still be alive when it disappears.
- ***3 Husk Curses***: Have 3 Husk curses active at the same time.
- ***2 Tripmine Curses***: Have 2 Tripmine curses active at the same time. Duplicates of the same curse count as separate.
- ***Greater Curse***: Have an active greater curse.
- ***Delusional***: Have an active delusion.
- ***Burn***: Be afflicted with *Fire*. There are multiple sources, including *Scorched Earth* and *Incendiary Shrapnel* with ICBM
- ***Become Concussed***: Be afflicted with *Concussion*. There are multiple sources, including the curse of the same name with Bell.
- ***Escape With Spare Shield***: Enter the beacon while still having a shield for any reason.
- ***Escape With Spare Subspacial Barrier***: Enter the beacon with a *Subspacial Barrier* that has yet to be used this level.
- ***Seamine Curse***: Have an active curse affecting seamines.
- ***Kolóna Curse***: Have an active Kolóna curse.
- ***Wish For Avarice/Wish For Life***: Use an Altar of Wishes to activate an Altar of Purgatory with no downside.
- ***Wish For Safety***: Use an Altar of Wishes to activate an Altar of Protection with no downside.
- ***Wish For Prosperity***: Use an Altar of Wishes to activate an Altar of Curses with no downside.
- ***Wish For Infinity***: Use an Altar of Wishes to activate an Altar of Reroll with no downside.
- ***Wish For Luck***: Consume a wish (from Altar of Wishes) activating an Altar of Chance.
- ***5 Temporary Curses***: Have 5 active temporary curses.</br>

### <ins>*Each Class*</ins>
###### Exists as identical quests that must be checked as each class individually.

- ***Reach Level 5***: Enter the Level 5 intermission. Until you collect a [*Progressive Ungate Levels*](https://github.com/sucrosesnowstorm/manual_nullscaperoblox_sucrosesnowstorm#progression) all locations past this point are inaccessible, including curse/enemy picks.
- ***All Gold Gifts***: Collect 100% of a level's gold gifts.
- ***Escape After Complete Destruction (Level 3+)***: Enter the beacon (of a level past 2) only after all tiles have collapsed.
- ***Take Baby***: Take a permanent Baby.
- ***Encounter Flesh***: Be in the same level as a Flesh.
- ***Take Husk***: Take a permanent Husk.
- ***Encounter Telefragger***: Be in the same level as a Telefragger.
- ***Medal Curse***: Using *Medal*, choose to take a Medal Curse.
- ***Altar of Purgatory***: Activate an Altar of Purgatory.
- ***Reach Level 13***: Enter the Level 13 intermission.
- ***Overtuned***: Be afflicted with *Overtuned*. There are multiple sources, including ringing a Bell 3 times in succession.
- ***Dance With Mart***: Emote near a Mart, causing it to dance.
- ***Abilityless Level (Level 3+)***: Complete a level (past 2) without ever using your ability. *Prisoner* and *Wanted* class don't have this check.<br/>

### <ins>*Charger Class*</ins>

- ***Detonate 5 Tripmines In A Level***: Using your ability, destroy 5 tripmines in a single level. Accessible before level 5 in Extreme.
- ***ICBM Curse***: Have an active ICBM curse.
- ***Drop Bounce On Grapple Point***: Using your ability mid-air, land on a grapple point to bounce higher than normal.
- ***Ride Grindrail***: Step on a grindrail. </br>

### <ins>*Diver Class*</ins>

- ***Dive Into Bell***: boing.
- ***Survive A Ninja Belt Bonk***: With *Ninja Belt*, use your alt ability to hit a wall and bonk without falling into the void.
- ***Telefragger Curse***: Have an active Telefragger curse.
- ***Dive Into Grapple Point***: boing(2).</br>

### <ins>*Spirit Class*</ins>

- ***Take Mart And Springer***: Take a permanent Mart and a permanent Springer.
- ***Clear A Gold Tile With A Single Fling***: Collect all gold gifts on a *Fanny Pack*'s gold tile shortly after leaving your spirit form.
- ***Above The Beacon's Clouds***: Using your ability, reach a significant height above the level. The beacon's "clouds" are not always visible, so use your best judgement for a sufficient height.
- ***Chance Curse***: Have an active curse relating to the Altar of Chance.</br>

### <ins>*Grappler Class*</ins>

- ***Underneath The Beacon***: Swing underneath the Beacon's platform without falling into the void.
- ***Grapple Point Combo***: Use two grapple points without touching the ground.
- ***Seamine Grappler***: Grapple onto a seamine.
- ***Take Flesh And Operator***: Take a permanent Flesh and a permanent Operator. </br>

### <ins>*Glider Class*</ins>

- ***Flesh Curse***: Have an active Flesh curse.
- ***Survive A Bonk***: Glide into a wall and bonk without falling into the void.
- ***Glide Into A Grapple Point***: boing(horizontal).
- ***Survive Seamine Detonation***: Cause a seamine to detonate, and survive.</br>

### <ins>*Prisoner Class*</ins>

- ***Take Useless Upgrade***: Buy an upgrade that does nothing. *(Upgrades left unrandomized from Randomize Lategame Upgrades do not count.)*
- ***Take Bell And Springer***: Take a permanent Bell and a permanent Springer
- ***Use Jump Pad***: scary !
- ***Use Altar***: Activate any altar.</br>

### <ins>*Wanted Class*</ins>

- ***Take Husk And ICBM***: Take a permanent Husk and a permanent ICBM
- ***2 Medal Curses***: Have 2 curses gained from *Medal* active at the same time.
- ***Survive Kolóna Encounter***: Remain alive after a Kolóna attack.
- ***Bounce Tourist***: Without touching the ground, use all three of a jump pad, grapple point, and Tria orb.</br>

### <ins>*Celestial*</ins>
###### Quests exclusive to the Celestial fight (practice or otherwise). Can be completed as any class.

- ***Eye Of The Cutter***: Dodge a cutter attack by waiting in the center.
- ***Seamine Boost***: Launch a great distance/height from a seamine's explosion knockback.
- ***High-Five The Celestial***: Get close enough to the Celestial such that it would be reasonable to consider yourself touching her.
- ***Frankly I Feel Like You Should ALWAYS Be Panicking Here But I Suppose This Will Have To Be Good Enough***: Collect a Star Mart or trigger Panic Necklace.
- ***Shoot The Moon***: Cause the Celestial to aim a DEATH IN BLOOM attack directly upward.
- ***Pierce The Void***: Cause the Celestial to aim a DEATH IN BLOOM attack directly downward.
- ***Abilityless BITTER***: Dodge a BITTER attack (or similar) without using your ability.
- ***Abilityless FUTILE***: Dodge a FUTILE attack (or similar) without using your ability.
- ***Abilityless CEASE***: Dodge a CEASE attack without using your ability.
- ***Defeat The Celestial***: Defeat the Celestial.</br>

### <ins>*OSTs and Cursanity*</ins>

- Any location in *OSTs* is checked upon listening to its respective song in-game. See the [Nullscape wiki](https://nullscape.wiki/Music) for specifics. Enabling "show current song" in the in-game settings is recommended.
- Any location in *Cursanity* is checked upon taking its respective curse in a run. Remember that some non-Cursanity locations may overlap (e.g. Don't forget to check both "Lost Embers" and "Kolóna Curse" when taking *Lost Embers*.)
