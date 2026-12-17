import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e05-researchers', 'artifact': 'episode', 'type': 'number', 'story': 'TRACE Act', 'quote': "over seventeen hundred researchers opposing the TRACE Act's identity checks"}


def check(ctx):
    q = ctx.find('trace', r'undersigned citizens, researchers, engineers, educators, entrepreneurs, students, and organizations')
    return ctx.fail('trace', q, 'The petition has mixed signatory categories; the reported tally does not verify a researcher-only count.') if q else ctx.need('trace', None, 'Verify the number of researchers separately.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
