import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e84-long-term-opinion', 'artifact': 'episode', 'type': 'opinion', 'story': 'Mistral Discovery', 'quote': 'Mistral has the better long-term argument'}


def check(ctx):
    return ctx.need(None, None, 'Editorial judgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
