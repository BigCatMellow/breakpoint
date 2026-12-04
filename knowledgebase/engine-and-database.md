# Engine, archive and gameplay database

## Layer model

Anvil/Scimitar engine consumes indexed forge archives. A forge entry contains a compressed resource container; gameplay DB records are resources in one such entry. World cells and Phoenix UI resources are other archive resources, not necessarily descendants of that gameplay DB. The engine's runtime selection of records, actor objects and UI bindings is a separate layer. Static references are evidence of relationships, not execution order.

| Layer | Evidence / limits |
| --- | --- |
| Forge | LOCAL STATIC: entry 0x104634f921 in base DataPC and DataPC_patch_01; 27 top-level forges inspected. Patch overrides whole entry. No higher numbered top-level patch observed at that inspection. |
| DB | LOCAL STATIC: 61,426 base and 61,462 patch records, complete walks. Analytical union is not a runtime inheritance model. |
| Record | UPSTREAM STATIC: type ID, payload length, name length, name, variable FileHeader, payload; ClassID begins payload. Unnamed records and extended headers exist. |
| Runtime | UNKNOWN: live resolver/loader redirects and selected world encounter. Build 25349072 and Vulkan were recorded; recheck current state. |

## Serialization findings

LOCAL STATIC/OFFLINE, [patrol development](../docs/patrol-development.md): patch DB metadata has a 2-byte count followed by 14-byte rows, identity and framed length matching the files stream; confirm width on new builds rather than extrapolate. The counted registry is a separate resource (17-byte prefix, 10-byte slots); it contains references that are not all resolved, so rebuilding from parsed records would lose data. The compressed block checksum is Adler-32 of stored bytes with initial state zero, not the usual default. Original Mermaid SuperFast/Oodle encoding reproduced the recorded live DB entry exactly. Scratch archive append and rollback reproduced original SHA-256. These are format and integrity findings, not guarantees that newly allocated IDs work in-game.

Offsets in these notes are payload-relative unless a source explicitly says otherwise. Never confuse ATK unpacked-file offsets with payload offsets. Keep headers, names, IDs, unknown fields and unrelated resources unchanged. Compare full records and whole-container collisions against current-modded and verified-clean copies separately. A same-name or byte-matching handle alone does not establish ownership.

## New tool research lead

[Anvil Organizer](https://github.com/Marc1326/Anvil-Organizer) documents native Linux Breakpoint forge deployment and backup/restore; [project releases](https://github.com/Marc1326/Anvil-Organizer/releases) describe Breakpoint support. This is an upstream-reported alternative for packaging; its handling of Oodle DB decompression, per-record composition and our installed archive layout is UNKNOWN. Evaluate on synthetic or disposable scratch inputs first. [S0A Mod Manager](https://www.nexusmods.com/ghostreconbreakpoint/mods/2227) reports separate mod-folder forge deployment; verify precedence and same-entry collisions before considering it. Neither is selected or installed.

Sources: [pinned upstream AI/DB format](https://github.com/dataterminals/grb-modding-knowledgebase/blob/6ab413bfe34e697f59ffa8bd30f44a1469262539/docs/14-ai-and-npc-behaviour.md), [local collector](../tools/patrol_probe/README.md), [reference shelf](../reference/README.md). Preserve upstream licensing and provenance; no source copied here.
