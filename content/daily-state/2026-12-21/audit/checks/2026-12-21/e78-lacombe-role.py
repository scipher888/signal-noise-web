import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e78-lacombe-role', 'artifact': 'episode', 'type': 'attribution', 'story': 'Weight-space programming', 'quote': 'Google ecosystem advocate Olivier Lacombe celebrated builders using Gemini four Neon to modify Gemma open weights without gradients'}


def check(ctx):
    return ctx.require('o_lacombe', r'Google / DeepMind-ecosystem developer advocate context', r'@o_lacombe:.*exciting to watch the community use frontier models \(like Gemini 4 Neon\).*modify Gemma and other open-weight models.*gradient-free weight-space programming', note='An advocate’s account, not benchmark evidence.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
