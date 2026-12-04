# Actor composition, AI and reinforcement research

## Useful new cross-project relationship

UPSTREAM STATIC at pinned revision: TGT_* spawn descriptors reference SC_TGT_* soldier or civilian configs. A soldier config has a 13-byte prefix and 45 tagged ten-byte slots (463 bytes total). Tags distinguish reference and empty slots; payload handle offsets are 15 + 10*k. The configuration selects multiple behavior presets rather than containing all behavior values. These layouts must be reproduced locally before editing. A formation membership edit is distinct from changing an NPC's behavior or a shared preset.

| Payload handle offset | Referenced family (upstream static) |
| --- | --- |
| 15 | DBNpcGeneralConfig |
| 25 | DBNpcHealth |
| 75 | DBAICheatConfig |
| 155 | DBSoldierSoundDetectionConfig |
| 165 | DBSoldierVisualDetectionConfig |
| 355 | DBAIRadioCallConfig |

Other slots select movement, cover, investigation, weapons, reaction, confidence and marking. Trace reverse owners before modifying a shared preset. Upstream reports two byte-identical NoCheat instances with distinct owners, one shared by hundreds of civilian/soldier configs. Identity matters even when values match. A name is not a runtime behavior proof.

## Seed catalog (upstream record families)

| Area | Candidate families | What remains unknown |
| --- | --- | --- |
| Sight/hearing | DBSoldierVisualDetectionConfig (525 B), DBSoldierSoundDetectionConfig (303 B), DBNpcPerceptionConfig | Units, sound classes, alert bands, active presets |
| Search | DBSoldierInvestigateSearch, DBAIChaseConfig, DBBushSearch | Search duration, last-known-position transitions |
| Combat | DBCoverSearch, DBAIAssaultConfig, DBSoldierAimingModifierConfig | Actual cover and aggression selection |
| Alert | DBAIConfidenceConfig, DBAIReactionConfig, DBFeedbackAlertStateSettings | State machine and cross-actor propagation |
| Backup | DBAIRadioCallConfig, DBHunt, WaveSetting_Hunt_* | Which caller roles activate which schedules |
| Drones | DBDroidConfig and DBAutonomousElement families | Separate behavior and lifecycle routes |

Upstream inventory covers 217 AI-related named types (2,674 instances) on its base data; consult the full [catalog](https://github.com/dataterminals/grb-modding-knowledgebase/blob/6ab413bfe34e697f59ffa8bd30f44a1469262539/reference/ai-db-records.md) rather than copying it. [Upstream section 10](https://github.com/dataterminals/grb-modding-knowledgebase/blob/6ab413bfe34e697f59ffa8bd30f44a1469262539/docs/14-ai-and-npc-behaviour.md#10-worked-example-3--which-cheat-config-an-npc-actually-gets) describes the slot layout. Upstream reports 229 of 237 soldier configs use NoCall, suggesting dedicated caller roles; static selection does not prove a role can radio just by repointing a config.

## Research method and scope

Use same-type variants and null presets as differential probes. Fixed sizes help alignment but do not establish field semantics; record identity bytes are not parameters. Compare owner sets and preserve unknown data. For any prospective experiment, predict one gameplay effect, isolate a single controlled variable, preserve a comparison and use solo PvE. Do not change health, aiming, density or difficulty to manufacture a patrol result.

The sound-contact concept is not the same as NPC detection of the player. Fear the Audio's author-reported enemy suspicion behavior cannot establish a player-facing audible-contact interface. See [marker investigation 04](../docs/marker-investigation-04.md). No third module implementation is authorized here.
