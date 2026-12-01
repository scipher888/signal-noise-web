import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't10-expansion-interview-scope', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'AI in multiplayer firms', 'quote': 'Anthropic interviews across fifty-eight companies linked over half of AI uses to expansion'}


def check(ctx):
    return ctx.require('mollick', r'When Anthropic interviewed people at 58 companies, over half of the uses of AI they heard about paid off as more output', note='The interviews link more output to over half of the uses reported in those interviews; they do not estimate all AI use.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
