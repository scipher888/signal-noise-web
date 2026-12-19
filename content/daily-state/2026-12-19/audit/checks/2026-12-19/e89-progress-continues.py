import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e89-progress-continues', 'artifact': 'episode', 'type': 'opinion', 'story': 'Anthropic pretraining restrictions', 'quote': 'Throttling public models while keeping unrestricted research systems in-house does not halt algorithmic progress'}


def check(ctx):
    return ctx.need('anthropic', ctx.find('anthropic', r'Our internal research models do not have these limits'), 'The source establishes the policy distinction, not its effect on future progress.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
