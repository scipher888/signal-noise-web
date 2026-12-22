import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e35-overshadowed', 'artifact': 'episode', 'type': 'opinion', 'story': 'Claude release', 'quote': 'restrictions overshadowed the launch'}


def check(ctx):
    return ctx.need('simonw', ctx.find('simonw', r'new models are overshadowed by Anthropic.s new usage policies'), 'This is Willison’s assessment, not a measurable fact.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
