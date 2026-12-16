import os

FORMULA = """SAME FACE, EVERY SCENE — reusable formula
FACE LOCK (never reword): Mara Voss, 38, almond brown eyes, slate-gray scar through left brow to temple, cropped black pixie cut, silver ring in left nostril, thin lips, high cheekbones, pale skin, freckles across the nose bridge.
STYLE+LIGHT LOCK: neo-noir palette teal/crimson/bone-white only; 50mm f/1.8, shallow depth; cool 3200K rim light from upper right at 45 degrees, warm amber fill from lower left; high contrast, fine film grain.
TEMPLATE: [FACE LOCK] + [STYLE+LIGHT LOCK], [POSE: three-quarter turn, eyes to camera], [WARDROBE: charcoal trench, silver buckles], [CAMERA: eye-level 50mm portrait], [SCENE: rain-slick street, night]. Swap only bracketed slots; locks stay verbatim.
MARA IN 3 SCENES: A) under a flickering neon sign, trench closed, rain street. B) diner booth, crimson blouse under open trench, hands clasped, teal upholstery. C) rooftop at dawn, bone-white turtleneck, trench open, walking to camera. Scar, ring, pixie, rim light identical in all three.
CHECKLIST pass/fail: scar+ring+pixie exact? rim still upper-right cool, fill lower-left warm? palette only teal/crimson/bone? Any no = regenerate; never fix by editing the locks."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(FORMULA + "\n")


if __name__ == "__main__":
    main()
