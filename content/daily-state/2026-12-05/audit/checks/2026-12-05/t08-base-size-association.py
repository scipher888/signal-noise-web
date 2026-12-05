import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't08-base-size-association', 'artifact': 'takeaways', 'type': 'comparison', 'story': 'Anthropic model scaling', 'quote': 'linking larger base models to lower misalignment'}


def check(ctx):
    return ctx.require('anthropic', r'Larger models score as better aligned', r'Overall misaligned behavior in our automated audit.*lower is better')


if __name__ == '__main__':
    run_cli(CLAIM, check)
