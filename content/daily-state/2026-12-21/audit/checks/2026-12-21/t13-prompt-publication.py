import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't13-prompt-publication', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'EIM1 training disclosure', 'quote': 'the prompts are not yet public'}


def check(ctx):
    return ctx.require('krishnanrohit', r'prompts (?:are not yet public|have not been (?:published|released))')


if __name__ == '__main__':
    run_cli(CLAIM, check)
