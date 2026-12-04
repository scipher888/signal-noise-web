import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e67-active-parameters-gpu', 'artifact': 'episode', 'type': 'number', 'story': 'MedGemma 2', 'quote': 'activates four billion parameters per token on one eighty-gigabyte server GPU'}


def check(ctx):
    return ctx.require('medgemma', r'Activating only 4B of its 26B parameters per token', r'At 16-bit precision, it runs on a single 80 GB\+ GPU', note='The supported server configuration is one GPU with at least 80 GB at 16-bit precision.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
