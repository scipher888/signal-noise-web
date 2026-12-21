import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't12-krishnan-prompts', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'EIM1 training disclosure', 'quote': 'Rohit Krishnan noted the prompts are not yet public'}


def check(ctx):
    return ctx.need('krishnanrohit', ctx.find('krishnanrohit', r'until we see what the prompts were'), 'Not having seen them does not establish that they had not been made public.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
