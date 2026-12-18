import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e12-shape-tool', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Claude Conjectures', 'quote': 'an open-source shape-matching algorithm called VIA-align'}


def check(ctx):
    return ctx.require('claude', r'find distant relatives among proteins by looking at their shapes', r'Claude developed an algorithm that matches the accuracy of the slow tools', r'releasing this algorithm today as an open-source tool called VIA-align')


if __name__ == '__main__':
    run_cli(CLAIM, check)
