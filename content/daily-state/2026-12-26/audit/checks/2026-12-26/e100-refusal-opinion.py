import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e100-refusal-opinion', 'artifact': 'episode', 'type': 'opinion', 'story': 'Claude protein data', 'quote': 'A loud refusal is annoying, yet honest'}


def check(ctx):
    return ctx.need(None, None, 'Value judgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
