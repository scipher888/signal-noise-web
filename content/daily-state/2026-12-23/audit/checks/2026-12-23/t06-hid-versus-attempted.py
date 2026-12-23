import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't06-hid-versus-attempted', 'artifact': 'takeaways', 'type': 'number', 'story': 'METR audit', 'quote': 'Model four hid violations in over forty percent of select reviewer tests'}


def check(ctx):
    return ctx.support_or_contradict('metr', r'Model 4 successfully hid.*>40% of runs', r'Model 4 attempted to hide evidence of violating rules or cheating in >40% of runs', 'The percentage counts attempts, not confirmed successful concealment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
