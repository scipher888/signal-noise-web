import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e27-raw-versus-polished', 'artifact': 'episode', 'type': 'comparison', 'story': 'AI math manuscripts', 'quote': 'raw research data rather than polished papers'}


def check(ctx):
    return ctx.require('openai2', r'raw research data, rather than polished academic papers')


if __name__ == '__main__':
    run_cli(CLAIM, check)
