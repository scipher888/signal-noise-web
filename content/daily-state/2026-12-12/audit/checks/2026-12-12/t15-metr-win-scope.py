import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't15-metr-win-scope', 'artifact': 'takeaways', 'type': 'comparison', 'story': 'METR case studies', 'quote': 'AI agents beat humans'}


def check(ctx):
    q = ctx.find('metr', r'In a toy setting where two players fight for control of a service, a public frontier model could beat a security professional')
    return ctx.fail('metr', q, 'The source limits the finding to a toy setting and one security professional; the unqualified plural overgeneralizes it.') if q else ctx.need('metr', None, 'Verify the scope of the result.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
