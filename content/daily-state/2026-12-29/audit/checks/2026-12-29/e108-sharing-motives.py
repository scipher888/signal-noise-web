import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e108-sharing-motives', 'artifact': 'episode', 'type': 'opinion', 'story': 'Foldseek and Claude', 'quote': 'researchers share foundational tools openly because they expect an open commons in return'}


def check(ctx):
    return ctx.need('steinegger', ctx.find('steinegger', r'His complaint is about reciprocity'), 'The case does not establish a general motive for researchers.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
