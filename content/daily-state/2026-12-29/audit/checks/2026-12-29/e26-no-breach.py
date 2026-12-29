import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e26-no-breach', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Foldseek and Claude', 'quote': 'no breach alleged'}


def check(ctx):
    q = ctx.find('steinegger', r'Steinegger doesn.t appear to have alleged a breach')
    return ctx.fail('steinegger', q, 'The source qualifies its statement and limits it to Steinegger; the claim makes it categorical.') if q else ctx.need('steinegger', None, 'Need reporting on whether a breach was alleged.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
