import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e19-first-party-wins', 'artifact': 'episode', 'type': 'comparison', 'story': 'Freehand', 'quote': "Freehand beat every model's first-party harness across the board."}


def check(ctx):
    q = ctx.find('freehand', r'while running longer than Codex on TB-Science GPT-6-astra')
    if q and not ctx.art_has(r'(?i)across the board (?:on|in) (?:score|accuracy)'):
        return ctx.fail('freehand', q, 'Across the board needs to be limited to score and cost, not runtime.')
    return ctx.require('freehand', r'outperforms the first-party harness in all 11 of 11 settings on both score and cost')


if __name__ == '__main__':
    run_cli(CLAIM, check)
