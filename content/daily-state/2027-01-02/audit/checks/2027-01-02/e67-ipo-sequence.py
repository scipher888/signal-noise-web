import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e67-ipo-sequence', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Willison review', 'quote': 'ahead of its November IPO'}


def check(ctx):
    return ctx.require('simonw', r'Anthropic.s head start with Claude Code.*IPO in November', r'by October that had grown to \$81bn')


if __name__ == '__main__':
    run_cli(CLAIM, check)
