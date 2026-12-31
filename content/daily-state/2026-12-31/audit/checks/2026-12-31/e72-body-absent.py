import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e72-body-absent', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude telemetry', 'quote': 'Bellamy notes message body text was absent'}


def check(ctx):
    return ctx.require('anthropic2', r'GitHub - DavidBellamy/claude-sift-beacon-evidence', r'Message body text was not in this beacon', note='Limited to the sample beacon.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
