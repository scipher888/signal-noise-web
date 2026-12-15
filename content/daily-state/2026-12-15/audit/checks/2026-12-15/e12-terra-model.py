import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e12-terra-model', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Skydive', 'quote': 'Powered by GPT-6.1 Terra'}


def check(ctx):
    return ctx.require('openai', r'Skydive.s response time is.*using the same model with existing ChatGPT computer use \(GPT[-‑]6\.1 Terra on the Fast tier\)')


if __name__ == '__main__':
    run_cli(CLAIM, check)
