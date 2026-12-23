# main.py for santal 33 entry
import os

TEXT = "Santal 33 Inspired Kitchen Recipe\n100 gram batch:\n- Sandalwood fragrance oil: 8.0 g\n- Perfumer's alcohol: 81.5 g\n- Iris accord: 2.5 g\n- Leather accord: 2.0 g\n- Violet accord: 1.5 g\n- Ambrox accord: 1.5 g\n- Papyrus accord: 1.0 g\n- Cedarwood essential oil: 1.5 g\n- Cardamom essential oil: 0.5 g\nTotal: 100.0 g\n\nSteps:\n1. Weigh all fragrance oils into a clean glass jar.\n2. Add the perfumer's alcohol last.\n3. Stir gently with a clean spoon until combined.\n4. Secure the lid tightly.\n5. Place in a dark, cool area for 14 to 21 days.\n6. Shake the jar gently every few days.\n7. Strain the liquid through a coffee filter.\n8. Pour into a clean travel spray bottle.\n\nPatch test: Apply a small amount to your inner elbow. Wait 24 hours. If you notice redness or itching, do not use it on larger areas. Keep away from open flames and eyes. This is a beginner DIY inspired by Santal 33, not a clone."

content = ''.join([TEXT, chr(10)])
if not (1 <= len(content) <= 1000 and content.strip()):
    raise ValueError("content validation failed")

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
path = os.path.join(out_dir, "entry.txt")
os.makedirs(out_dir, exist_ok=True)
with open(path, "wb") as f:
    f.write(content.encode("utf-8"))
if os.path.abspath(out_dir) != os.path.abspath("/output"):
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "wb") as f:
            f.write(content.encode("utf-8"))
    except Exception:
        pass
print(path, len(content))
