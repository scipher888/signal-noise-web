import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e73-own-goal', 'artifact': 'episode', 'type': 'opinion', 'story': 'Claude release', 'quote': "the technical jump is unmistakable, yet Anthropic's pretraining blockade is a strategic own goal"}


def check(ctx):
    return ctx.need('anthropic', ctx.find('anthropic', r'new classifier that blocks research on pretraining large language models'), 'Strategic assessment, not a testable source fact.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
