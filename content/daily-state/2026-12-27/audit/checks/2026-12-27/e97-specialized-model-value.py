import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e97-specialized-model-value', 'artifact': 'episode', 'type': 'opinion', 'story': 'Nvidia strategy', 'quote': 'Funding near-frontier bases like Nemotron four lets partners build cheap specialized models that shine inside strict test harnesses and continuous cyber defense'}


def check(ctx):
    return ctx.need('nvidia2', ctx.find('nvidia2', r'Put a near-frontier open model inside a security harness'), 'The general performance and cost assessment goes beyond the reported coding example.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
