import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e118-no-internal-model', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Amodei and Model 7', 'quote': 'no internal model is too dangerous or unpredictable to release'}


def check(ctx):
    return ctx.require('superalesha', r'Asked directly on camera if Anthropic has any models right now too dangerous or unpredictable to release, Dario .* says "No"', note='Supports the reported answer, not independent verification of the inventory or risk.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
