import sys
import shutil

# patch offset = 0x400 + (0x140009920 - 0x140001000) = 0x8D20
PATCH_OFFSET = 0x8D20
PATCH_BYTES = bytes([
    0xC3,  # ret
    0x90,  # nop
    0x90,  # nop
    0x90,  # nop
    0x90,  # nop
])

# mov [rsp-8+arg_0], rcx
ORIGINAL_BYTES = bytes([
    0x48, 
    0x89,
    0x4C,
    0x24,
    0x08,
])

def main():
    if len(sys.argv) != 3:
        print(f"[i] usage: {sys.argv[0]} <original_lumen.exe> <output_patched.exe>")
        sys.exit(1)

    input_file = sys.argv[1]
    output_file = sys.argv[2]

    # copy in to out
    shutil.copy2(input_file, output_file)

    with open(output_file, 'r+b') as f:
        f.seek(PATCH_OFFSET)
        current_bytes = f.read(len(ORIGINAL_BYTES))
        
        if current_bytes == ORIGINAL_BYTES:
            print(f"[i] bytes at offset 0x{PATCH_OFFSET:X} match expected pattern")
        elif current_bytes[:1] == b'\xC3':
            print(f"[!] file appears to already be patched!")
            sys.exit(0)
        else:
            print(f"[!] error: bytes at offset 0x{PATCH_OFFSET:X} do not match expected for Lumen version 2.3.0.579")
            print(f"    expected: {ORIGINAL_BYTES.hex()}")
            print(f"    actual:    {current_bytes.hex()}")
            sys.exit(1)

        # patch output
        f.seek(PATCH_OFFSET)
        f.write(PATCH_BYTES)
        print(f"[i] patched {len(PATCH_BYTES)} bytes at offset 0x{PATCH_OFFSET:X}")
        print(f"[i] wrote to: {output_file}. see ya!")

if __name__ == '__main__':
    main()
