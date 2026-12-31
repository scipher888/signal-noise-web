import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e96-us-hosting', 'artifact': 'episode', 'type': 'attribution', 'story': 'Ramp audit', 'quote': 'Ramp ran DeepSeek on United States hosted servers with restricted tools'}


def check(ctx):
    return ctx.require('ramp', r'We used a version of DeepSeek hosted entirely on servers in the U\.S\., with limitations on the tools available to the model')


if __name__ == '__main__':
    run_cli(CLAIM, check)
