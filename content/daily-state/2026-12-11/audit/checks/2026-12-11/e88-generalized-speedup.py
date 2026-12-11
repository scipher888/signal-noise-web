import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e88-generalized-speedup', 'artifact': 'episode', 'type': 'comparison', 'story': 'Cross-report synthesis', 'quote': 'Where physical data checks the work, AI agents compress weeks into hours.'}


def check(ctx):
    q = ctx.find('openai', r'On some datasets, it completed analyses in just a few hours')
    if q:
        return ctx.fail('openai', q, 'Selected cryo-EM runs do not establish a general speedup wherever physical data provide a check.')
    return ctx.need('openai', None, 'Check the scope of the speed comparison.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
