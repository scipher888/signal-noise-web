import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e83-provider-prices', 'artifact': 'episode', 'type': 'attribution', 'story': 'API costs and quotas', 'quote': 'Compute Cheap listed an abliterated DeepSeek V4.1 Flash release at nine point four cents input, three tenths of a cent cached, and thirty-seven point five cents output per million tokens'}


def check(ctx):
    return ctx.require('claude2', r'DeepSeek V4\.1 Flash uncensored \(abliterated\) API pricing: \$0\.0938 input / \$0\.375 output per million tokens — Compute Cheap', r'Cached input costs 3\.2% of the input price \(\$0\.003 vs \$0\.0938 per million tokens\)', note='9.38 cents rounds to 9.4 cents.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
