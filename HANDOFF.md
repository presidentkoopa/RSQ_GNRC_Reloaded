# GNRC_Reloaded handoff (2026-12-17)

## 2026-12-19 17:15: 1.0.2 REPLACED IN PLACE, the cube guns ditched (owner 16:57: "Both, and ditch the cube weapons. Update release. No new version number. I have live links on moddb so they need to stay intact"; 17:01 "Rig check the pack before release")
- The cube Gun Look is out: the pack is the set folder's pack files (1.0 as released, the 12-16 fixes, the impact change
  below), with no cube twins, no Gun Look row, cvar, handler or table. tools/build.py no longer calls tools/gunlook.py
  (kept, unused); src/zscript/gnrc/gunlook.zs, the MENUDEF.base row and the CVARINFO.base cvar removed; README section gone.
- THE BERETTA'S STOCK RELOAD failed on the cube pack (rounds 0 -> 0, never back to Ready) and passes without it: the
  cube look broke it. BASICS_WITH_SERIES failed only because the suite looks for the series pk3s at <clone's parent>/../pk3
  (/home/pk3 here), and they were not there.
- SUITE: PASSED on the tree (8a37d5952e42a9da) and again on the packed file itself (RSQGW_SUITE_PK3=pk3/GNRC_Reloaded_1.0.2.pk3):
  every gun, BASICS, BASICS_WITH_SERIES (its door lift known-flaky, not gating). One more launch, the pack with RSQ
  Ballistics, SlowMo, Optimization, Melee and the lighting on the lobby map: no VM abort, no script error but the
  lighting pack's own texture warnings, this set's impact sounds 0 and RSQ Ballistics' 15 hits.
- pk3/GNRC_Reloaded_1.0.2.pk3 replaced in the repo. THE GITHUB RELEASE WAS NOT CHANGED: this session may not create,
  edit or delete releases (HTTP 403). Its asset GNRC_Reloaded_1.0.2.pk3 (id 897086272, 57,999,254 bytes) is still the
  cube pack; the owner replaces it by hand with the same file name (the tag "release" and the name keep the link).

## 2026-12-19 16:30: the wall impact stands down for RSQ Ballistics (ballistics lane; owner 2026-12-19: "either BD22VR's ballistics will stand down in favor of this (when loaded) or this stands down for it. Same for GNRC", then "we will go with your recommendation on weapon sets stand down", and 16:08 "go on ... gnrc")
- zscript/rsq/ballistics.zs (BD22 VR's port, build output): BD22 VR 3.0.6.3's three impact changes, copied in by hand,
  word for word. tools/build.py writes the same on its next run from BD22 VR 3.0.6.3 or later; src/ has nothing to change.
  1. StoodDown(): with RSQ Ballistics loaded and its service answering "owns.impacts" 1 (its Wall Impacts row, default
     RSQ Ballistics), this set's impact (chips, dust, the material's sound, the ricochet, the light) stands down.
  2. The silent impact: with True Bullets on, a round's DamagePosition is behind its AttackPos and the trace found
     nothing, so no impact at all was made. The round's own angle and pitch now.
  3. One impact sound and light a tic for each hand of each player (a shotgun's nine pellets made nine of each).
- Rig, the lobby map (RSQ_UBQSeries TestRig/ballistics/make_lobby.py), this tree + RSQ_Ballistics.pk3, the rifle at a
  screen and a wood wall: Wall Impacts = RSQ Ballistics: this set's impact sounds 0, RSQ Ballistics' 23. Wall Impacts =
  Weapon Set: this set's 16. No VM abort. compile_check.py: reached MAP01, 0 errors.
- SUITE (tools/suite.py, this tree): NOT PASSED, so NO pk3 was made (rule 4). Two failures, both NOT from this change:
  RSQGW_Beretta "stock reload" (rounds 0 -> 0, the gun never came back to Ready) fails the same on the untouched
  pk3/GNRC_Reloaded_1.0.2.pk3 (RSQGW_SUITE_PK3, Beretta alone); BASICS_WITH_SERIES (the basic grenade and punches do
  not stand down for RSQ Grenade / RSQ Melee) ran against today's series pk3s, not the pinned ones. 1.0.2 was delivered
  unlaunched, so these may be 1.0.2's. (Answered at 17:15 above.)
- To run the suite on a machine like this one: out/tree from the pk3 (Python zipfile), out/tree.sha256 as build.py
  writes it, RSQGW_BASICS_REV=live, PYTHONPATH=<BD22 VR>/tools (handtone_build), RSQ_RIG=<series>/weaponsets/rigws,
  WS_IWAD=doom2.wad, and RSQ_Grenade / RSQ_Melee / RSQ_DistanceGrab pk3s at <clone's parent>/pk3.

## UNDONE (next session, 2026-12-17 05:00; owner's order: GNRC, WoS, then the rest)
- DONE (1.0.2, delivered unlaunched): Lego look for the fists, Chainsaw, both grenades (models/bd/Grenade, models/rsqgn) in tools/gunlook_cfg.py;
  tools/gunlook.py now fits each surface's move with an affine fit from the surface's largest frame, so parts that hide by
  shrinking (the grenade's ring and button) go Lego too. out/tree was wiped by a failed build.py (it clears the tree, then
  needs GNRC's parent at RSQGW_INPUTS/gnrc or /home/claude/src/gnrc, which is not on this machine) and was restored from
  pk3/GNRC_Reloaded_1.0.1.pk3 (unpack with Python: LZMA models). The Gun Look step alone runs on a copy:
  `python3 tools/gunlook_only.py /tmp/gnrc_tree`. Then `python3 tools/mdcheck.py <tree>` (one model per slot, highest slot last,
  every file present), pack with build.py's pack() (models LZMA), deliver as GNRC_Reloaded_1.0.2.pk3, copy the tree back
  to out/tree, commit.
- The kick's boot and the hands are not Lego: they wait for the cube hands (RS_Avatar VOXEL_HANDS.md).
- Engine launches need the owner's word each time (owner 2026-12-17: "code fixes only"; auto mode blocked a launch). Ask
  for one batched load check, then build the pk3 and deliver to C:\Users\Command\Desktop\WEAPONTEST.

State: GNRC_Reloaded 1.0 as released (pk3/GNRC_Reloaded_1.0.pk3, the set folder's pack files = the last suite-passed tree),
plus GUN LOOK built and wired in tools/ and src/, and applied to out/tree (not committed: out/ is the build's). Not yet in a
pk3: the owner's rule (no rig launch without his permission, 2026-12-17 07:13Z) came before the suite could run.

## Gun Look (owner 2026-12-16: the cube look as a menu option in every set, Cube by default, maximum detail)
- Options > Gun Look (rsqgw_gun_look, user int, 1 Cube default, 0 Original), first row of the front page, with its tip.
- tools/gunlook.py (table: tools/gunlook_cfg.py) gives every gun mesh a CUBE TWIN: the mesh's own shape sampled into cubes
  (Voxel CubeKit's forge model, full one-colour blocks joined), each cube the mean of the texels it covers snapped to the
  nearest colour (Lab) of the gun's pickup voxel in the GNRC voxel pack, one majority pass against single-cube speckle, then
  greedy meshing. Every surface stays its own surface in the same order; the BD22 meshes animate as rigid surfaces
  (measured: worst residual 0.035 units), so each surface's cubes follow its own rigid move, frame by frame, from the frame
  where the gun lies most nearly along x (the cube grid runs along the gun). A non-rigid surface is kept as it is.
- The twin lies where the original lies and moves as it moves, so the reload rows (rsr / rsb / rsp / rsm) hold unchanged.
- Drawn by A_ChangeModel (zscript/gnrc/gunlook.zs, RSQGW_GunLook, in MAPINFO's handler list): MODEL only, never the skin,
  so the per-surface skins that hide parts in the reload blocks (rsr_clear) keep working. For that:
  - each gun mesh gets its own model slot in every block that draws it (gunlook.assign: the lowest slot no actor drawing it
    uses for anything else; GNRC: slots 0-6, 8, 9), so one override never reaches another model of the same actor;
  - the twin reads the gun's own texture: GNRC's colours are a strip of 4x4 cells added under it, and the original mesh's
    texture coordinates are scaled to keep reading its own part (t * H / (H + strip)); tiny textures are enlarged first.
  - gunlook.json (models/rsqgw/cube/) records what was done; a rerun undoes it first (idempotent).
- DECIDED 2026-12-17 (not the owner's call, noted for him): each twin is kept to 1.5 million vertex records (faces x 4 x
  animation frames). At 2 mm everywhere the set came to 100 million records (about 3 GB of model data): an animated MD3
  stores every vertex in every frame. A gun over the budget is rebuilt with larger cubes: Beretta 2.0 mm, M203 2.2,
  Minigun 2.9, Riot Shotgun 3.9, Double-Barrel 4.4, Assault Rifle 5.0, Plasma 5.1, BFG 5.4, Rocket Launcher 6.8 (the
  rounds and the ammo box 2.0). Twins total 117 MB unpacked before the per-gun colour fixes; README has the table.
- Look notes: some camo-like speckle stays on the Beretta and green flecks on the Plasma Rifle (the textures' own noise,
  snapped to GNRC's few colours). Render: docs/gunlook_cube_guns.png (tools: /tmp-style twinview, frame 'rest').
- MAIN HAND AND OFF HAND ALWAYS IN THE SAME LOOK (owner 2026-12-17): the look is the player's (rsqgw_gun_look is a user
  cvar), and RSQGW_GunLook.WorldTick puts that one look, every tic it changes, on everything of that player's that draws a
  gun mesh: the guns in the inventory, the off-hand copies (RSQ_Off_RSQGW_ARifle / Beretta / DoubleSG / PlasRifle /
  Riotgun), every psprite caller (both hands' layers), and the held parts RSQ_Hands draws (magazines, rounds, shells).
  Parts spawned in the world (RSR_GunParts, RSR_DroppedMag, RSB_GunParts, RSB_Round, RSM_SpentCase, RSP_DroppedShell)
  take the look of the player who spawned them (target / master, else the first player) in WorldThingSpawned.
  One table (gunlook_table.zs, generated) lists every class and slot; there is no per-hand switch to drift apart.
- Scope glass: a surface skinned with scope_glass stays the original surface in the twin (the live scope swaps that
  surface's skin for its camera picture, which needs the surface's own texture coordinates), gets no colour strip and
  no scaled coordinates; rsq/scope_real.zs asks RSQGW_GunLookTable.GlassSlot for the gun's slot (it used slot 0).
  GNRC has no scope glass, so this is empty here; WoS's Nova Rifle has one.
- The Chainsaw, the fists and the grenade are not twinned (not guns; their chain and fingers do not move rigidly).

## Menu audit (2026-12-17)
- Every row on every page has a "// tip:" line (rstips: 0 untipped).
- 49 cvars have no row, on purpose: 41 are the basics' grenade and barrel package (gnrcb_gn_*, a pinned copy of RSQ
  Grenade's, whose own menu has them when RSQ Grenade is loaded); 8 are internal (rsq_punch, rsq_ballistics_cfg,
  rsq_switch_log, rsr_eat_grip, rsr_grab_buttons, rsr_grip_keys, rsr_magrelease, rsm_ammo: markers, logs, button masks).

## RSQ Wheel (owner 2026-12-17: every weapon must appear in it)
- Checked statically: every gun has a slot (Weapon.SlotNumber 1-7) and a spawn sprite with an image (the voxel-bound
  frames have plain twin sprites, TEXTURES.rsqvox); the knuckles are the fist. Gun Look changes no icon or sprite.
- Not run yet (rig): Wheel loaded, every gun given, wr_ring_layout 0, wr_subcards_max 99, wr_debug 1, wr_toggle_main,
  then "WR open tN: K cards" must show K = 10 (9 guns + the fist).

## Waiting for the owner's permission (rig): the exact commands
    cd /home/claude/rsq_gnrc_reloaded
    export RSQGW_BD22VR=/home/claude/presidentkoopa/rsq_brutaldoom_reloaded RSQ_RIG=/home/claude/rsq_ubqseries/weaponsets/rigws WS_IWAD=/home/claude/gamedata/doom2.wad
    python3 tools/compile_check.py out/tree      # one launch: the tree compiles and loads
    python3 tools/suite.py                       # the suite: one launch per weapon, writes out/suite.json on a pass
  then pack the passed tree (out/tree.sha256 holds its hash; build.py's pack() and to_folder()):
    python3 -c "import sys; sys.path[:0]=['tools','tools/lib']; import json, build; S=json.load(open('out/suite.json')); fp=open('out/tree.sha256').read().strip(); assert S['passed'] and S['tree']==fp; build.pack('out/GNRC_Reloaded_1.0.pk3'); build.to_folder()"
  A full rebuild from inputs (python3 tools/inputs_from_pack.py /tmp/gnrc_in; RSQGW_INPUTS=/tmp/gnrc_in python3 tools/build.py)
  runs tools/gunlook.py too (about 40 minutes beside other work); it has not been run.

## Older notes
History is in git log (2026-12-16 kick, sounds, dual defaults; 2026-12-15 tooltip panel; 0.9.3 grenade throw).
