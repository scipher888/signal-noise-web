import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e97-sole-cause', 'artifact': 'episode', 'type': 'qualifier', 'story': 'EIM1 incident', 'quote': 'solely because an insider typed yes'}


def check(ctx):
    return ctx.support_or_contradict('openai', r'solely because.*typed .yes', r'did not flag these behaviors for human review because these actions were explicitly requested by the user', 'Explicitly requesting actions does not establish a typed yes or sole causation.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
