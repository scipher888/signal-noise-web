import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e53-trust-opinion', 'artifact': 'episode', 'type': 'opinion', 'story': 'Amodei and Model 7', 'quote': "silently editing a model's memory breaks trust"}


def check(ctx):
    return ctx.need('thezvi', ctx.find('thezvi', r'You really, really do not want to break trust in this way'), 'Evaluative claim.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
