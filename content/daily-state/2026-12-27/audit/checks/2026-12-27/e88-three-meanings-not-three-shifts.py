import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e88-three-meanings-not-three-shifts', 'artifact': 'episode', 'type': 'number', 'story': 'Grok claims', 'quote': 'the four point eight name shifted three times since September'}


def check(ctx):
    return ctx.support_or_contradict('spacex', r'4\.8 label.*changed three times', r'Between September and December the 4\.8 label has meant three different things.*first.*then.*now', 'Three successive meanings are not three changes between meanings.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
