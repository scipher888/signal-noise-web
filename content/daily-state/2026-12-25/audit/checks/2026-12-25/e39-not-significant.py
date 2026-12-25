import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e39-not-significant', 'artifact': 'episode', 'type': 'qualifier', 'story': 'DeepMind medical preprint', 'quote': "Neon's overall margin over Opus five point five was not statistically significant"}


def check(ctx):
    return ctx.require('gemini4', r'Against Opus 5\.5, Neon won 11 of 12 benchmarks, yet its overall margin was not statistically significant')


if __name__ == '__main__':
    run_cli(CLAIM, check)
