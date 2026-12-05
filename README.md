# The Beatles Rock Band Ultimate

Join the ultimate mods [Discord server](https://discord.gg/ht7XUfBXdB)

## Description

A mod for The Beatles Rock Band on every platform that makes the game more much enjoyable

## Additions
* Saved settings (PS3 and Xbox 360 only)
* Removed strum limit
* Adjustible song and track speeds
* Adjustible venue FPS (PS3 and Xbox 360 only)
* Gold Stars earnable on any dificulty
* Toggleable whammy pitch bending
* Custom highway, steak and overdrive textures
* Sync dificulty track speeds
* Calibration adjustible by 1ms increments
* Autoplay mode
* Theatre Mode
* Pad is Guitar/Drums (PS3, Xbox 360 and Dolphin only)
* Force Guitar/Drums (PS3 and Xbox 360 only)
* Can jump up or down 5 songs in song select with L/R dpad
* The End unlocked by default
* frameratetest playable
* frame_rate_screen accessible
* Song title always on modifier
* Black venue
* Free camera in autoplay/theatre mode
* Toggleable post proccessing
* Includes over 150 extra songs in the Wii version
* Autoplay in every game mode, with overdrive deploying during autoplay (this fork)
* Per-controller instrument choice for up to 4 plain Xbox 360 pads (this fork, Xbox 360 only)
* Adjustable overdrive deploy threshold in the mod menu (this fork)
* Autoplay plays hammer-ons/pull-offs without strumming (this fork)

## Changes in this fork

Branch: `autoplay-all-modes-and-per-pad-instruments`. Scripts are in `_ark/`. Only the Xbox 360 build has been tested (modded console).

### 1. Autoplay in all modes + overdrive during autoplay
* `_ark/ui/game.dta` (enter handler): `{beatmatch foreach_active_player $player {$player set_auto_play enable}}` now runs unconditionally. The original mode conditions were removed.
* `_ark/config/beatmatcher.dta` (`downbeat` callback): calls `deploy_if_possible` for every active player, so overdrive (Beatlemania) deploys during autoplay once energy reaches the threshold (stock `0.5`). It is skipped when `gamemode get online_play_required` is true.
* Online play: autoplay restrictions for online play were intentionally left in place (anti-cheat, desync risk).

### 2. Per-pad instrument choice (Xbox 360)
Each of up to 4 plain Xbox pads can be set to Default (vocals/mic path), Guitar, or Drums from the mod menu. Real guitars and the USB mic still work. Choices reset on restart.
* **Executable patch:** `_build/xbox/default.xex` is replaced with a patched executable (150 bytes changed vs the original). It makes the pad type lookups recognise per-slot pad symbols `analog0`-`analog3`, using a small code cave in `.text` padding. `_build_xbox.py` only builds ark files and does not rebuild the xex, so the patched xex is committed as a static file. Details, listing and rebuild tools: [docs/xbox-per-pad-instruments](docs/xbox-per-pad-instruments/README.md).
* `_ark/config/joypad.dta`: added `analog0`-`analog3` to `controller_mapping` (joypad) and `instrument_mapping` (default vocals).
* `_ark/ui/ultimate_funcs.dta`: `set_cnt_type` also updates `analog0`-`analog3` when given `analog`.
* `_ark/ui/overshell.dta`: new functions `ulti_pad_inst_label` and `ulti_cycle_pad_inst`, four menu rows ("Controller N: ...") and their `SELECT_MSG` cases in the controller menu.
* `_ark/ulti/locale/locale_mod.dta`: tokens `os_pad_inst1-4`, `os_pad_gtr1-4`, `os_pad_drm1-4`, `os_pad_voc1-4`, `os_pad_busy1-4`.

### 3. Overdrive threshold option
* Controller mod menu entry "Overdrive Threshold" cycles 10% / 25% / 50% (default) / 75% / 100%.
* `_ark/ulti/ulti_init.dta`: default `$od_thresh 0.5`.
* `_ark/ui/ultimate_funcs.dta`: new `apply_od_thresh` writes `$od_thresh` into `scoring.band_energy.deploy_threshold` (defined in `_ark/config/scoring.dta`); called from `modifier_funcs` at startup and when changed.
* `_ark/ui/ulti_settings_rw.dta`: saved/loaded as `overdrive_threshold` in `ulti_settings`.
* `_ark/ui/overshell.dta`: `ulti_od_label`, `ulti_cycle_od_thresh`, menu row and `SELECT_MSG` case; text tokens `os_odthr10/25/50/75/100` in `locale_mod.dta`.
* Tested on Xbox 360: changing the threshold in the menu works.

### Build dependency: buildark vendored
`dependencies/buildark/buildark.py` is now committed directly (copied from ultimate-mods-rb/buildark at commit `98a8a25`, the version the submodule was pinned to) instead of being a git submodule. A ZIP download or plain clone of this fork now has everything the `_build_*.py` scripts import. The `.gitmodules` file was removed.

### 4. Autoplay hammer-ons/pull-offs
`modifier_funcs` sets `$auto_hopos TRUE`, the script variable the engine's autoplay code reads. Makes autoplay play HOPO notes by fretting only instead of strumming them. Tested on Xbox 360 and working; remove that line to revert.

## Credit
This project is based off The Beatles Rock Band Deluxe which is a mod created by [Milohax](https://github.com/hmxmilohax) please check out their work this mod would not have happened if they didn't exist

and to the people that i borrowed customs from for wii :p

## Dependencies

[Mackiloha](https://github.com/PikminGuts92/Mackiloha)

[dtab](https://github.com/mtolly/dtab)
