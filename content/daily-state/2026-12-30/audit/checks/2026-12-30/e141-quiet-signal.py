import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e141-quiet-signal', 'artifact': 'episode', 'type': 'comparison', 'story': 'Discovery Loop', 'quote': 'the quiet signal matters more than the web template'}


def check(ctx):
    return ctx.need(None, None, 'Relative importance is editorial judgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
