import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e16-algorithm-argument', 'artifact': 'episode', 'type': 'attribution', 'story': 'Anthropic pretraining restrictions', 'quote': 'McCandlish argued that algorithms compound into compute multipliers that spread faster than chip export controls'}


def check(ctx):
    return ctx.support_or_contradict('anthropic', r'McCandlish.*multipliers.*spread faster than.*export controls', r'Export controls on chips are still important, but as I mentioned, the spread of algorithms is harder to contain', 'McCandlish argues that algorithms are harder to contain; he does not compare their speed with export controls.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
