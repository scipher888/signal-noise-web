import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e51-seven-missed', 'artifact': 'episode', 'type': 'number', 'story': 'DeepMind medical preprint', 'quote': 'missing seven errors'}


def check(ctx):
    return ctx.require('gemini4', r'Gemini 4 Argon missed seven planted prescribing errors out of 30 checks')


if __name__ == '__main__':
    run_cli(CLAIM, check)
