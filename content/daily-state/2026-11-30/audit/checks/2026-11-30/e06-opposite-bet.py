import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e06-opposite-bet', 'artifact': 'episode', 'type': 'comparison', 'story': 'Agent memory', 'quote': 'make the opposite bet'}


def check(ctx):
    return ctx.need('qwen', ctx.find('qwen', r'combines a foreground voice model'), 'Cross-story analogy; separating models need not imply moving memory out of chat.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
