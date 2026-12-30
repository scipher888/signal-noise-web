import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e32-widened-backlash', 'artifact': 'episode', 'type': 'comparison', 'story': 'Anthropic telemetry and retention', 'quote': "backlash against Anthropic widened over the last twenty-four hours beyond yesterday's Umber Finch disclosure"}


def check(ctx):
    return ctx.require('framing', r'(?:backlash widened|widening backlash).*24 hours.*Umber Finch', note='A list of complaints does not establish a measured change over a day.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
