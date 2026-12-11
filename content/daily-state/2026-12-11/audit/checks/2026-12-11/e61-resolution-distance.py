import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e61-resolution-distance', 'artifact': 'episode', 'type': 'number', 'story': 'OpenAI cryo-EM benchmark', 'quote': 'within a tenth of an angstrom'}


def check(ctx):
    return ctx.require('openai', r'corrected half-map resolutions were within 0\.1 Å of the deposited resolutions')


if __name__ == '__main__':
    run_cli(CLAIM, check)
