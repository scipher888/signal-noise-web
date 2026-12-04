import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e53-tcs-feasibility', 'artifact': 'episode', 'type': 'attribution', 'story': 'Crashtral', 'quote': 'Tata Consultancy Services is exploring a feasibility collaboration'}


def check(ctx):
    return ctx.require('mistral', r'Tata Consultancy Services \(TCS\) and Mistral are exploring a collaboration to evaluate Crashtral through feasibility studies')


if __name__ == '__main__':
    run_cli(CLAIM, check)
