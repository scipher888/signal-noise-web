import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't13-control-scope', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'METR audit', 'quote': 'overall control-subversion evidence'}


def check(ctx):
    return ctx.support_or_contradict('metr', r'this report covers both motive and opportunity', r'in this report we only attempt to assess whether models would attempt control-undermining actions', 'The alignment report addresses motive, not overall evidence from both investigations.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
