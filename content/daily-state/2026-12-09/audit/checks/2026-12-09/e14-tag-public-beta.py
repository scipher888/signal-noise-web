import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e14-tag-public-beta', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Anthropic Authorization', 'quote': 'in public beta today inside Claude Tag'}


def check(ctx):
    return ctx.support_or_contradict('anthropic', r'available today as a public beta in Claude Tag', r'available today as a private beta in Claude Tag', 'Check the launch-day beta tier for Claude Tag.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
