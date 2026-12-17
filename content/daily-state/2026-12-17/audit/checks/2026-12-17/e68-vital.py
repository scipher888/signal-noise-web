import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e68-vital', 'artifact': 'episode', 'type': 'attribution', 'story': 'TRACE Act', 'quote': 'Dean called open models vital to the ecosystem'}


def check(ctx):
    q = ctx.find('jeffdean', r'open models are an important piece of the AI ecosystem')
    return ctx.fail('jeffdean', q, 'Important does not establish indispensable or vital.') if q else ctx.need('jeffdean', None, 'Verify Dean’s characterization.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
