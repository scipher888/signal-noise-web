import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e92-previous-value', 'artifact': 'episode', 'type': 'comparison', 'story': 'Astra usage limits', 'quote': 'up from three thousand five hundred thirty-eight dollars on 6.2'}


def check(ctx):
    return ctx.require('semianalysis_', r'usage limit is now worth \$10,474 a month of GPT-6\.3 Astra', r'On GPT-6\.2 Astra it was \$3,538')


if __name__ == '__main__':
    run_cli(CLAIM, check)
