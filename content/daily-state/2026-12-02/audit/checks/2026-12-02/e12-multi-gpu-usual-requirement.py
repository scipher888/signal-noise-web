import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e12-multi-gpu-usual-requirement', 'artifact': 'episode', 'type': 'qualifier', 'story': 'PocketRL', 'quote': 'keeping full optimizer states and separate inference weights usually demands expensive multi-GPU clusters'}


def check(ctx):
    q = ctx.find('pocketrl', r'heavy memory use, and hence high cost, is an important bottleneck')
    return ctx.need('pocketrl', q, 'A memory and cost bottleneck does not establish how often the stated setup requires a multi-GPU cluster.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
