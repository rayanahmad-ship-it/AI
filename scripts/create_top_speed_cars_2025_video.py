#!/usr/bin/env python3
"""Render an AI-generated top-speed-cars reel with ffmpeg.

The output is a stylized motion-graphic video, not real automotive footage.
"""

from __future__ import annotations

import argparse
import subprocess
import tempfile
from dataclasses import dataclass
from pathlib import Path


FONT_BOLD = Path("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf")
FONT_REGULAR = Path("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf")
WIDTH = 1280
HEIGHT = 720
FPS = 30


@dataclass(frozen=True)
class CarCard:
    rank: int
    name: str
    speed: str
    note: str
    accent: str
    start: float
    end: float


CARS = [
    CarCard(
        1,
        "Koenigsegg Jesko Absolut",
        "330 MPH / 531 KM/H",
        "Simulation-based manufacturer claim",
        "0x00e5ff",
        4.0,
        8.0,
    ),
    CarCard(
        2,
        "Hennessey Venom F5",
        "311+ MPH / 500+ KM/H",
        "Targeted top-speed capability",
        "0xff3d71",
        8.0,
        12.0,
    ),
    CarCard(
        3,
        "Yangwang U9 Xtreme",
        "308 MPH / 496 KM/H",
        "Recorded one-way 2025 run",
        "0xffc400",
        12.0,
        16.0,
    ),
    CarCard(
        4,
        "Bugatti Chiron Super Sport 300+",
        "304 MPH / 490 KM/H",
        "Verified one-way production-car run",
        "0x7c4dff",
        16.0,
        20.0,
    ),
    CarCard(
        5,
        "SSC Tuatara",
        "295 MPH / 475 KM/H",
        "Reported peak; records vary by method",
        "0x00ff9d",
        20.0,
        24.0,
    ),
    CarCard(
        6,
        "Bugatti Tourbillon",
        "277 MPH / 446 KM/H",
        "Claimed hybrid hypercar top speed",
        "0xff7a00",
        24.0,
        28.0,
    ),
    CarCard(
        7,
        "Rimac Nevera R",
        "268 MPH / 431 KM/H",
        "Recorded EV top-speed run",
        "0x2cffea",
        28.0,
        32.0,
    ),
]


def esc_enable(start: float, end: float) -> str:
    return f"between(t\\,{start:.2f}\\,{end:.2f})"


def write_text_file(tmpdir: Path, index: int, text: str) -> Path:
    path = tmpdir / f"text_{index:03d}.txt"
    path.write_text(text, encoding="utf-8")
    return path


def add_text(
    filters: list[str],
    tmpdir: Path,
    index: int,
    text: str,
    *,
    x: str,
    y: str,
    size: int,
    color: str,
    start: float,
    end: float,
    font: Path = FONT_BOLD,
    shadow: bool = True,
) -> int:
    textfile = write_text_file(tmpdir, index, text)
    shadow_part = ":shadowcolor=0x000000@0.75:shadowx=3:shadowy=3" if shadow else ""
    filters.append(
        "drawtext="
        f"fontfile={font}:textfile={textfile}:fontsize={size}:fontcolor={color}:"
        f"x={x}:y={y}{shadow_part}:enable='{esc_enable(start, end)}'"
    )
    return index + 1


def add_speed_lines(filters: list[str]) -> None:
    y_positions = [72, 112, 178, 246, 316, 388, 458, 528, 602]
    for idx, y in enumerate(y_positions):
        speed = 520 + idx * 64
        offset = idx * 210
        height = 2 + (idx % 3)
        alpha = 0.10 + (idx % 4) * 0.025
        filters.append(
            "drawbox="
            f"x='mod({WIDTH}-(t*{speed}+{offset})\\,1700)-320':"
            f"y={y}:w={180 + idx * 18}:h={height}:color=0xffffff@{alpha:.3f}:t=fill"
        )


def add_road(filters: list[str]) -> None:
    filters.extend(
        [
            f"drawbox=x=0:y={HEIGHT - 124}:w={WIDTH}:h=124:color=0x050505@0.88:t=fill",
            f"drawbox=x=0:y={HEIGHT - 128}:w={WIDTH}:h=4:color=0x00e5ff@0.35:t=fill",
        ]
    )
    for idx in range(7):
        filters.append(
            "drawbox="
            f"x='mod({idx * 230}-(t*620)\\,1560)-140':"
            f"y={HEIGHT - 66}:w=128:h=8:color=0xffffff@0.55:t=fill"
        )


def add_car_shape(filters: list[str], card: CarCard) -> None:
    enable = esc_enable(card.start, card.end)
    color = card.accent
    shape_filters = [
        f"drawbox=x=166:y=520:w=598:h=24:color=0x000000@0.42:t=fill:enable='{enable}'",
        f"drawbox=x=214:y=446:w=426:h=62:color={color}@0.86:t=fill:enable='{enable}'",
        f"drawbox=x=624:y=464:w=142:h=44:color={color}@0.74:t=fill:enable='{enable}'",
        f"drawbox=x=352:y=394:w=184:h=58:color={color}@0.58:t=fill:enable='{enable}'",
        f"drawbox=x=396:y=405:w=104:h=34:color=0xdff9ff@0.26:t=fill:enable='{enable}'",
        f"drawbox=x=706:y=476:w=44:h=12:color=0xffffff@0.80:t=fill:enable='{enable}'",
        f"drawbox=x=236:y=481:w=38:h=11:color=0xff2645@0.82:t=fill:enable='{enable}'",
        f"drawbox=x=288:y=494:w=76:h=76:color=0x060606@0.96:t=fill:enable='{enable}'",
        f"drawbox=x=594:y=494:w=76:h=76:color=0x060606@0.96:t=fill:enable='{enable}'",
        f"drawbox=x=311:y=517:w=30:h=30:color=0xb0bec5@0.90:t=fill:enable='{enable}'",
        f"drawbox=x=617:y=517:w=30:h=30:color=0xb0bec5@0.90:t=fill:enable='{enable}'",
        f"drawbox=x=204:y=438:w=18:h=70:color=0xffffff@0.22:t=fill:enable='{enable}'",
    ]
    filters.extend(shape_filters)


def build_filters(tmpdir: Path) -> str:
    filters: list[str] = ["format=rgba"]
    add_speed_lines(filters)
    add_road(filters)

    text_index = 0
    text_index = add_text(
        filters,
        tmpdir,
        text_index,
        "TOP SPEED CARS OF 2025",
        x="70",
        y="112",
        size=64,
        color="0xffffff",
        start=0.0,
        end=4.0,
    )
    text_index = add_text(
        filters,
        tmpdir,
        text_index,
        "AI-generated motion graphic",
        x="74",
        y="198",
        size=34,
        color="0x00e5ff",
        start=0.4,
        end=4.0,
        font=FONT_REGULAR,
    )
    text_index = add_text(
        filters,
        tmpdir,
        text_index,
        "Claimed, simulated, and tested speeds are labeled per card.",
        x="76",
        y="252",
        size=27,
        color="0xd8e6ee",
        start=0.8,
        end=4.0,
        font=FONT_REGULAR,
    )

    for card in CARS:
        add_car_shape(filters, card)
        text_index = add_text(
            filters,
            tmpdir,
            text_index,
            f"#{card.rank}",
            x="76",
            y="76",
            size=54,
            color=card.accent,
            start=card.start,
            end=card.end,
        )
        text_index = add_text(
            filters,
            tmpdir,
            text_index,
            card.name,
            x="76",
            y="148",
            size=44,
            color="0xffffff",
            start=card.start,
            end=card.end,
        )
        text_index = add_text(
            filters,
            tmpdir,
            text_index,
            card.speed,
            x="76",
            y="226",
            size=62,
            color=card.accent,
            start=card.start,
            end=card.end,
        )
        text_index = add_text(
            filters,
            tmpdir,
            text_index,
            card.note,
            x="80",
            y="316",
            size=28,
            color="0xd8e6ee",
            start=card.start,
            end=card.end,
            font=FONT_REGULAR,
        )
        text_index = add_text(
            filters,
            tmpdir,
            text_index,
            "Stylized visual - no real driving footage",
            x="80",
            y="354",
            size=22,
            color="0x9fb2bf",
            start=card.start,
            end=card.end,
            font=FONT_REGULAR,
        )

    text_index = add_text(
        filters,
        tmpdir,
        text_index,
        "FASTEST HYPERCARS",
        x="228",
        y="176",
        size=62,
        color="0xffffff",
        start=32.0,
        end=36.0,
    )
    text_index = add_text(
        filters,
        tmpdir,
        text_index,
        "2025 ranking reel",
        x="376",
        y="264",
        size=40,
        color="0x00e5ff",
        start=32.0,
        end=36.0,
        font=FONT_REGULAR,
    )
    add_text(
        filters,
        tmpdir,
        text_index,
        "Generated with ffmpeg vector graphics",
        x="350",
        y="328",
        size=26,
        color="0xd8e6ee",
        start=32.0,
        end=36.0,
        font=FONT_REGULAR,
    )

    filters.append("format=yuv420p")
    return ",".join(filters)


def render(output: Path, overwrite: bool) -> None:
    if not FONT_BOLD.exists() or not FONT_REGULAR.exists():
        raise FileNotFoundError("Required DejaVu fonts were not found.")

    output.parent.mkdir(parents=True, exist_ok=True)
    duration = 36

    with tempfile.TemporaryDirectory() as temp_name:
        tmpdir = Path(temp_name)
        filter_complex = build_filters(tmpdir)
        cmd = [
            "ffmpeg",
            "-y" if overwrite else "-n",
            "-f",
            "lavfi",
            "-i",
            f"color=c=0x050816:s={WIDTH}x{HEIGHT}:r={FPS}:d={duration}",
            "-vf",
            filter_complex,
            "-t",
            str(duration),
            "-c:v",
            "libx264",
            "-preset",
            "medium",
            "-crf",
            "18",
            "-movflags",
            "+faststart",
            str(output),
        ]
        subprocess.run(cmd, check=True)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("assets/top_speed_cars_2025_ai_generated.mp4"),
        help="Path to write the rendered MP4.",
    )
    parser.add_argument("--overwrite", action="store_true", help="Overwrite the output file.")
    args = parser.parse_args()
    render(args.output, args.overwrite)


if __name__ == "__main__":
    main()
