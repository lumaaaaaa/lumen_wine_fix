# lumen_wine_fix

This repository contains a script to apply a patch to `Lumen.exe` version 2.3.0.579 to allow it to work under WINE. Lumen is a desktop application that allows for the processing of raw image files taken with the [Light L16](https://github.com/helloavo/Light-L16-Archive) camera.

## Usage

```bash
python patch_lumen.py <original_lumen.exe> <output_patched.exe>
```

After that, you should be able to launch the output file with WINE.

## Patch

I noticed Lumen was crashing at 0x140009983, with the enclosing function being at 0x140009920. This function is xref'd from a few different places, so the simplest patch was to replace the first instruction in the function with a `ret`. Surprisingly, this didn't result in a crash or loss of functionality (to my knowledge).
