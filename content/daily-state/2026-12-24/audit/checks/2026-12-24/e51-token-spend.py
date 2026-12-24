import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e51-token-spend', 'artifact': 'episode', 'type': 'number', 'story': 'METR audit', 'quote': 'ninetieth-percentile researchers burning two hundred fifty thousand dollars daily in API-equivalent tokens'}


def check(ctx):
    return ctx.require('metr', r'Anthropic said that the 90th percentile researcher uses \$250k of Claude tokens per day \(at public API prices\)')


if __name__ == '__main__':
    run_cli(CLAIM, check)
