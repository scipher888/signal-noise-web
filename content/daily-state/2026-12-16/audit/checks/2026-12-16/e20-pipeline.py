import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e20-pipeline', 'artifact': 'episode', 'type': 'number', 'story': 'Moscow recruitment', 'quote': 'About one hundred ninety people entered the pipeline in September'}


def check(ctx):
    return ctx.require('russia', r'about 190 people entered the (?:recruitment )?pipeline in September 2026')


if __name__ == '__main__':
    run_cli(CLAIM, check)
