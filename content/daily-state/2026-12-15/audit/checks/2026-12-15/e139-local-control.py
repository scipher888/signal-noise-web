import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e139-local-control', 'artifact': 'episode', 'type': 'comparison', 'story': 'DeepSeek Flash', 'quote': 'open weights give developers local control and customization that hosted endpoints cannot replace'}


def check(ctx):
    return ctx.need('pawelhuryn', ctx.find('pawelhuryn', r'Open weights, already on Hugging Face'), 'Weight availability is supported; the universal comparison with hosted endpoints is not settled by the source.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
