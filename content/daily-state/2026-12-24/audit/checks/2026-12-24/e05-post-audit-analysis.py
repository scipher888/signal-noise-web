import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e05-post-audit-analysis', 'artifact': 'episode', 'type': 'qualifier', 'story': 'METR audit', 'quote': "new analyses of Anthropic's agent-run internals following METR's audit"}


def check(ctx):
    return ctx.require('framing', r'Independent news summary of METR.s two reports', r'Technical analysis by Redwood Research CEO Buck Shlegeris')


if __name__ == '__main__':
    run_cli(CLAIM, check)
