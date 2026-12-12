import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e32-token-price', 'artifact': 'episode', 'type': 'comparison', 'story': 'Persistent mode', 'quote': 'cheaper tokens'}


def check(ctx):
    q = ctx.find('gpt2', r'Below 272K input tokens, GPT-6\.3 Astra is priced at \$8/\$40, same as GPT-6\.2 Astra')
    if q:
        return ctx.fail('gpt2', q, 'Lower benchmark cost per task is not a reduction in base per-token prices versus GPT-6.2 Astra.')
    return ctx.need('gpt2', None, 'Identify the per-token price baseline.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
