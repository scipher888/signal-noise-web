import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e88-testing-cost', 'artifact': 'episode', 'type': 'comparison', 'story': 'Mistral Discovery', 'quote': 'Putting serious physics and math reasoning onto open weights that run on a student laptop lowers the cost of testing risky ideas'}


def check(ctx):
    return ctx.need('mistral', ctx.find('mistral', r'Mistral 5 Nano, produced four solutions to Erdős problems on a student laptop for under \$3'), 'A laptop math example does not quantify savings for risky physics and math tests generally.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
