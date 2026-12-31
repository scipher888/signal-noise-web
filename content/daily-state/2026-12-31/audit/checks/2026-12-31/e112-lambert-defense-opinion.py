import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e112-lambert-defense-opinion', 'artifact': 'episode', 'type': 'opinion', 'story': 'Gemini breach', 'quote': "Nathan Lambert's intuition points to a sturdier defense: protect operational recipes and tacit know-how rather than turning security into a licensing gate that locks out open research"}


def check(ctx):
    return ctx.need('natolambert', ctx.find('natolambert', r'building the supply chain, recipe, and tacit knowledge'), 'Comparative policy judgment; the licensing-gate implication is not Lambert’s stated conclusion.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
