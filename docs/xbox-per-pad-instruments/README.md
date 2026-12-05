# Xbox: per-pad instruments

Lets each plain Xbox pad (up to 4) be Default, Guitar or Drums at the same time, next to a real guitar and a USB mic.
Tested on a modded Xbox 360 with 4 pads. Needs BOTH parts below.

## 1. Scripts (in this branch)
- `_ark/config/joypad.dta`: `analog0`..`analog3` entries in `controller_mapping` and `instrument_mapping` (copies of `analog`).
- `_ark/ui/ultimate_funcs.dta`: `set_cnt_type analog X` also sets the four per-pad entries.
- `_ark/ui/overshell.dta` + `_ark/ulti/locale/locale_mod.dta`: menu entries "Controller 1..4".

## 2. Executable patch (this branch replaces `_build/xbox/default.xex` with the patched copy)
The game picks a pad's input class and instrument from its *pad type name* (`analog` for a plain Xbox pad). The user object's own
type (`set_controller_type`) is not used for that, which is why script-only attempts did nothing. The patch wraps the two places that ask
`sub_823D9B18` for the type name (0x8225C7B0 and 0x82260F6C): for `analog` in pad slots 0-3 it returns `analog0`..`analog3` instead.
The new code sits in 476 bytes of executable padding at 0x829D6430. See `tools/patch_v2_listing.txt` for every changed word.

`_build_xbox.py` only builds the ark files; it does not touch `default.xex`, so the patched xex committed here is used as is.
To rebuild it from your own copy of the game:
1. Unpack the xex's base file with xextool to get `default.exe`; make a copy of the xex unencrypted and uncompressed.
2. Edit `SRC` at the top of `tools/build_v2.py` to point at `default.exe`, run it: it writes `default_patched_v2.exe`.
3. `python tools/apply_patch_to_xex.py default.exe default_patched_v2.exe your.xex out.xex`
   (refuses to write unless every site is found exactly once with the expected bytes).
Addresses are for the game build this repo's `_build/xbox/default.xex` was made from. Keep the original disc copy and a backup of your xex.

## How it behaves
- Menu: Controller N cycles Default -> Guitar -> Drums. N is the physical pad slot, so a real guitar in an earlier port shifts the numbers.
- A pad that already joined may need to rejoin for a change to apply. Choices are not saved between sessions yet.
- Constants: kControllerDrum=0, kControllerGuitar=1, kControllerVocals=2, kControllerNone=3.
