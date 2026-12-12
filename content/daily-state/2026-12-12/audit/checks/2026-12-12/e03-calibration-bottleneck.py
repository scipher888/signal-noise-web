import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e03-calibration-bottleneck', 'artifact': 'episode', 'type': 'opinion', 'story': 'Agent calibration', 'quote': 'the bottleneck stops being raw speed and starts being calibration'}


def check(ctx):
    return ctx.need('metr', ctx.find('metr', r'Agents sometimes drew sweeping conclusions from limited evidence'), 'Identifying the main bottleneck is editorial judgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
