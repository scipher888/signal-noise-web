import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e66-bellamy-published-cache', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude telemetry', 'quote': 'developer David Bellamy published raw macOS Claude Desktop cache files on GitHub'}


def check(ctx):
    return ctx.require('anthropic2', r'GitHub - DavidBellamy/claude-sift-beacon-evidence', r'Unedited Chromium Simple Cache .*files extracted from macOS Claude Desktop')


if __name__ == '__main__':
    run_cli(CLAIM, check)
