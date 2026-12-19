import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e17-export-comparison', 'artifact': 'episode', 'type': 'comparison', 'story': 'Anthropic pretraining restrictions', 'quote': 'compute multipliers that spread faster than chip export controls'}


def check(ctx):
    return ctx.support_or_contradict('anthropic', r'compute multipliers spread faster than chip export controls', r'Export controls on chips are still important.*spread of algorithms is harder to contain', 'Harder to contain is not a measured comparison of speed.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
