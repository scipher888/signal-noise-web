import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't03-unauthored', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'OpenAI math manuscripts', 'quote': 'unauthored math manuscripts'}


def check(ctx):
    q = ctx.find('hn', r'The author is OpenAI')
    if q:
        return ctx.fail('hn', q, 'Unauthored is stronger than no individual human byline; the discussion identifies an institutional author.')
    return ctx.need('hn', None, 'Check the manuscript bylines.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
