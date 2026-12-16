import os

FORMULA = """SAME FACE, EVERY SCENE
FACE LOCK (paste verbatim, never reword): Mara Voss, 38, almond brown eyes, slate-gray scar through left brow to temple, cropped black pixie cut, silver ring in left nostril, thin lips, high cheekbones, pale skin, freckles across nose.
STYLE+LIGHT LOCK: neo-noir teal/crimson/bone-white only; 50mm f/1.8 shallow depth; cool 3200K rim light upper right 45 degrees, warm amber fill lower left; high contrast, fine grain.
TEMPLATE: [FACE LOCK]+[STYLE+LIGHT LOCK], [POSE: three-quarter turn, eyes to camera], [WARDROBE: charcoal trench, silver buckles], [CAMERA: eye-level 50mm], [SCENE: rain-slick street, night]. Change only slots.
MARA x3: A) neon sign, trench closed, rain street. B) diner booth, crimson blouse, trench open, teal seats. C) rooftop dawn, bone turtleneck, walking to camera. Scar, ring, pixie, rim light identical.
CHECK pass/fail: scar+ring+pixie exact? rim upper-right cool, fill lower-left warm? palette teal/crimson/bone only? Any no: regenerate, never edit locks."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(FORMULA + "\n")


if __name__ == "__main__":
    main()
