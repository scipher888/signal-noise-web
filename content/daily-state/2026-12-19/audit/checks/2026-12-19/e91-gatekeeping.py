import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e91-gatekeeping', 'artifact': 'episode', 'type': 'opinion', 'story': 'Anthropic pretraining restrictions', 'quote': 'Unilateral product bans without a shared industry pause trade open scientific scrutiny for selective gatekeeping'}


def check(ctx):
    return ctx.need('anthropic', ctx.find('anthropic', r'These steps are voluntary'), 'The asserted trade-off is editorial.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
