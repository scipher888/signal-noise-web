import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e08-selected-rivals', 'artifact': 'episode', 'type': 'comparison', 'story': 'API costs and quotas', 'quote': 'DeepSeek V4.1 Flash pricing undercuts rivals'}


def check(ctx):
    return ctx.require('claude2', r'Selected providers with higher real cost for uncensored \(abliterated\) DeepSeek V4\.1 Flash', note='Supports the comparison only against selected providers of the same variant.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
