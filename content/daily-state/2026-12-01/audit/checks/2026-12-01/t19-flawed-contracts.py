import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't19-flawed-contracts', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Truss', 'quote': 'flawed contracts still yield verified bugs'}


def check(ctx):
    return ctx.require('btaylor2', r'A subtly wrong spec gives you a verified bug', note='A passing proof can verify conformance to a flawed contract; it does not establish that the contract captures the intended behavior.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
