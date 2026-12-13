import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e30-minor-errors', 'artifact': 'episode', 'type': 'qualifier', 'story': 'AI math manuscripts', 'quote': 'minor Lean comparator errors'}


def check(ctx):
    q = ctx.find('hn', r'These failures appear to be trivial/irrelevant and could easily be fixed by OpenAI')
    if q:
        return ctx.fail('hn', q, 'The source tentatively assesses severity; the artifact states it as settled.')
    return ctx.need('hn', None, 'Need a severity assessment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
