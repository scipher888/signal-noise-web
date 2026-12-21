import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e49-fable-tradeoff', 'artifact': 'episode', 'type': 'comparison', 'story': 'DeClaude backlash', 'quote': "saying Anthropic's controlling behavior outweighed even Fable's unmatched front-end design"}


def check(ctx):
    return ctx.require('anthropic2', r'something I care about more than access to your models and intelligence: I want your grossly inappropriate, controlling behavior out of my life', r'no other agent is quite as good at front-end design as Fable')


if __name__ == '__main__':
    run_cli(CLAIM, check)
