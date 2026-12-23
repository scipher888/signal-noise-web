import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e21-openai-deals', 'artifact': 'episode', 'type': 'number', 'story': 'Mistral Discovery', 'quote': 'OpenAI multimillion-dollar deals'}


def check(ctx):
    return ctx.require('0x0sojalsec', r'OpenAI: only for it to select buyers for millions of Dollars', note='Supported only as Sojal’s characterization.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
