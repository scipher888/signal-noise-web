import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e143-stale-cache-hypothesis', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Anthropic privacy', 'quote': 'Even if post-deletion alerts turn out to reflect stale local cache behavior'}


def check(ctx):
    return ctx.need('framing', ctx.find('framing', r'corroborates Sift beacon structure but not @tony_davis_x.s separate post-deletion claim'), 'A conditional hypothesis; the snapshots do not determine the cause.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
