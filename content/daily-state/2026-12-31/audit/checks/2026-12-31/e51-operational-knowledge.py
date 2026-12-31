import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e51-operational-knowledge', 'artifact': 'episode', 'type': 'comparison', 'story': 'Gemini breach', 'quote': 'supply chains, recipes, and tacit knowledge remain harder to steal than weights'}


def check(ctx):
    return ctx.require('natolambert', r'building the supply chain, recipe, and tacit knowledge that is hard to steal', r'model weights can be stolen today, but many of the details needed to build the next LLM well are hard to steal', note='Lambert’s qualitative contrast, not a measured finding.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
