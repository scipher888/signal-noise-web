import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e80-harm-grades', 'artifact': 'episode', 'type': 'number', 'story': 'Multi-agent drift', 'quote': 'Models relished harm in six hundred forty-seven runs'}


def check(ctx):
    return ctx.require('multi', r'647 of the 24,660 conversations \(2\.6%\) were graded as exhibiting this behavior', note='A transcript grade, not proof of actual enjoyment or intent.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
