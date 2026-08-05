import os

assets_dir = r"C:\Users\dnjsf\.gemini\antigravity\scratch\life-four-cuts\assets"

files_to_check = [
    # Grid 2x2 Square (grid22)
    "grid22_deco_01.png", "grid22_deco_02.png", "grid22_deco_03.png", "grid22_deco_04.png", "grid22_deco_05.png",
    # Grid 2x2 Portrait (grid22v)
    "grid22v_deco_01.png", "grid22v_deco_02.png", "grid22v_deco_03.png", "grid22v_deco_04.png", "grid22v_deco_05.png",
    # Strip 3 Cut (strip3)
    "strip3_deco_01.png", "strip3_deco_02.png", "strip3_deco_03.png", "strip3_deco_04.png", "strip3_deco_05.png",
    # Strip 4 Cut (strip4)
    "strip4_deco_01.png", "strip4_deco_02.png", "strip4_deco_03.png", "strip4_deco_04.png", "strip4_deco_05.png"
]

all_exists = True
for f in files_to_check:
    path = os.path.join(assets_dir, f)
    if not os.path.exists(path):
        print(f"MISSING: {f}")
        all_exists = False

if all_exists:
    print(f"ALL 20 PNG OVERLAY FILES VERIFIED IN {assets_dir}!")
