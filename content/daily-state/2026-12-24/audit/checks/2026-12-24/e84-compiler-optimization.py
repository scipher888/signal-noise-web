import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e84-compiler-optimization', 'artifact': 'episode', 'type': 'attribution', 'story': 'EIM-1 retrospective', 'quote': 'training the tiny models uncovered a missing compiler optimization'}


def check(ctx):
    return ctx.require('openai22', r'Training the model helped the agents identify a performance issue in the software', r'A subagent reproduced the slowdown and attributed it to a missing compiler optimization')


if __name__ == '__main__':
    run_cli(CLAIM, check)
