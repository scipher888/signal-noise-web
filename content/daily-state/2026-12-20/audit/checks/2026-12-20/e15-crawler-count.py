import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e15-crawler-count', 'artifact': 'episode', 'type': 'number', 'story': 'Claude boycott', 'quote': 'four sites blocking ClaudeBot while allowing rival crawlers'}


def check(ctx):
    return ctx.require('texhnogatsby', r'I found 486 repos .* and 4 sites blocking ClaudeBot but not GPTBot or Google-Extended', note='Self-reported, not independently audited.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
