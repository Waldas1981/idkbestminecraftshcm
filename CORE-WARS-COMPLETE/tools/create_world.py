#!/usr/bin/env python3
"""Build a Java 26.3 saves-folder world ZIP with Core Wars installed.

Requires: python -m pip install nbtlib
The archive contains one world directory; extract it into .minecraft/saves.
"""
from __future__ import annotations

import json
import shutil
import struct
import tempfile
import time
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

import nbtlib
from nbtlib import Byte, Compound, Double, Float, Int, List, Long, String

ROOT = Path(__file__).resolve().parents[1]
REPO = ROOT.parent
WORLD_NAME = "Core Wars Arena"
PACK_NAME = "CoreWarsWorld"
DATAPACK_SRC = ROOT / "Data-Pack"
OUTPUT = REPO / "Core-Wars-World.zip"
SEED = 2026121201


def nbt_string_list(values):
    return List[String]([String(v) for v in values])


def noise_dimension(kind: str, noise_settings: str, biome_source: Compound):
    return Compound({
        "type": String(kind),
        "generator": Compound({
            "type": String("minecraft:noise"),
            "settings": String(noise_settings),
            "biome_source": biome_source,
        }),
    })


def flat_overworld():
    layers = List[Compound]([
        Compound({"height": Int(1), "block": String("minecraft:bedrock")}),
        Compound({"height": Int(2), "block": String("minecraft:dirt")}),
        Compound({"height": Int(1), "block": String("minecraft:grass_block")}),
    ])
    return Compound({
        "type": String("minecraft:flat"),
        "settings": Compound({
            "biome": String("minecraft:plains"),
            "features": Byte(0),
            "lakes": Byte(0),
            "layers": layers,
            "structure_overrides": nbt_string_list([]),
        }),
    })


def level_data():
    dimensions = Compound({
        "minecraft:overworld": Compound({"type": String("minecraft:overworld"), "generator": flat_overworld()}),
        "minecraft:the_nether": noise_dimension("minecraft:the_nether", "minecraft:nether", Compound({
            "type": String("minecraft:multi_noise"), "preset": String("minecraft:nether")
        })),
        "minecraft:the_end": noise_dimension("minecraft:the_end", "minecraft:end", Compound({
            "type": String("minecraft:the_end")
        })),
    })
    data = Compound({
        "DataVersion": Int(5023),
        "Version": Compound({"Id": Int(5023), "Name": String("26.3"), "Snapshot": Byte(0)}),
        "LevelName": String(WORLD_NAME),
        "GameType": Int(1),
        "SpawnX": Int(102), "SpawnY": Int(79), "SpawnZ": Int(32),
        "SpawnAngle": Float(0.0),
        "LastPlayed": Long(int(time.time() * 1000)),
        "Time": Long(0), "DayTime": Long(6000),
        "SizeOnDisk": Long(0),
        "initialized": Byte(1),
        "allowCommands": Byte(1),
        "hardcore": Byte(0),
        "Difficulty": Byte(1),
        "DifficultyLocked": Byte(0),
        "MapFeatures": Byte(1),
        "WasModded": Byte(0),
        "clearWeatherTime": Int(0), "rainTime": Int(0), "raining": Byte(0),
        "thunderTime": Int(0), "thundering": Byte(0),
        "BorderCenterX": Double(0.0), "BorderCenterZ": Double(0.0),
        "BorderSize": Double(59999968.0), "BorderSizeLerpTarget": Double(59999968.0),
        "BorderSizeLerpTime": Long(0), "BorderSafeZone": Double(5.0),
        "BorderWarningBlocks": Double(5.0), "BorderWarningTime": Double(15.0),
        "DataPacks": Compound({
            "Enabled": nbt_string_list(["vanilla", f"file/{PACK_NAME}"]),
            "Disabled": nbt_string_list([]),
        }),
        "GameRules": Compound({
            "doDaylightCycle": String("false"),
            "doWeatherCycle": String("false"),
            "keepInventory": String("true"),
            "doMobSpawning": String("true"),
            "mobGriefing": String("false"),
            "commandBlockOutput": String("false"),
            "sendCommandFeedback": String("true"),
            "reducedDebugInfo": String("false"),
            "doImmediateRespawn": String("false"),
            "spawnRadius": String("0"),
        }),
        "WorldGenSettings": Compound({
            "bonus_chest": Byte(0),
            "seed": Long(SEED),
            "generate_features": Byte(1),
            "dimensions": dimensions,
        }),
    })
    # Store the same version in the normal world Data compound and at the root as
    # a compatibility mirror; consumers can still read the conventional nested tag.
    return nbtlib.File({"DataVersion": Int(5023), "Data": data}, root_name="")


def main():
    if not DATAPACK_SRC.is_dir():
        raise SystemExit(f"Datapack source missing: {DATAPACK_SRC}")
    with tempfile.TemporaryDirectory(prefix="corewars-world-") as tmp:
        staging = Path(tmp) / WORLD_NAME
        pack = staging / "datapacks" / PACK_NAME
        staging.mkdir(parents=True)
        # Create the standard Java save tree up front so the extracted folder looks
        # like a normal initialized world, before Minecraft's first save cycle.
        directories = [
            "data", "datapacks", "dimensions", "entities", "poi", "playerdata",
            "players", "region", "stats", "advancements",
            "dimensions/minecraft/the_nether/entities",
            "dimensions/minecraft/the_nether/poi",
            "dimensions/minecraft/the_nether/region",
            "dimensions/minecraft/the_end/entities",
            "dimensions/minecraft/the_end/poi",
            "dimensions/minecraft/the_end/region",
        ]
        for rel in directories:
            (staging / rel).mkdir(parents=True, exist_ok=True)
        shutil.copytree(DATAPACK_SRC, pack)
        shutil.copy2(ROOT / "Resource-Pack/pack.png", staging / "icon.png")

        # This world-specific load hook builds the lobby once. The regular datapack
        # remains suitable for installation in an existing world without a forced lobby.
        load_tag = pack / "data/minecraft/tags/function/load.json"
        tag = json.loads(load_tag.read_text(encoding="utf-8"))
        if "corewars:world_setup" not in tag["values"]:
            tag["values"].append("corewars:world_setup")
        load_tag.write_text(json.dumps(tag, indent=2) + "\n", encoding="utf-8")
        level_path = staging / "level.dat"
        level_data().save(level_path, gzipped=True)
        check = nbtlib.load(level_path)
        assert int(check["DataVersion"]) == 5023
        assert int(check["Data"]["DataVersion"]) == 5023
        assert int(check["Data"]["Version"]["Id"]) == 5023
        shutil.copy2(level_path, staging / "level.dat_old")
        (staging / "session.lock").write_bytes(struct.pack(">q", int(time.time() * 1000)))

        OUTPUT.parent.mkdir(parents=True, exist_ok=True)
        with ZipFile(OUTPUT, "w", ZIP_DEFLATED, compresslevel=9) as archive:
            archive.writestr(f"{WORLD_NAME}/", "")
            for path in sorted(staging.rglob("*")):
                arcname = (Path(WORLD_NAME) / path.relative_to(staging)).as_posix()
                if path.is_dir():
                    archive.writestr(arcname.rstrip("/") + "/", "")
                elif path.is_file():
                    archive.write(path, arcname)
            if archive.testzip():
                raise RuntimeError("world ZIP failed CRC validation")
    print(f"Created {OUTPUT} ({OUTPUT.stat().st_size:,} bytes). Extract the '{WORLD_NAME}' folder into .minecraft/saves.")


if __name__ == "__main__":
    main()
