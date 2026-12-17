import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e59-dean-signature', 'artifact': 'episode', 'type': 'attribution', 'story': 'TRACE Act', 'quote': "Google Chief Scientist Jeff Dean publicly signed an Open Intelligence Foundation letter opposing Congress's bipartisan TRACE Act"}


def check(ctx):
    q = ctx.find('jeffdean', r'I signed this')
    a = ctx.find('jeffdean', r'Google Chief Scientist signing in support of the Open Intelligence Foundation letter')
    p = ctx.find('trace', r'newly introduced bipartisan TRACE Act')
    o = ctx.find('trace', r'Reject the TRACE Act in its current form')
    return ctx.ok('jeffdean', q, a + ' ' + p + ' ' + o) if all((q,a,p,o)) else ctx.need('jeffdean', q, 'Verify title, letter and position.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
