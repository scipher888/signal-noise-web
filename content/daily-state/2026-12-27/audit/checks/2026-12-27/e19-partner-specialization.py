import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e19-partner-specialization', 'artifact': 'episode', 'type': 'attribution', 'story': 'Nvidia strategy', 'quote': 'Nvidia trains near-frontier bases like Nemotron four for Perplexity, Mistral, and Cognition to specialize'}


def check(ctx):
    return ctx.require('nvidia2', r'Nvidia builds a near-frontier open base with Nemotron-4.*partners who specialize it', r'He named Mistral, Perplexity, and Cognition')


if __name__ == '__main__':
    run_cli(CLAIM, check)
