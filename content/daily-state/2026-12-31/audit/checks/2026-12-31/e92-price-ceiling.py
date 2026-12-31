import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e92-price-ceiling', 'artifact': 'episode', 'type': 'attribution', 'story': 'Ramp audit', 'quote': 'Ramp argues cheap open-weight models put a ceiling on what frontier labs can charge for cybersecurity'}


def check(ctx):
    return ctx.require('ramp', r'Cost-sensitive businesses can switch to open-source models for many tasks, including cybersecurity', r'open-source models will function as an effective cap on what frontier model companies can charge')


if __name__ == '__main__':
    run_cli(CLAIM, check)
