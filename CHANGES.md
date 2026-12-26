# Archipelago for OpenTerrainGenerator 0.6 (Minecraft 26.4.1)

A port of the Archipelago v1.0 objects by EmptyStar from TerrainControl. The original files are in the history (`master`).

**Install:** copy `DimensionPresets/Archipelago` and `WorldPresets/Archipelago World.yaml` into the same folders in `config/OpenTerrainGenerator/`, then create a world with the type *Archipelago World*. To use the islands in a preset of your own, copy `DimensionPresets/Archipelago/Objects` into its `Objects` folder; the README describes the island classes and shapes.

## Objects
- All 243 objects are converted, with the filled islands and the development components. Only the block names changed. Positions, branches, chances and heights are untouched.

## Added by the port
**The original has no world, only objects. The world around them is not by EmptyStar:**

- `DimensionPresetConfig.ini` and one biome, `Archipelago`. The biome is empty air and places the four island classes from the README and the floating fragments.
- The chances are those EmptyStar gave the same objects in Asunder: large 1.5, medium 1.0, small 0.75, tiny 4.0, fragments 40.
- The world is 0 to 255 blocks high, the range the islands were made for. There is no bedrock, and falling off means the void.
- There are no trees, plants, ores, structures or mobs.

## Converting again
`scripts/convert.py` makes everything in `DimensionPresets/Archipelago` from a checkout of `master`; its header has the usage.
