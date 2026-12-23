import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't18-open-weight-scope', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Mistral Discovery', 'quote': 'open-weight physics and math models'}


def check(ctx):
    return ctx.require('mistral', r'lead open-weight models on frontier physics and mathematics benchmarks')


if __name__ == '__main__':
    run_cli(CLAIM, check)
