
"""praproses.py: rangkaian praproses SIMUTEH."""

import json
import os
import cv2
import numpy as np


# Parameter bawaan
PARAM_BAWAAN = {
    "lebar": 640,
    "gamma": 1.0,
    "clahe_clip": 2.0,
    "clahe_tile": 8,
    "penapis": "gaussian",
    "kernel": 5,
    "sigma": 1.0,
    "tajam_k": 0.0,
}


def praproses(img_bgr, p=None):
    """
    Urutan:
    1. Ubah ukuran
    2. Koreksi gamma
    3. CLAHE pada kanal V
    4. Redam derau
    5. Unsharp masking
    """

    p = {**PARAM_BAWAAN, **(p or {})}

    # TODO 1: Ubah ukuran dengan rasio aspek tetap
    tinggi, lebar = img_bgr.shape[:2]

    skala = p["lebar"] / lebar
    tinggi_baru = int(round(tinggi * skala))

    img = cv2.resize(
        img_bgr,
        (p["lebar"], tinggi_baru),
        interpolation=cv2.INTER_AREA
    )

    # TODO 2: Koreksi gamma menggunakan cv2.LUT
    if p["gamma"] != 1.0:
        gamma = p["gamma"]

        lut = np.array([
            255 * ((i / 255.0) ** gamma)
            for i in range(256)
        ]).clip(0, 255).astype(np.uint8)

        img = cv2.LUT(img, lut)

    # TODO 3: CLAHE pada kanal V ruang warna HSV
    if p["clahe_clip"] > 0:
        hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

        clahe = cv2.createCLAHE(
            clipLimit=p["clahe_clip"],
            tileGridSize=(p["clahe_tile"], p["clahe_tile"])
        )

        hsv[:, :, 2] = clahe.apply(hsv[:, :, 2])

        img = cv2.cvtColor(hsv, cv2.COLOR_HSV2BGR)

    # TODO 4: Redam derau sesuai jenis penapis
    kernel = p["kernel"]

    if kernel < 1 or kernel % 2 == 0:
        raise ValueError("Kernel harus bilangan ganjil positif.")

    if p["penapis"] == "rerata":
        img = cv2.blur(img, (kernel, kernel))

    elif p["penapis"] == "gaussian":
        img = cv2.GaussianBlur(
            img,
            (kernel, kernel),
            p["sigma"]
        )

    elif p["penapis"] == "median":
        img = cv2.medianBlur(img, kernel)

    elif p["penapis"] == "none":
        pass

    else:
        raise ValueError("Jenis penapis tidak dikenal.")

    # TODO 5: Penajaman menggunakan unsharp masking
    if p["tajam_k"] > 0:
        blur = cv2.GaussianBlur(img, (5, 5), 1.0)

        img = cv2.addWeighted(
            img,
            1 + p["tajam_k"],
            blur,
            -p["tajam_k"],
            0
        )

    return img


def simpan_param(p, path="../hasil/param_praproses.json"):
    """Menyimpan parameter praproses ke file JSON."""

    parameter = {**PARAM_BAWAAN, **p}

    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)

    with open(path, "w") as f:
        json.dump(parameter, f, indent=2)
