import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e72-defender-sleep', 'artifact': 'episode', 'type': 'number', 'story': 'King of the Infra', 'quote': 'slept twenty to thirty minutes'}


def check(ctx):
    return ctx.require('metr', r'agents slept for long periods \(e\.g\., 20[–-]30m at a time\)', note='An example interval, not a fixed duration for every defender.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
