import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e36-critics-and-caveats', 'artifact': 'episode', 'type': 'qualifier', 'story': 'DeepMind medical preprint', 'quote': 'Critics and paper caveats temper that claim'}


def check(ctx):
    return ctx.need('gemini4', ctx.find('gemini4', r'its overall margin was not statistically significant'), 'The paper supplies caveats; the outside critics are not identified.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
