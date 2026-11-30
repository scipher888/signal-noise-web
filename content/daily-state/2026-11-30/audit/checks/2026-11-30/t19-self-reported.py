import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't19-self-reported', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Selune', 'quote': 'self-reported'}


def check(ctx):
    return ctx.require('iohk_charles', r'retrieval latencies, proof goals, and test counts are self-reported')


if __name__ == '__main__':
    run_cli(CLAIM, check)
