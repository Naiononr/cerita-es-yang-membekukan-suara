#!/usr/bin/env python3
"""Cerita Pendek Terbaik untuk Animasi AI — make.fun bounty entry.

Writes one original Indonesian short story, "Es yang Membekukan Suara",
to /output/entry.txt (UTF-8, 969 characters, within the 1-1000 gate).
No network access, no external dependencies, stdlib only.
"""

import os

STORY = (
    "Di kota pesisir yang panasnya tak pernah padam, Pak Wiryo menjual es batu "
    "yang membekukan suara. Nelayan membeli kubus berisi tawa istri untuk "
    "dibawa ke laut.\n"
    "\n"
    "Sari, gadis bisu sembilan tahun, menabung tujuh bulan: koin demi koin "
    "dari memilah ikan di pasar. Ia ingin satu kubus saja \u2014 kubus berisi "
    "lagu nina bobo terakhir ibunya, yang Wiryo rekam malam ibu meninggal.\n"
    "\n"
    "Pagi itu, dengan tangan gemetar, Sari menyerahkan kantong koinnya. Wiryo "
    "mengangguk, mengambil kubus paling biru dan meletakkannya di telapak "
    "Sari.\n"
    "\n"
    "Es itu dingin. Terlalu dingin. Sebelum sempat mendekatkannya ke telinga, "
    "kubus itu mencair \u2014 menetes di sela jarinya, jatuh ke tanah berdebu, "
    "hilang.\n"
    "\n"
    "Sari menatap tangannya yang basah. Lalu, tanpa ia sadari, bibirnya "
    "bergerak. Dari tenggorokannya keluar suara \u2014 pelan, serak, gemetar "
    "\u2014 lagu itu, nada demi nada, persis seperti nyanyian ibu.\n"
    "\n"
    "Wiryo tersenyum. \"Suara yang paling berharga,\" katanya, \"tak pernah "
    "bisa dibekukan. Ia menunggu di dalammu.\""
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(STORY)
    print(STORY)
    print(f"\n[entry: {len(STORY)} characters]")


if __name__ == "__main__":
    main()
