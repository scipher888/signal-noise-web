import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e81-router-price', 'artifact': 'episode', 'type': 'number', 'story': 'DeepSeek Flash', 'quote': 'OpenRouter, where pricing starts at three point six cents per million input tokens and fifty cents per million output tokens'}


def check(ctx):
    return ctx.require('framing', r'OpenRouter.*(?:from|starts? at).*\$0\.036.*(?:million|1M).*input.*\$0\.50\b.*(?:million|1M).*output', note='The supplied framing names live pricing but gives no rates.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
