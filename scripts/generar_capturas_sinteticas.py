"""Generate deterministic, clearly labelled GameSense HUD mockups for S3.

These original procedural illustrations are training/reference examples, not
screenshots captured from Free Fire, PUBG Mobile, or any other commercial game.
Replace or supplement them with real, consented gameplay screenshots when the
team can collect them.
"""

from pathlib import Path
import random

from PIL import Image, ImageDraw


ROOT = Path(__file__).resolve().parents[1]
SIZE = (320, 180)
START_INDEX = 1
END_INDEX = 30
HOLDOUT_COUNT = 10


def gradient(draw, top, bottom):
    width, height = SIZE
    for y in range(height):
        mix = y / max(1, height - 1)
        color = tuple(round(a * (1 - mix) + b * mix) for a, b in zip(top, bottom))
        draw.line((0, y, width, y), fill=color)


def landscape(draw, rng, ground, accent):
    width, height = SIZE
    ridge = rng.randint(78, 108)
    points = [(0, ridge)]
    x = 0
    while x < width:
        x += rng.randint(24, 54)
        points.append((min(x, width), rng.randint(ridge - 16, ridge + 17)))
    points.extend([(width, height), (0, height)])
    draw.polygon(points, fill=ground)
    for _ in range(24):
        x = rng.randint(0, width - 1)
        y = rng.randint(ridge + 8, height - 1)
        radius = rng.randint(1, 3)
        draw.ellipse((x, y, x + radius, y + radius), fill=accent)


def hud_header(draw, rng, color):
    draw.rounded_rectangle((8, 7, 93, 23), radius=3, fill=(10, 14, 20))
    draw.text((14, 10), f"338  |  MATCH {rng.randint(1, 99):02d}", fill=color)
    draw.rectangle((251, 8, 311, 30), fill=(12, 18, 25), outline=color, width=1)
    draw.text((258, 13), f"{rng.randint(1, 4)} / 4", fill=color)


def draw_victory(draw, rng):
    gradient(draw, (29, 51, 43), (65, 80, 35))
    landscape(draw, rng, (48, 70, 37), (105, 117, 45))
    hud_header(draw, rng, (222, 202, 100))
    x = rng.randint(18, 54)
    y = rng.randint(37, 51)
    draw.rounded_rectangle((x, y, 302, y + 79), radius=6, fill=(16, 21, 24), outline=(241, 190, 49), width=3)
    draw.rectangle((x + 2, y + 2, 300, y + 27), fill=(136, 98, 26))
    draw.text((x + 12, y + 8), "BOOYAH!  VICTORIA", fill=(255, 223, 78))
    draw.text((x + 12, y + 39), f"TOP 1  |  {rng.randint(4, 13)} ELIMINACIONES", fill=(243, 241, 220))
    draw.text((x + 12, y + 55), f"SUPERVIVENCIA {rng.randint(16, 30)} MIN", fill=(189, 205, 181))
    draw.rounded_rectangle((rng.randint(35, 82), 137, 286, 160), radius=4, fill=(33, 48, 31), outline=(187, 156, 52), width=1)
    draw.text((rng.randint(45, 93), 144), f"RECOMPENSA  {rng.randint(800, 4200)} XP", fill=(236, 204, 91))


def draw_elimination(draw, rng):
    gradient(draw, (45, 20, 25), (19, 21, 27))
    landscape(draw, rng, (30, 23, 27), (81, 31, 37))
    hud_header(draw, rng, (219, 86, 94))
    draw.rectangle((0, 36, SIZE[0], 106), fill=(25, 24, 29))
    x = rng.randint(22, 45)
    y = rng.randint(43, 58)
    draw.rectangle((x, y, 298, y + 51), fill=(33, 25, 29), outline=(208, 48, 59), width=3)
    draw.rectangle((x + 3, y + 3, 295, y + 22), fill=(111, 28, 37))
    draw.text((x + 12, y + 8), "ELIMINADO - DERROTA", fill=(255, 103, 110))
    draw.text((x + 12, y + 31), f"POSICION #{rng.randint(4, 28)}  |  EQUIPO", fill=(226, 218, 214))
    draw.rounded_rectangle((41, 127, 279, 158), radius=4, fill=(30, 28, 32), outline=(156, 48, 57), width=1)
    draw.text((55, 138), f"DAÑO RECIBIDO  {rng.randint(400, 2400)}", fill=(215, 117, 119))
    draw.rectangle((250, 165, 306, 172), fill=(124, 32, 41))


def draw_inventory(draw, rng):
    gradient(draw, (19, 43, 58), (20, 34, 48))
    landscape(draw, rng, (20, 34, 46), (31, 78, 97))
    hud_header(draw, rng, (83, 204, 230))
    draw.rounded_rectangle((14, 34, 307, 164), radius=5, fill=(16, 29, 40), outline=(49, 170, 211), width=2)
    draw.rectangle((17, 37, 304, 58), fill=(28, 81, 103))
    draw.text((26, 43), "MOCHILA E INVENTARIO", fill=(96, 220, 244))
    columns = 4
    for i in range(12):
        row, col = divmod(i, columns)
        left = 24 + col * 67
        top = 66 + row * 30
        color = rng.choice([(36, 119, 153), (50, 92, 124), (65, 121, 132), (44, 105, 111)])
        draw.rectangle((left, top, left + 57, top + 24), fill=(25, 43, 54), outline=color, width=1)
        draw.rectangle((left + 4, top + 5, left + rng.randint(13, 25), top + 18), fill=color)
        draw.text((left + 28, top + 8), str(rng.randint(1, 9)), fill=(214, 230, 230))


GENERATORS = {
    "victoria_booyah": draw_victory,
    "eliminacion_derrota": draw_elimination,
    "inventario_loot": draw_inventory,
}


def create_mockup(category, index, split="reference"):
    split_seed = 0 if split == "reference" else 1_000_000
    rng = random.Random(
        338_000 + split_seed + list(GENERATORS).index(category) * 1000 + index
    )
    image = Image.new("RGB", SIZE)
    draw = ImageDraw.Draw(image)
    GENERATORS[category](draw, rng)
    return image


def main():
    for category in GENERATORS:
        reference_folder = ROOT / "datos" / "capturas_ejemplo" / category
        reference_folder.mkdir(parents=True, exist_ok=True)
        for index in range(START_INDEX, END_INDEX + 1):
            filename = (
                f"{category}_{index}.png"
                if index <= 4
                else f"{category}_sintetica_{index:02d}.png"
            )
            create_mockup(category, index, "reference").save(
                reference_folder / filename, optimize=True
            )

        validation_folder = ROOT / "datos" / "capturas_validacion" / category
        validation_folder.mkdir(parents=True, exist_ok=True)
        for index in range(1, HOLDOUT_COUNT + 1):
            path = validation_folder / f"{category}_validacion_{index:02d}.png"
            create_mockup(category, index, "validation").save(path, optimize=True)

        reference_count = len(list(reference_folder.glob("*.png")))
        validation_count = len(list(validation_folder.glob("*.png")))
        if reference_count < END_INDEX or validation_count != HOLDOUT_COUNT:
            raise RuntimeError(
                f"{category}: se esperaban al menos {END_INDEX} referencias y "
                f"{HOLDOUT_COUNT} imágenes de validación; hay "
                f"{reference_count} y {validation_count}"
            )
        print(
            f"{category}: {reference_count} referencias + "
            f"{validation_count} imágenes de validación"
        )


if __name__ == "__main__":
    main()
