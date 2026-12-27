import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e08-kalshi-framing', 'artifact': 'episode', 'type': 'attribution', 'story': 'Nvidia strategy', 'quote': "Kalshi highlighted Huang's framing that Nvidia will build frontier models rivaling OpenAI, Anthropic, and Google"}


def check(ctx):
    return ctx.require('kalshi', r'@Kalshi: Jensen Huang says Nvidia plans to build its own frontier AI models, putting it in direct competition with OpenAI, Anthropic and Google', note='Supports what Kalshi reported, not the accuracy of its paraphrase.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
