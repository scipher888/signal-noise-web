import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e54-code-line-count', 'artifact': 'episode', 'type': 'number', 'story': 'Organizational Agents', 'quote': 'wrote two and a half million lines of code'}


def check(ctx):
    return ctx.require('mollick', r'They built an org chart on their own, broke into teams, and wrote 2\.5 million lines of code')


if __name__ == '__main__':
    run_cli(CLAIM, check)
