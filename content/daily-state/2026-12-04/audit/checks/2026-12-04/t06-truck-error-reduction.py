import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't06-truck-error-reduction', 'artifact': 'takeaways', 'type': 'comparison', 'story': 'Crashtral', 'quote': 'cuts truck crash metric errors'}


def check(ctx):
    return ctx.require('mistral', r'our model is more accurate than every baseline of the same size: its errors are 14% lower than the best baseline for OLC, 23% lower for peak deceleration, and 19% lower for ΔV', r'Mean relative error over 873 held-out pickup truck crashes')


if __name__ == '__main__':
    run_cli(CLAIM, check)
