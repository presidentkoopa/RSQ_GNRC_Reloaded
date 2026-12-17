"""GNRC's own table for tools/gunlook.py: each gun mesh, its real length (cm, the cube size's scale) and the GNRC voxel pack
pickup its colours come from."""
PREFIX = 'RSQGW'
ZDIR = 'zscript/gnrc'
GUNS = {
    'models/bd/BrutalPistol/BrutalPistol.md3': (21.7, 'voxels/PISTA.kvx'),
    'models/bd/Rifle/Rifle.md3':               (84.0, 'voxels/RIFLA.kvx'),
    'models/bd/Rifle/M203.md3':                (38.0, 'voxels/RIFLA.kvx'),
    'models/bd/Rifle/m203_round.md3':          (10.0, 'voxels/RIFLA.kvx'),
    'models/bd/Rifle/m203_spent.md3':          (6.0, 'voxels/RIFLA.kvx'),
    'models/bd/ShotGun/Shotgun.md3':           (100.0, 'voxels/RIOBA.kvx'),
    'models/bd/SSG/SSG.md3':                   (70.0, 'voxels/DBBLA.kvx'),
    'models/bd/Minigun/Minigun.md3':           (80.0, 'voxels/MNIGA.dat'),
    'models/bd/Minigun/Minigun_rsr.md3':       (80.0, 'voxels/MNIGA.dat'),
    'models/rsqgw/ammobox/ammobox.md3':        (25.0, 'voxels/AMMOA.kvx'),
    'models/bd/Plasma_Gun/Plasma.md3':         (75.0, 'voxels/PLASA.kvx'),
    'models/bd/RPG/RPG.md3':                   (95.0, 'voxels/LAWNA.kvx'),
    'models/bd/BFG/BFG.md3':                   (110.0, 'voxels/BFUGA.kvx'),
    # the rest of the arsenal in the Lego look (owner 2026-12-17: complete GNRC): the Chainsaw in GNRC's chainsaw voxel's
    # colours; the fists and the grenade have no GNRC voxel, so their colours are their own textures'
    'models/bd/Chain_saw/Chain_saw.md3':       (75.0, 'voxels/CSAWZ.kvx'),
    'models/bd/FIST/fistclosed.md3':           (30.0, 'models/bd/FIST/fist.png'),
    'models/bd/Grenade/nade.md3':              (10.0, 'models/bd/Grenade/nade.png'),
    'models/rsqgn/nade.md3':                   (10.0, 'models/rsqgn/nade.png'),	# the set's own grenade weapon and the thrown one
}
