import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e42-external-sweep', 'artifact': 'episode', 'type': 'comparison', 'story': 'DeepMind medical preprint', 'quote': 'it swept all seven external suites'}


def check(ctx):
    return ctx.require('gemini4', r'Across the seven independent external suites alone, Neon won every benchmark against Opus 5\.5', note='The sweep is against Opus 5.5, not the full field.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
