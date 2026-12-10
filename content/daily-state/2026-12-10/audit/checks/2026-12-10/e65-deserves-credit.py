import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e65-deserves-credit', 'artifact': 'episode', 'type': 'opinion', 'story': 'Report exclusions', 'quote': 'OpenAI also deserves credit for naming what the study leaves out'}


def check(ctx):
    return ctx.need(None, None, 'Whether OpenAI deserves credit is editorial judgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
