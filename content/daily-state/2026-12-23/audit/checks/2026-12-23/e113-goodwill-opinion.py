import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e113-goodwill-opinion', 'artifact': 'episode', 'type': 'opinion', 'story': 'Claude science backlash', 'quote': "Antinuous's cancellation shows how quickly goodwill dries up when a lab tries to own both the microscope and the discoveries"}


def check(ctx):
    return ctx.need(None, None, 'Editorial interpretation of motives and goodwill.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
