import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e149-startup-informality', 'artifact': 'episode', 'type': 'opinion', 'story': 'Closing assessment', 'quote': 'its security boundaries, privacy contracts, and ethical consultations still operate with startup informality'}


def check(ctx):
    return ctx.need(None, None, 'Editorial characterization across the stories.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
