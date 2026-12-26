#!/usr/bin/env python3
"""Converts the Archipelago objects (TerrainControl) to OpenTerrainGenerator 0.6 / Minecraft 26.4.1 and puts the
smallest world around them that OpenTerrainGenerator can load.

Usage: convert.py <checkout of master> <output repository>
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common_ini as C  # noqa: E402
from otgport import Objects, write_ini, write_notes  # noqa: E402

SRC, REPO = sys.argv[1:3]
OUT = os.path.join(REPO, 'DimensionPresets', 'Archipelago')

# The four classes the README offers, and the fragments, with the chances that Archipelago's author gave them in Asunder.
STRUCTURES = 'CustomStructure(island_large,1.5,island_medium,1.0,island_small,0.75,island_tiny,4.0,fragment,40.0)'
VOID = ', '.join(['-2048.0'] * 33)
BIOME = f"""ConfigVersion: 3
BiomeSize: 0
BiomeRarity: 100
BiomeMapColor: 0x7FB238
BiomeHeight: 0.1
IsleInBiomes:
BiomeVolatility: 0.1
SmoothRadius: 2
Volatility1: 1.0
Volatility2: 1.0
VolatilityWeight1: 0.0
VolatilityWeight2: 1.2
DisableBiomeHeight: true
CustomHeightControl: {VOID}
StoneBlock: minecraft:air
SurfaceBlock: minecraft:air
GroundBlock: minecraft:air
ReplacedBlocks: None
UseWorldWaterLevel: true
BiomeTemperature: 0.8
BiomeWetness: 0.4
StrongholdsEnabled: false
MineshaftType: disabled
BiomeType: OVERWORLD
{STRUCTURES}
"""


def main():
    os.makedirs(os.path.join(OUT, 'Biomes'), exist_ok=True)
    w = C.head('Archipelago', 'EmptyStar', 'Floating islands of many shapes and sizes above the void.', 'archipelago')
    w['BiomeMode'] = 'Normal'
    w['GenerationDepth'] = 10
    w['OldLandRarity'] = 'true'
    w['LandRarity'] = 100
    w['LandSize'] = 0
    w['LandFuzzy'] = 0
    C.oceans(w, 'Archipelago', 'Archipelago', '')
    w['FrozenOcean'] = 'false'
    w['RiversEnabled'] = 'false'
    w['DisableBedrock'] = 'true'
    w['WaterLevelMax'] = 0
    w['WaterLevelMin'] = 0
    for k in ('Villages', 'Mineshafts', 'Strongholds', 'RareBuildings', 'WoodlandsMansions', 'OceanMonuments',
              'NetherFortresses'):
        w[k + 'Enabled'] = 'false'
    w['CustomStructureType'] = 'BO3'
    w['UseOldBO3StructureRarity'] = 'true'
    w['MaximumCustomStructureRadius'] = 5
    w.update(C.NOT_IN_112)
    w['CavesEnabled'] = 'false'
    w['RavinesEnabled'] = 'false'
    C.height(w, 0, 256)
    write_ini(os.path.join(OUT, 'DimensionPresetConfig.ini'), w, ['BiomeGroup(Archipelago, 0, 100, Archipelago)'])
    with open(os.path.join(OUT, 'Biomes', 'Archipelago.bc'), 'w', encoding='utf-8', newline='\n') as f:
        f.write(BIOME)
    Objects(SRC).write(os.path.join(OUT, 'Objects'))
    write_notes(os.path.join(REPO, 'conversion-notes.txt'))


main()
