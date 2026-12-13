import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e82-three-drives', 'artifact': 'episode', 'type': 'number', 'story': 'Offline Ergo', 'quote': 'three solid-state drives'}


def check(ctx):
    return ctx.require('open', r'DrivesInternal: Micron 2500 1 TB NVMe\. External: two SSK 1 TB portable SSDs', r'from three drives at once')


if __name__ == '__main__':
    run_cli(CLAIM, check)
