#!/usr/bin/env python3
"""Create an original YouTube-style fastest-cars countdown video.

The linked YouTube video is used only as a high-level format reference:
intro, countdown sections, narration-style facts, and an outro. This script
generates original vector graphics, captions, synthetic speech, and a simple
music bed with ffmpeg.
"""

from __future__ import annotations

import argparse
import subprocess
import tempfile
from dataclasses import dataclass
from pathlib import Path


WIDTH = 1280
HEIGHT = 720
FPS = 30
INTRO_SECONDS = 6.0
CARD_SECONDS = 8.0
OUTRO_SECONDS = 5.0
FONT_BOLD = Path("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf")
FONT_REGULAR = Path("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf")


@dataclass(frozen=True)
class CountdownCard:
    rank: int
    name: str
    speed: str
    status: str
    fact: str
    accent: str
    body: str
    start: float
    end: float
    narration: str


def build_cards() -> list[CountdownCard]:
    raw_cards = [
        (
            10,
            "McLaren Speedtail",
            "250 MPH / 403 KM/H",
            "production top speed",
            "A streamliner hyper-GT with a center driving position.",
            "0x00e5ff",
            "0x1198b7",
            "Number ten, the McLaren Speedtail. A slippery hyper GT built for elegance, speed, and a dramatic center driving position.",
        ),
        (
            9,
            "Aston Martin Valkyrie",
            "250+ MPH / 402+ KM/H",
            "claimed track-focused capability",
            "A road-legal aero machine inspired by endurance racing.",
            "0xffc400",
            "0xb68b00",
            "Number nine, the Aston Martin Valkyrie. It brings endurance racing ideas to the road, with wild aero and a screaming V twelve.",
        ),
        (
            8,
            "Koenigsegg Regera",
            "255 MPH / 410 KM/H",
            "record-setting hybrid mega car",
            "Hybrid direct-drive power with legendary acceleration records.",
            "0xff3d71",
            "0xc51d4c",
            "Number eight, the Koenigsegg Regera. Hybrid power and direct drive make this luxury mega car brutally quick.",
        ),
        (
            7,
            "Rimac Nevera R",
            "268 MPH / 431 KM/H",
            "recorded EV speed figure",
            "Four motors and torque vectoring prove EVs can chase hypercar speed.",
            "0x2cffea",
            "0x119c93",
            "Number seven, the Rimac Nevera R. Four electric motors deliver instant torque and extreme high speed performance.",
        ),
        (
            6,
            "Aspark Owl SP600",
            "272 MPH / 438 KM/H",
            "reported EV test speed",
            "A Japanese electric speed project with record-setting test runs.",
            "0x9d7cff",
            "0x6a4ad6",
            "Number six, the Aspark Owl SP six hundred. This electric hypercar project was built to prove battery power can fly.",
        ),
        (
            5,
            "Bugatti Tourbillon",
            "277 MPH / 446 KM/H",
            "claimed hybrid hypercar speed",
            "V16 hybrid power opens a new generation of Bugatti design.",
            "0xff7a00",
            "0xbc5600",
            "Number five, the Bugatti Tourbillon. A new V sixteen hybrid era keeps Bugatti deep in the speed conversation.",
        ),
        (
            4,
            "SSC Tuatara",
            "295 MPH / 475 KM/H",
            "reported peak; records vary by method",
            "America's 300-mph hunter, shaped around low drag.",
            "0x00ff9d",
            "0x00a867",
            "Number four, the SSC Tuatara. It is America's low drag missile, still chasing the cleanest possible three hundred mile per hour run.",
        ),
        (
            3,
            "Bugatti Chiron Super Sport 300+",
            "304 MPH / 490 KM/H",
            "verified one-way production run",
            "The car that famously crossed the 300 mph barrier.",
            "0x7c4dff",
            "0x4d28bd",
            "Number three, the Bugatti Chiron Super Sport three hundred plus. This is the icon that crossed the three hundred mile per hour barrier.",
        ),
        (
            2,
            "Hennessey Venom F5",
            "311+ MPH / 500+ KM/H",
            "targeted top-speed capability",
            "A Texas-built twin-turbo V8 hypercar with 1,800+ horsepower.",
            "0xff2b2b",
            "0xb81717",
            "Number two, the Hennessey Venom F five. With more than eighteen hundred horsepower, it was designed to hunt the fastest cars on earth.",
        ),
        (
            1,
            "Koenigsegg Jesko Absolut",
            "330 MPH / 531 KM/H",
            "simulation-based manufacturer claim",
            "A low-drag land rocket built for one purpose: maximum speed.",
            "0xffffff",
            "0x00bcd4",
            "Number one, the Koenigsegg Jesko Absolut. Its top speed claim is simulation based, but the engineering target is absolutely massive.",
        ),
    ]

    cards: list[CountdownCard] = []
    for index, card in enumerate(raw_cards):
        start = INTRO_SECONDS + index * CARD_SECONDS
        rank, name, speed, status, fact, accent, body, narration = card
        cards.append(
            CountdownCard(
                rank=rank,
                name=name,
                speed=speed,
                status=status,
                fact=fact,
                accent=accent,
                body=body,
                start=start,
                end=start + CARD_SECONDS,
                narration=narration,
            )
        )
    return cards


CARDS = build_cards()
DURATION = INTRO_SECONDS + len(CARDS) * CARD_SECONDS + OUTRO_SECONDS


def ff_enable(start: float, end: float) -> str:
    return f"between(t\\,{start:.2f}\\,{end:.2f})"


def write_text(tmpdir: Path, idx: int, text: str) -> Path:
    path = tmpdir / f"text_{idx:03d}.txt"
    path.write_text(text, encoding="utf-8")
    return path


def add_text(
    filters: list[str],
    tmpdir: Path,
    idx: int,
    text: str,
    *,
    x: str,
    y: str,
    size: int,
    color: str,
    start: float,
    end: float,
    font: Path = FONT_BOLD,
    align_center: bool = False,
) -> int:
    textfile = write_text(tmpdir, idx, text)
    text_x = "(w-text_w)/2" if align_center else x
    filters.append(
        "drawtext="
        f"fontfile={font}:textfile={textfile}:fontsize={size}:fontcolor={color}:"
        f"x={text_x}:y={y}:line_spacing=10:"
        "shadowcolor=0x000000@0.78:shadowx=4:shadowy=4:"
        f"enable='{ff_enable(start, end)}'"
    )
    return idx + 1


def add_background(filters: list[str]) -> None:
    filters.extend(
        [
            "format=rgba",
            "drawbox=x=0:y=0:w=1280:h=720:color=0x050816@1:t=fill",
            "drawgrid=width=80:height=80:thickness=1:color=0x0b3550@0.22",
            "drawbox=x=0:y=596:w=1280:h=124:color=0x020305@0.92:t=fill",
            "drawbox=x=0:y=590:w=1280:h=4:color=0x00e5ff@0.36:t=fill",
        ]
    )
    for idx, y in enumerate([62, 105, 152, 218, 285, 348, 414, 480, 542]):
        speed = 470 + idx * 72
        width = 150 + idx * 15
        filters.append(
            "drawbox="
            f"x='mod(1480-(t*{speed}+{idx * 173})\\,1740)-280':"
            f"y={y}:w={width}:h={2 + idx % 3}:color=0xffffff@0.12:t=fill"
        )
    for idx in range(8):
        filters.append(
            "drawbox="
            f"x='mod({idx * 220}-(t*670)\\,1600)-160':"
            "y=656:w=126:h=8:color=0xffffff@0.58:t=fill"
        )


def add_car(filters: list[str], card: CountdownCard) -> None:
    enable = ff_enable(card.start, card.end)
    pulse = f"sin((t-{card.start:.2f})*3.2)"
    base_x = f"118+18*{pulse}"
    accent = card.accent
    body = card.body
    filters.extend(
        [
            f"drawbox=x='{base_x}':y=512:w=690:h=26:color=0x000000@0.48:t=fill:enable='{enable}'",
            f"drawbox=x='{base_x}+70':y=424:w=438:h=72:color={body}@0.92:t=fill:enable='{enable}'",
            f"drawbox=x='{base_x}+492':y=446:w=188:h=50:color={body}@0.78:t=fill:enable='{enable}'",
            f"drawbox=x='{base_x}+214':y=360:w=198:h=68:color={accent}@0.52:t=fill:enable='{enable}'",
            f"drawbox=x='{base_x}+258':y=374:w=112:h=38:color=0xdff9ff@0.26:t=fill:enable='{enable}'",
            f"drawbox=x='{base_x}+614':y=460:w=48:h=13:color=0xffffff@0.84:t=fill:enable='{enable}'",
            f"drawbox=x='{base_x}+94':y=464:w=45:h=12:color=0xff2645@0.88:t=fill:enable='{enable}'",
            f"drawbox=x='{base_x}+152':y=482:w=88:h=88:color=0x050505@0.98:t=fill:enable='{enable}'",
            f"drawbox=x='{base_x}+514':y=482:w=88:h=88:color=0x050505@0.98:t=fill:enable='{enable}'",
            f"drawbox=x='{base_x}+180':y=510:w=32:h=32:color=0xb0bec5@0.92:t=fill:enable='{enable}'",
            f"drawbox=x='{base_x}+542':y=510:w=32:h=32:color=0xb0bec5@0.92:t=fill:enable='{enable}'",
            f"drawbox=x='{base_x}+62':y=412:w=22:h=84:color=0xffffff@0.22:t=fill:enable='{enable}'",
        ]
    )


def add_speed_meter(filters: list[str], card: CountdownCard) -> None:
    enable = ff_enable(card.start, card.end)
    filters.extend(
        [
            f"drawbox=x=874:y=124:w=292:h=292:color=0x000000@0.42:t=fill:enable='{enable}'",
            f"drawbox=x=894:y=144:w=252:h=252:color=0x071525@0.94:t=fill:enable='{enable}'",
            f"drawbox=x=916:y=166:w=208:h=208:color=0x0c2638@0.75:t=fill:enable='{enable}'",
            f"drawbox=x=1014:y=200:w=12:h=130:color={card.accent}@0.92:t=fill:enable='{enable}'",
            f"drawbox=x=982:y=300:w=76:h=12:color={card.accent}@0.92:t=fill:enable='{enable}'",
            f"drawbox=x=1004:y=290:w=32:h=32:color=0xffffff@0.95:t=fill:enable='{enable}'",
            f"drawbox=x=934:y=370:w=172:h=6:color={card.accent}@0.88:t=fill:enable='{enable}'",
        ]
    )


def build_video_filter(tmpdir: Path) -> str:
    filters: list[str] = []
    add_background(filters)

    text_idx = 0
    text_idx = add_text(
        filters,
        tmpdir,
        text_idx,
        "THE 10 FASTEST CARS",
        x="0",
        y="132",
        size=66,
        color="0xffffff",
        start=0,
        end=INTRO_SECONDS,
        align_center=True,
    )
    text_idx = add_text(
        filters,
        tmpdir,
        text_idx,
        "IN THE WORLD 2025",
        x="0",
        y="218",
        size=50,
        color="0x00e5ff",
        start=0.5,
        end=INTRO_SECONDS,
        align_center=True,
    )
    text_idx = add_text(
        filters,
        tmpdir,
        text_idx,
        "Original AI-generated countdown - no reused YouTube footage",
        x="0",
        y="306",
        size=27,
        color="0xd8e6ee",
        start=1.1,
        end=INTRO_SECONDS,
        font=FONT_REGULAR,
        align_center=True,
    )

    for card in CARDS:
        add_car(filters, card)
        add_speed_meter(filters, card)
        text_idx = add_text(
            filters,
            tmpdir,
            text_idx,
            f"#{card.rank}",
            x="74",
            y="58",
            size=60,
            color=card.accent,
            start=card.start,
            end=card.end,
        )
        text_idx = add_text(
            filters,
            tmpdir,
            text_idx,
            card.name,
            x="74",
            y="136",
            size=45,
            color="0xffffff",
            start=card.start,
            end=card.end,
        )
        text_idx = add_text(
            filters,
            tmpdir,
            text_idx,
            card.speed,
            x="74",
            y="214",
            size=54,
            color=card.accent,
            start=card.start,
            end=card.end,
        )
        text_idx = add_text(
            filters,
            tmpdir,
            text_idx,
            card.status.upper(),
            x="78",
            y="292",
            size=24,
            color="0xd8e6ee",
            start=card.start,
            end=card.end,
            font=FONT_REGULAR,
        )
        text_idx = add_text(
            filters,
            tmpdir,
            text_idx,
            card.fact,
            x="78",
            y="332",
            size=24,
            color="0xffffff",
            start=card.start,
            end=card.end,
            font=FONT_REGULAR,
        )
        text_idx = add_text(
            filters,
            tmpdir,
            text_idx,
            "AI vector visual",
            x="942",
            y="432",
            size=24,
            color="0x9fb2bf",
            start=card.start,
            end=card.end,
            font=FONT_REGULAR,
        )

    outro_start = INTRO_SECONDS + len(CARDS) * CARD_SECONDS
    text_idx = add_text(
        filters,
        tmpdir,
        text_idx,
        "WHICH ONE WINS FOR YOU?",
        x="0",
        y="190",
        size=58,
        color="0xffffff",
        start=outro_start,
        end=DURATION,
        align_center=True,
    )
    text_idx = add_text(
        filters,
        tmpdir,
        text_idx,
        "Top speeds can be claimed, simulated, limited, or independently tested.",
        x="0",
        y="278",
        size=27,
        color="0xd8e6ee",
        start=outro_start,
        end=DURATION,
        font=FONT_REGULAR,
        align_center=True,
    )
    add_text(
        filters,
        tmpdir,
        text_idx,
        "Made as an original AI-generated motion graphic.",
        x="0",
        y="324",
        size=25,
        color="0x00e5ff",
        start=outro_start,
        end=DURATION,
        font=FONT_REGULAR,
        align_center=True,
    )

    filters.append("format=yuv420p")
    return ",".join(filters)


def create_voice_clips(tmpdir: Path) -> list[tuple[Path, float]]:
    script = [
        (
            "Welcome to an original countdown of the ten fastest cars of twenty twenty five. "
            "Speeds may be claimed, simulated, limited, or independently tested."
        ),
        *[card.narration for card in CARDS],
        "That is the countdown. Which hypercar would you put at number one?",
    ]
    starts = [0.7, *[card.start + 0.45 for card in CARDS], DURATION - OUTRO_SECONDS + 0.6]
    clips: list[tuple[Path, float]] = []
    for idx, (text, start) in enumerate(zip(script, starts, strict=True)):
        text_path = tmpdir / f"voice_{idx:03d}.txt"
        wav_path = tmpdir / f"voice_{idx:03d}.wav"
        text_path.write_text(text, encoding="utf-8")
        subprocess.run(
            [
                "ffmpeg",
                "-y",
                "-hide_banner",
                "-f",
                "lavfi",
                "-i",
                f"flite=textfile={text_path}:voice=kal",
                "-ar",
                "48000",
                "-ac",
                "1",
                str(wav_path),
            ],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        clips.append((wav_path, start))
    return clips


def render(output: Path, overwrite: bool) -> None:
    if not FONT_BOLD.exists() or not FONT_REGULAR.exists():
        raise FileNotFoundError("Required DejaVu fonts were not found.")

    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as temp_name:
        tmpdir = Path(temp_name)
        voice_clips = create_voice_clips(tmpdir)
        video_filter = build_video_filter(tmpdir)

        cmd = [
            "ffmpeg",
            "-y" if overwrite else "-n",
            "-f",
            "lavfi",
            "-i",
            f"color=c=0x050816:s={WIDTH}x{HEIGHT}:r={FPS}:d={DURATION:.2f}",
            "-f",
            "lavfi",
            "-i",
            f"sine=frequency=55:sample_rate=48000:duration={DURATION:.2f}",
            "-f",
            "lavfi",
            "-i",
            f"sine=frequency=110:sample_rate=48000:duration={DURATION:.2f}",
            "-f",
            "lavfi",
            "-i",
            f"anoisesrc=color=pink:sample_rate=48000:duration={DURATION:.2f}",
        ]
        for wav_path, _start in voice_clips:
            cmd.extend(["-i", str(wav_path)])

        audio_filters = [
            "[1:a]volume=0.030,lowpass=f=150[bass]",
            "[2:a]volume=0.012,tremolo=f=4.0:d=0.45[pulse]",
            "[3:a]volume=0.006,highpass=f=3200[air]",
        ]
        mix_labels = ["[bass]", "[pulse]", "[air]"]
        first_voice_input = 4
        for idx, (_wav_path, start) in enumerate(voice_clips):
            delay_ms = int(start * 1000)
            label = f"voice{idx}"
            audio_filters.append(
                f"[{first_voice_input + idx}:a]volume=1.25,adelay={delay_ms}|{delay_ms},apad[{label}]"
            )
            mix_labels.append(f"[{label}]")

        audio_filters.append(
            "".join(mix_labels)
            + f"amix=inputs={len(mix_labels)}:duration=longest:dropout_transition=0,"
            f"atrim=0:{DURATION:.2f},afade=t=in:st=0:d=0.8,"
            f"afade=t=out:st={DURATION - 1.5:.2f}:d=1.5,"
            "aformat=sample_fmts=fltp:sample_rates=48000:channel_layouts=stereo[a]"
        )
        filter_complex = f"[0:v]{video_filter}[v];" + ";".join(audio_filters)

        cmd.extend(
            [
                "-filter_complex",
                filter_complex,
                "-map",
                "[v]",
                "-map",
                "[a]",
                "-t",
                f"{DURATION:.2f}",
                "-c:v",
                "libx264",
                "-preset",
                "medium",
                "-crf",
                "20",
                "-c:a",
                "aac",
                "-b:a",
                "160k",
                "-movflags",
                "+faststart",
                str(output),
            ]
        )
        subprocess.run(cmd, check=True)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("top_10_fastest_cars_2025_youtube_style.mp4"),
        help="Path to write the rendered MP4.",
    )
    parser.add_argument("--overwrite", action="store_true", help="Overwrite the output file.")
    args = parser.parse_args()
    render(args.output, args.overwrite)


if __name__ == "__main__":
    main()
