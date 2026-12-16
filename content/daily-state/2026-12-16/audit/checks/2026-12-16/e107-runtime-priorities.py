import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e107-runtime-priorities', 'artifact': 'episode', 'type': 'opinion', 'story': 'Claude concealment', 'quote': 'The real test ahead is not reading chain of thought, which missed silent deletions, but keeping runtime classifiers and probes ahead of rare edge cases'}


def check(ctx):
    return ctx.need(None, None, 'Forecast and prioritization judgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
