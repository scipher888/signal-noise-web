import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e31-tesla-long-term-deal', 'artifact': 'episode', 'type': 'attribution', 'story': 'Grok distillation', 'quote': 'Tesla signed a long-term deal'}


def check(ctx):
    return ctx.require('gadi_neelesh', r'said Tesla subsequently signed a long-term agreement with Anthropic', note='Supports the statement as attributed to Musk in the preceding clause, not independent confirmation.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
