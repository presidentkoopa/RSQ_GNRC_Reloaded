# RSQ GNRC Reloaded

**Led's Generic Weapon Mod, rebuilt in 3D for VR.** Doom's arsenal, and every mag, shell and barrel is yours to work. Two hands, real reloads, [QuestZDoom 17.3](https://github.com/emawind84/QuestZDoom).

![The whole set](pictures/hero.jpg)

**[Download 1.0.2](https://github.com/presidentkoopa/RSQ_GNRC_Reloaded/raw/main/pk3/GNRC_Reloaded_1.0.2.pk3)** and load it with your `doom2.wad` or `doom.wad`.

## The guns

### Chainsaw

![Chainsaw](pictures/chainsaw.jpg)

### Beretta

![Beretta](pictures/beretta.jpg)

### Assault Rifle

![Assault Rifle](pictures/assault_rifle.jpg)

### Riot Shotgun

![Riot Shotgun](pictures/riot_shotgun.jpg)

### Double-Barrel

![Double-Barrel](pictures/double_barrel.jpg)

### Minigun

![Minigun](pictures/minigun.jpg)

### Rocket Launcher

![Rocket Launcher](pictures/rocket_launcher.jpg)

### Plasma Rifle

![Plasma Rifle](pictures/plasma_rifle.jpg)

### BFG 9000

![BFG 9000](pictures/bfg_9000.jpg)

### Frag

![Frag](pictures/frag.jpg)

## The rest

- **A Beretta in each fist** from the start.
- **Load by hand**, or let the gun do it.
- **Led's numbers, or Doom's.** One switch.
- **A frag you throw with your arm.** Pull the pin with your hand or your teeth, cook it, throw it. Or shoot it.
- **Felt, not shaken.** No screen kick. Explosions land in your hands.
- **True Bullets.** Rounds you can see fly.
- **Ballistics.** Stock, Low or Max.

---

## Technical details

The pictures are drawn from the pack's own models, not taken in the game. 1.0.2 is the newest version, and it passed the full test on the rig. No headset test is on record.

Load only one weapon mod at a time: not with Brutal Doom, not with Weapons of Saturn. Every setting is under **Options > GNRC Reloaded VR**.

<details>
<summary><a name="install"></a><b>Load order</b></summary>

```
doom2.wad  ->  your monster mod (optional)  ->  GNRC_Reloaded_1.0.2.pk3  ->  HUDs, effects, RSQ series pk3s
```

- **Load only one weapon mod.** Not with Brutal Doom, not with WoS Reloaded.
- **Any player class works.** GNRC's own class starts with the Beretta, the Brass Knuckle and 50 rounds of 9 mm
  (`zscript/gnrc/ammo.zs`). With another mod's class, Doom's guns in its kit become GNRC's, Doom's bullets become 9 mm,
  and you get the same kit (`zscript/gnrc/handler.zs`).
- **You start with two pistols,** one in each hand (Start With Two Pistols, on).
- **Every gun comes loaded** the first time you pick it up.

</details>

<details>
<summary><a name="the-guns"></a><a name="contents"></a><b>How each gun works</b></summary>

Numbers from the code (`zscript/gnrc/*.zs`, magazines in `ammo.zs`). "10 + 1" means ten in the magazine and one in the
chamber. These are Led's numbers; **Vanilla Damage** switches to Doom's.

| Slot | Gun | Fire | Alt fire | Holds |
|---|---|---|---|---|
| 1 | **Brass Knuckle** | free: your punches (the set's or RSQ Melee's) | free | - |
| 1 | **Chainsaw** | runs the chain; in VR the bar cuts whatever it touches | - | - |
| 2 | **Beretta** | one shot, about 6 a second held | 3-round burst | 10 + 1 |
| 2 | **Assault Rifle** | full auto, or a 3-round burst per pull | switches the mode (a low click: auto; a high click: burst) | 30 + 1 |
| 3 | **Riot Shotgun** | 7 pellets, one shot per pull, then pump | **slug**: all seven pellets' damage in one round | 8 shells |
| 3 | **Double-Barrel** | one barrel per pull | both barrels | 2 shells |
| 4 | **Minigun** | spins up, 2 rounds every 4 tics | - | 150-round belt |
| 5 | **Rocket Launcher** | Doom's rocket hit, faster flight | - | 5 rockets |
| 6 | **Plasma Rifle** | bolts | a charged rail (20 cells, 250-350 damage) from the barrel | 60 cells |
| 7 | **BFG 9000** | a 23-tic charge, then Doom's BFG ball (40 cells) | - | no magazine: fires from your cells |
| 0 | **Frag** | the set's own hand grenade  | - | 8 (16 with a backpack) |

- **The Assault Rifle** replaces nothing. It turns up now and then in place of a clip, and more often in place of a
  box of bullets (`gnrc_actors.gen.zs`).
- **Rifle Launcher** (off): on, the rifle wears its underbarrel launcher. Put the off hand on the handguard and pull
  the **off trigger**: it launches a grenade for one rocket, one a second.
- **One shot per pull** on both shotguns: a held trigger never fires again or breaks the double barrel open.
- **An empty gun** starts its reload on a trigger pull if you have rounds. Otherwise it clicks.
- **No recoil and no screen kick.** **Explosions are felt in your hands**, never as a shaking view (`handler.zs`
  RSQGW_Blast).
- The guns wear RSQ Brutal Doom Reloaded's meshes and hands (`zscript/rsq/alias.zs`).

</details>

<details>
<summary><a name="reloading"></a><b>Reloading</b></summary>

**By hand, in VR** (VR Reloading, on). RSQ Brutal Doom Reloaded's own reload (`zscript/rsr/`):

| How | Guns |
|---|---|
| **Magazine:** drop it, take a new one with the off hand, push it home; rack it if you ran dry | Beretta, Assault Rifle, Rocket Launcher, Plasma Rifle (a cell) |
| **Ammo box:** a new belt box over the off hand | Minigun |
| **Pump:** shells into the tube one at a time (or through the side port), then pump | Riot Shotgun |
| **Break-open:** open it, shells in, snap it shut | Double-Barrel |
| **No reload** | BFG 9000, Chainsaw, Brass Knuckle |

- **The off trigger takes hold of ammo** (Grab Ammo With). **A new magazine comes from anywhere near the gun**, or low
  by the belt, or only from RSQ Tactical Rig's pouch (Magazine From).
- **A dropped magazine's rounds go back to your reserve.** The count shows 0, or 1 with a round chambered.
- **The Reload Gesture** (Point Down, Shoot): point the gun down, past 60 degrees below where you look, and pull its
  trigger. That gun reloads instead of firing. It works with one gun or two. The angle is measured against your view,
  so a gun pointed down while you look down at it is still "on screen" (Point Down Angle, Test and Debug, lowers it).
  The old wrist flick is the other choice.
- **The Reload button** reloads each hand that holds a gun, in one press, whatever the pose.
- **A shot fired down at your feet never hits you.**
- **Out of VR, or with VR Reloading off,** each gun runs GNRC's own reload on the reload button.

</details>

<details>
<summary><a name="in-vr"></a><a name="the-grenade"></a><b>Two hands, fists and the grenade</b></summary>

- **Two hands on a gun** (off hand near it) steadies it. With Two-Hand Shotguns on, it tightens the pellets too.
- **Punches:** jab, hook and uppercut with either free fist. An uppercut kicks a barrel away. **Pistol whip** with
  the Beretta.
- **Lift a door** with your palm on it: with RSQ Melee loaded (the door lift is Melee's).
- **Quick Kick** on its key, any time a gun is up, even mid-reload.
- **Dual wield:** the **Dual Wield** key, or BD22's Dual button (+user3), puts the held gun's second copy in the off
  hand, or gives the hand back. Pistol, Assault Rifle, Plasma Rifle, Riot Shotgun and Double-Barrel are all on
  (Dual Wield page). Switch the main hand to another weapon and the second pistol is put away by itself.

**The grenade** is the set's own (`zscript/gnrcb/`, the Frag only): pull the pin with the
other hand or your teeth, cook it, throw it with your arm. You start with 3 and carry up to 8 (16 with a backpack).
Maps get a few extra grenades scattered beside their items. Shoot a thrown grenade and it goes off. Its blast is RSQ
Grenade's: flames, embers, shrapnel, smoke columns and a flare. With RSQ_Grenade.pk3 loaded, this one stands down
for it.

</details>

<details>
<summary><a name="options"></a><b>Every option</b></summary>

**Options > GNRC Reloaded VR** (`MENUDEF.rsq`; defaults from `CVARINFO.rsq` and `CVARINFO.gnrcbgn`). RSQ Brutal Doom
Reloaded's page layout: short rows, On / Off.

| Section | Row | Default | What it does |
|---|---|---|---|
| | VR Hands | On | your hands on the controllers |
| | Hand Skin Tone | As Drawn | 17 tones |
| | HUD Ammo | Both | magazine and reserve, or reserve only |
| | Remove HUD Ammo / Remove HUD Health | Off | for players who read them elsewhere |
| Reloading | VR Reloading | On | by hand; Off uses each gun's own reload |
| | Reload Gesture | Point Down, Shoot | or Flick Down |
| | Grab Ammo With | Trigger | or Grip, or the Use key |
| | Magazine From | Anywhere | or Low, or Rig Pouch |
| | Shells Per Insert | 1 | 1 to 4 |
| | SSG Two Shells | On | both barrels empty: one insert loads two |
| | Shotgun Side Port | On | the Riot Shotgun also loads through its ejection port |
| | Dual Reload Gesture | On | with a gun in each hand, the gesture reloads that gun |
| Combat | True Bullets | On | rounds you can see fly; Off is GNRC's hitscan |
| | Ballistics | Low | Stock (GNRC's own look and sound), Low or Max |
| | VR Punching | On | fists land hits |
| | Instant Switch | On | no lower and raise on a switch |
| Weapons | Pistol Semi Auto | Off | one shot per pull |
| | Shotgun Slug | On | the Riot Shotgun's alt fire |
| | Rifle Launcher | Off | the rifle's underbarrel launcher |
| | Vanilla Damage | Off | Doom's damage and rates (table below) |
| | Pump Spread | Stock | or Enhanced (tighter, same pellets) |
| Bullets | Two-Hand Shotguns | Off | steadying tightens pellets |
| | Two-Hand Grip | (QuestZDoom's) | the engine's own switch |
| Grenades | VR Throwing, Quick Grenade, Pin With Teeth, Shoot Grenades | On | |
| | Slow Motion Only, Slow Motion Boost | Off | shown only with RSQ SlowMo loaded |
| Casings | Casing Models | On | 3D casings |

Sub-pages: **Dual Wield** (Start With Two Pistols, and which guns pair up), **Voxels** (weapon and ammo pickups as
voxels, both on) and **Test and Debug** (Reload Assist, Point Down Angle, True Bullet Speed, Two-Hand Spread, the
grenade's reach sliders, Casing Size, and two debug switches).

**Vanilla Damage** (`rsqgw_vanilla_damage`): each gun deals Doom's own damage, and fires at Doom's rate where that is
how Doom balances it. Bullet, pellet and bolt damage is rolled the way Doom rolls it (x 1-3, plasma x 1-8).

| Gun | Led's (off) | Vanilla Damage (on) |
|---|---|---|
| Pistol | 7 a bullet, a shot every 6 tics | 5 a bullet, every 14 tics (the burst stays, at 5) |
| Assault Rifle | 7 a round, every 4 tics | 5 a round, every 4 tics |
| Riot Shotgun | 7 pellets of 6; slug 42 | 7 pellets of 5; slug 35 |
| Double-Barrel | one barrel 9 pellets of 6, both 20 of 6 | one barrel 10 of 5, both 20 of 5 |
| Minigun | 2 rounds of 5 every 4 tics | 1 round of 5 every 4 tics |
| Rocket Launcher | flies at 45, every 8 tics | flies at 20, every 20 tics (same hit) |
| Plasma Rifle | 8 a bolt, every 4 tics | 5 a bolt, every 3 tics; the rail keeps Led's numbers |
| Chainsaw | about 144 a second | about 96 a second |
| BFG 9000 | Doom's BFG ball | unchanged |

</details>

<details>
<summary><a name="keys"></a><b>Keys</b></summary>

**Options > Customize Controls** (`KEYCONF.rsq`, `KEYCONF.gnrcbgn`):

- **GNRC Reloaded VR:** Quick Kick, Dual Wield.
- **Grenade:** Quick Grenade (throws one without drawing it).
- BD22's Dual button (+user3) works as the Dual Wield key.

</details>

<details>
<summary><a name="with-the-rsq-series"></a><b>Works with</b></summary>

From the [RSQ series](https://github.com/presidentkoopa/RSQ_UBQSeries). All optional. Each is found by name at run time; without it nothing happens and nothing breaks.

| Mod | What changes |
|---|---|
| RSQ Melee | lifts doors by hand (the set has no door lift of its own); its punches replace the set's (the Brass Knuckle is a Fist, so Melee punches with it) |
| RSQ Grenade | its grenade replaces the set's Frag |
| RSQ Distance Grab | it pulls the set's ammo boxes |
| RSQ Tactical Rig | holstered guns on your body; its pouch can be the only magazine source |
| RSQ Gun Cards | the rifle's fire mode and the set's grenades on the watch card; Weapon Condition widens the spread |
| RSQ Wheel | knows the set's guns and reads their magazines |
| RSQ Score | the set's guns score by class (the Double-Barrel plays as the SSG, the BFG as Doom's) |
| RSQ Visual Rewards | damage numbers name the set's guns |
| RSQ Laser Sight | a beam from each gun's muzzle |
| RSQ SlowMo | the grenade's slow-motion rows |
| RSQ Gun Bonsai VR | its HUD replaces the set's ammo and health row |

</details>

<details>
<summary><a name="status"></a><b>Building it</b></summary>

```
python3 tools/gen_gnrc.py
python3 tools/build.py
python3 tools/compile_check.py out/tree
python3 tools/suite.py
python3 tools/build.py --pk3
```

The build refuses a pk3 without a passing test.

</details>

<a name="credits"></a>

## Credits

- **Led's Generic Weapon Mod** (LedIris) and everyone in [`CREDITS_GNRC.txt`](CREDITS_GNRC.txt), Weapons of Saturn's
  resources among them.
- **BD22 VR Reloaded** (presidentkoopa): the VR systems, the gun meshes, the hands, the reloads.
- **Pickups:** the GNRC voxel pack.
- **ijon's Dakka:** code in the bullet effects ([`LICENSE_Dakka_WTFPL.txt`](LICENSE_Dakka_WTFPL.txt)).
- Directed by PresidentKoopa. Coded by Claude.
