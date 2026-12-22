import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e52-no-al5-workstreams', 'artifact': 'episode', 'type': 'number', 'story': 'Research telemetry', 'quote': 'zero workstreams reached full Level five autonomy'}


def check(ctx):
    return ctx.require('anthropic222', r'No workstream has yet reached AL5', note='Refers to the Automation Index workstreams, not individual tasks.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
