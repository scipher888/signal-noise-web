import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e125-isolation-discipline', 'artifact': 'episode', 'type': 'opinion', 'story': 'Ramp audit', 'quote': 'running open weights safely on isolated servers demands engineering discipline that smaller organizations often lack'}


def check(ctx):
    return ctx.need('ramp', ctx.find('ramp', r'This setup comes with additional costs and technical overhead'), 'The engineering judgment and the claim about smaller organizations are not measured.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
