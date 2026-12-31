import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e80-audit-revival', 'artifact': 'episode', 'type': 'attribution', 'story': 'Ramp audit', 'quote': 'a viral Polymarket Money X post revived a December twenty-first Ramp Economics Lab audit comparing DeepSeek against OpenAI and Anthropic'}


def check(ctx):
    return ctx.need('polymarketmoney', ctx.find('polymarketmoney', r'DeepSeek finds 34 security flaws.*10 for OpenAI and 8 for Anthropic'), 'The post repeats the comparison; the snapshots do not establish virality or renewed attention caused by the post.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
