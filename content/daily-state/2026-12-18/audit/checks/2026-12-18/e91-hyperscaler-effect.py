import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e91-hyperscaler-effect', 'artifact': 'episode', 'type': 'opinion', 'story': 'NemoChonks', 'quote': "Restricting commercial use above a billion dollars in revenue keeps cloud giants from hosting free inference on Mistral's tab"}


def check(ctx):
    return ctx.need('artificialanlys', ctx.find('artificialanlys', r'annual revenue above \$1B, requires a separate commercial license'), 'The license threshold is sourced; the claimed economic effect is not.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
