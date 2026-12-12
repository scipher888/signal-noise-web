import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e47-science-and-index', 'artifact': 'episode', 'type': 'comparison', 'story': 'Persistent mode', 'quote': 'slipping on science benchmarks and overall index scores'}


def check(ctx):
    q = ctx.find('gpt2', r'in Terminal-Bench-Science, GPT-6\.3 Astra scores 79% in persistent reasoning, 4 points below max')
    if q and ctx.find('gpt2', r'GPT-6\.3 Astra scores 63 in this mode, between xhigh and max') and ctx.find('gpt2', r'With max effort, GPT-6\.3 Astra gains 2 points over GPT-6\.2 Astra to 64'):
        return ctx.fail('gpt2', q, 'The index fell from 64 to 63, but the cited report shows a decline on one named science benchmark, not multiple science benchmarks.')
    return ctx.need('gpt2', q, 'Verify the number of science benchmarks and the index comparison.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
