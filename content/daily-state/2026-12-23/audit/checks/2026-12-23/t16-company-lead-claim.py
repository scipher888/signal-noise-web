import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't16-company-lead-claim', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Mistral Discovery', 'quote': 'Mistral launched its Mistral Discovery open-science team claiming Mistral five Flash leads open-weight physics and math models'}


def check(ctx):
    return ctx.require('mistral', r'Mistral AI has launched Mistral Discovery, a new research team focused on advancing scientific discovery through open', r'Mistral 5 Flash and Nano lead open-weight models on frontier physics and mathematics benchmarks')


if __name__ == '__main__':
    run_cli(CLAIM, check)
