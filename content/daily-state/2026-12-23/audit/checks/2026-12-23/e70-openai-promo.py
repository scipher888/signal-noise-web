import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e70-openai-promo', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude science backlash', 'quote': 'simultaneously promoting a five-thousand-dollar giveaway with rival OpenAI'}


def check(ctx):
    return ctx.require('antinuous_', r'our friends at @OpenAI are giving \$5k in Astra', r'partnering with rival OpenAI on Astra credit giveaways in the same post', note='The giveaway is in Astra credits, not cash.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
