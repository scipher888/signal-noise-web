import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e06-hardware-economics-split', 'artifact': 'episode', 'type': 'comparison', 'story': 'Open-weight AI', 'quote': 'Instead of one race toward bigger chatbots, open-weight AI is splitting along hardware economics'}


def check(ctx):
    return ctx.need(None, None, 'The releases illustrate different hardware trade-offs but do not establish a field-wide split or a prior single race.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
