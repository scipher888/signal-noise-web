import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e106-export-history', 'artifact': 'episode', 'type': 'comparison', 'story': 'TRACE Act', 'quote': 'nineteen-nineties encryption export controls broke down once source code could be printed or mirrored anywhere'}


def check(ctx):
    return ctx.need('trace', ctx.find('trace', r'Bernstein v\. U\.S\. Department of State.*computer source code as protected expression'), 'The precedent does not establish the proposed historical cause of the controls’ breakdown.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
