import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't14-discovery-launch', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Mistral Discovery', 'quote': 'Mistral launched its Mistral Discovery open-science team'}


def check(ctx):
    return ctx.require('mistral', r'Mistral AI has launched Mistral Discovery, a new research team focused on advancing scientific discovery through open, sovereign, and frontier AI models')


if __name__ == '__main__':
    run_cli(CLAIM, check)
