import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e81-stronger-hand', 'artifact': 'episode', 'type': 'opinion', 'story': 'Claude Conjectures', 'quote': 'Anthropic has the stronger hand, even if the biology takes years to settle'}


def check(ctx):
    return ctx.need(None, None, 'Strategic opinion and hypothetical timing.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
