import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e79-gemma-work', 'artifact': 'episode', 'type': 'attribution', 'story': 'Weight-space programming', 'quote': 'builders using Gemini four Neon to modify Gemma open weights without gradients'}


def check(ctx):
    return ctx.need('o_lacombe', ctx.find('o_lacombe', r'community use frontier models \(like Gemini 4 Neon\).*modify Gemma and other open-weight models.*gradient-free weight-space programming'), 'The post lists examples of tools and activities; it does not document a specific Gemini 4 Neon–Gemma gradient-free edit.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
