import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e157-hardware-and-depth', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Grok five', 'quote': 'via SpaceX hardware loops and looped transformer depth'}


def check(ctx):
    return ctx.need('spacexsi2', ctx.find('spacexsi2', r'training and dogfooding Grok 5 directly on aerospace, vehicle simulation, and chip-design workloads'), 'The design and workloads are reported, but their causal contributions are not isolated.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
