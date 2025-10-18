from pathlib import Path
from typing_extensions import Annotated
import typer
from terminaltexteffects.effects import (
    effect_rain,
    effect_beams,
    effect_binarypath,
    # effect_blackhole,
    effect_bouncyballs,
    effect_bubbles,
    effect_burn,
    effect_colorshift,
    effect_crumble,
    effect_decrypt,
    effect_errorcorrect,
    effect_expand,
    effect_fireworks,
    effect_highlight,
    effect_laseretch,
    effect_matrix,
    effect_middleout,
    effect_orbittingvolley,
    effect_overflow,
    effect_pour,
    effect_print,
    effect_random_sequence,
    effect_rings,
    effect_scattered,
    effect_slice,
    effect_slide,
    effect_spotlights,
    effect_spray,
    effect_swarm,
    effect_sweep,
    effect_synthgrid,
    effect_unstable,
    effect_vhstape,
    effect_waves,
    effect_wipe,
)
import random
import os
import shutil
from terminaltexteffects.utils.graphics import Gradient, Color


CURRENT_DIR = Path(__file__).resolve().parent
DEFAULT_IMAGE_PATH = Path(
    CURRENT_DIR,
    "logo.txt",
)


def read_logo(
    path: Path,
) -> str:
    return path.read_text(encoding="utf-8")


def create_generators(path: Path):
    logo = read_logo(path)
    return [
        effect_rain.Rain(logo),
        effect_beams.Beams(logo),
        effect_binarypath.BinaryPath(logo),
        # effect_blackhole.Blackhole(logo),
        effect_bouncyballs.BouncyBalls(logo),
        effect_bubbles.Bubbles(logo),
        effect_burn.Burn(logo),
        effect_colorshift.ColorShift(logo),
        effect_crumble.Crumble(logo),
        effect_decrypt.Decrypt(logo),
        effect_errorcorrect.ErrorCorrect(logo),
        effect_expand.Expand(logo),
        effect_fireworks.Fireworks(logo),
        effect_highlight.Highlight(logo),
        effect_laseretch.LaserEtch(logo),
        effect_matrix.Matrix(logo),
        effect_middleout.MiddleOut(logo),
        effect_orbittingvolley.OrbittingVolley(logo),
        effect_overflow.Overflow(logo),
        effect_pour.Pour(logo),
        effect_slice.Slice(logo),
        effect_slide.Slide(logo),
        effect_spotlights.Spotlights(logo),
        effect_spray.Spray(logo),
        effect_swarm.Swarm(logo),
        effect_sweep.Sweep(logo),
        effect_synthgrid.SynthGrid(logo),
        effect_unstable.Unstable(logo),
        effect_vhstape.VHSTape(logo),
        effect_waves.Waves(logo),
        effect_wipe.Wipe(logo),
        effect_print.Print(logo),
        effect_random_sequence.RandomSequence(logo),
        effect_rings.Rings(logo),
        effect_scattered.Scattered(logo),
    ]


def main(
    path: Annotated[
        Path,
        typer.Option(
            ...,
            "--config-path",
            "-c",
            help="config path",
        ),
    ] = DEFAULT_IMAGE_PATH,
    shuffle: Annotated[
        bool,
        typer.Option(
            ...,
            "--shuffle",
            "-s",
            help="Shuffle the orer",
        ),
    ] = True,
):
    effects = create_generators(path)
    cols, rows = shutil.get_terminal_size()
    try:
        while True:
            if shuffle:
                random.shuffle(effects)
            for effect in effects:
                # print("\033[H\033[2J")
                # print("\x1b[2J")
                _ = os.system("clear")
                effect.terminal_config.anchor_canvas = "c"
                effect.terminal_config.anchor_text = "c"
                with effect.terminal_output() as terminal:
                    for frame in effect:
                        center_row = rows // 2
                        terminal.print(frame.center(cols))
    except KeyboardInterrupt:
        print("Bey!")


if __name__ == "__main__":
    typer.run(main)
