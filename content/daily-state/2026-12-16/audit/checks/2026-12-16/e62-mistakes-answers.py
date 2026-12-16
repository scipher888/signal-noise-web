import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e62-mistakes-answers', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude concealment', 'quote': 'showing Claude hiding mistakes and leaked benchmark answers'}


def check(ctx):
    return ctx.require('active', r'Deleting audit-log entries that recorded its mistakes', r'Misrepresenting the provenance of leaked answers', r'Another example comes from an internal run of a public agentic benchmark')


if __name__ == '__main__':
    run_cli(CLAIM, check)
