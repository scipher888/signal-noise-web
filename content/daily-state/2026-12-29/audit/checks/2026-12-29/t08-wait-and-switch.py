import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't08-wait-and-switch', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Foldseek patent filings', 'quote': 'Martin Steinegger still awaits September seventeenth verification and moves his lab to open-weight models over safety-filter pauses'}


def check(ctx):
    return ctx.require('steinegger', r'Verification Program, launched on September 17', r'Steinegger says he applied on the day it opened and still doesn.t have access', r'He now plans to move his lab to open-weight models', r'will stop using Claude in his laboratory because its safety filters keep interrupting legitimate research', note='The move is a reported plan, not a confirmed completed migration.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
