import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e112-abstain-versus-guess', 'artifact': 'episode', 'type': 'opinion', 'story': 'Muse Glimmer 1.5', 'quote': 'inside a code editor backed by real test suites, abstaining beats guessing'}


def check(ctx):
    return ctx.need(None, None, 'This preference depends on workflow and error costs.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
