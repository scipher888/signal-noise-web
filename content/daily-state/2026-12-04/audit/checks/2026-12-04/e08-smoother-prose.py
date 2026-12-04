import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e08-smoother-prose', 'artifact': 'episode', 'type': 'opinion', 'story': 'Opening', 'quote': 'High-stakes industries do not need AI that speaks smoother prose.'}


def check(ctx):
    return ctx.need(None, None, 'Editorial judgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
