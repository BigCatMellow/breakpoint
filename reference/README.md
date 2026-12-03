# Development reference shelf

These resources support the independent patrol and marker projects. They are
reference material, not installed mods or active project dependencies. Nothing
here has been built, loaded into the game or validated on the target installation.

## Copied with explicit redistribution permission

[GRB-DLSS snapshot](vendor/grb-dlss/) — 19 upstream text/source files, unchanged,
from [umairBinMohammad/grb-dlss at fb542e3](https://github.com/umairBinMohammad/grb-dlss/tree/fb542e3900e94d55f995bb85e67cd95bbee3a599),
plus the separately sourced font license below. Retrieved 2026-12-03. The pinned
commit is a development snapshot, not a tested release or a recommended installation.

The author's [MIT license](vendor/grb-dlss/LICENSE) permits copying and redistribution
with its copyright and permission notice retained. The generated DejaVu font data
in `src/font.h` has a separate Bitstream Vera / DejaVu license, so the full upstream
[font notices](vendor/grb-dlss/LICENSE-DejaVu.txt) accompany it. See
[third-party notices](../THIRD_PARTY_NOTICES.md) and the
[file provenance manifest](vendor/manifest.json). No NVIDIA DLLs, SDK packages,
game binaries, releases, extracted game records or third-party mod archives are included.

### Start here

| Local resource | Relevant questions for our work | Limits |
| --- | --- | --- |
| [dllmain.cpp](vendor/grb-dlss/src/dllmain.cpp) and [exports.def](vendor/grb-dlss/src/exports.def) | How does this mod forward DirectInput exports, initialize logging/configuration and start its bootstrap? | Mod-specific entry point, not a gameplay SDK. Do not copy runtime behavior into our mod without adaptation and review. |
| [log_config.cpp](vendor/grb-dlss/src/log_config.cpp) and [config](vendor/grb-dlss/config/GRB_DLSS.ini) | How are logging and typed INI values handled? | Settings are for this renderer; they are not patrol or marker controls. |
| [overlay.cpp](vendor/grb-dlss/src/overlay.cpp) | How are a DX11 menu, input capture and hook re-entry handled? | Rendering infrastructure only; no confirmed actor enumeration, identification event or per-enemy expiry API. |
| [common.h](vendor/grb-dlss/src/common.h) | How are shared configuration and module interfaces organized? | Interfaces belong to this source snapshot. |
| [mod.cpp](vendor/grb-dlss/src/mod.cpp), [shaders.h](vendor/grb-dlss/src/shaders.h), [ngx.cpp](vendor/grb-dlss/src/ngx.cpp), [ngx.h](vendor/grb-dlss/src/ngx.h) | Additional context for the complete source and its rendering hooks | DLSS implementation is outside our patrol/marker objectives; no graphics feature is being adopted. |
| [probe.cpp](vendor/grb-dlss/src/probe.cpp), [renderscale.cpp](vendor/grb-dlss/src/renderscale.cpp), [slcam.cpp](vendor/grb-dlss/src/slcam.cpp), [vtidx.c](vendor/grb-dlss/src/vtidx.c) | Offline examples of renderer investigation and version-sensitive assumptions | Not approved tools to run on the game; addresses/signatures are not patrol or marker evidence. |
| [Original README](vendor/grb-dlss/README.md) and [build script](vendor/grb-dlss/build.sh) | Preserve upstream context and build description | Original release/issue links are relative to the upstream repo; follow them there. The build script was copied, not executed. |

The intended reuse is learning and, if justified later, narrowly adapted licensed
infrastructure. Preserve attribution on derivatives. None of this establishes that
our marker or patrol mod can use the same hooks or supports the same game build.

## Linked references — no redistribution grant located in reviewed material

A public GitHub repository is not itself a license. For the following resources,
no license/notice file appeared in the reviewed repository root, and no relevant
redistribution grant was found in the reviewed README. This is a bounded check,
not a claim that every nested file has no license. Their contents are not copied
here. Links and our existing original research notes remain usable references.

| Resource and reviewed revision | What to consult | Copy status |
| --- | --- | --- |
| [GRB Modding Knowledgebase](https://github.com/dataterminals/grb-modding-knowledgebase/tree/6ab413bfe34e697f59ffa8bd30f44a1469262539) | [AI/database research](https://github.com/dataterminals/grb-modding-knowledgebase/blob/6ab413bfe34e697f59ffa8bd30f44a1469262539/docs/14-ai-and-npc-behaviour.md), [record catalog](https://github.com/dataterminals/grb-modding-knowledgebase/blob/6ab413bfe34e697f59ffa8bd30f44a1469262539/reference/ai-db-records.md), [archive loading](https://github.com/dataterminals/grb-modding-knowledgebase/blob/6ab413bfe34e697f59ffa8bd30f44a1469262539/docs/06-game-load-and-reassembly.md), [inspection tools](https://github.com/dataterminals/grb-modding-knowledgebase/tree/6ab413bfe34e697f59ffa8bd30f44a1469262539/tools) | Link only. Our collectors use a separately obtained and reviewed checkout. |
| [AnvilToolkit Resources](https://github.com/Kamzik123/AnvilToolkit-Resources/tree/514705845baeb7df99b2e8d51441ae10600b9631) | Official [wiki](https://github.com/Kamzik123/AnvilToolkit-Resources/wiki) and file lists in the pinned tree | Link only; not AnvilToolkit's application source. Avoid bulk-copying asset lists/maps without checking the relevant rights. |
| [AnvilToolkit-MCP](https://github.com/CorsarianSeaDog/AnvilToolkit-MCP/tree/91ec041892b98bac69db040633215e6d0193e09a) | README and source as a conceptual ATK automation lead | Link only. Targets Black Flag Resynced, not verified Breakpoint DB support. |

[Priler GRB Tweaks](https://www.nexusmods.com/ghostreconbreakpoint/mods/2032),
[Fear the Radio](https://www.nexusmods.com/ghostreconbreakpoint/mods/1102),
[Going Hunting](https://www.nexusmods.com/ghostreconbreakpoint/mods/1491),
[Plugin Loader](https://www.nexusmods.com/ghostreconbreakpoint/mods/2213),
[Redactive](https://www.nexusmods.com/ghostreconbreakpoint/mods/2258) and
[Fear the Audio](https://www.nexusmods.com/ghostreconbreakpoint/mods/2293)
remain linked investigation leads. No public source repository was confirmed in
the preceding targeted searches. No packages or assets from them were copied.

## Integrity and updates

From repository root, check all 20 copied files against their recorded SHA-256,
Git blob SHA-1 and sizes, and confirm that no unlisted file was added:

```bash
python3 tools/reference_check.py
```

This performs read-only integrity checks, not a license judgment, build test or
runtime safety review. To update, review upstream changes and licenses first,
choose an immutable commit, copy exact files and record new hashes/provenance.
Keep upstream files unedited; put project-specific observations outside the
snapshot. Do not execute copied scripts merely to validate the reference shelf.

Verification on 2026-12-03: all 20 files matched the manifest. Independent review
passed and checked rejection of changed, extra, missing, traversal and symlinked
inputs on temporary copies. Upstream bytes were checked against GitHub blob IDs
during collection; the reviewer independently checked local manifest consistency.
The copied DejaVu notice retains one upstream trailing space to preserve its exact
hash; whitespace checks for original project changes exclude the immutable snapshot.
