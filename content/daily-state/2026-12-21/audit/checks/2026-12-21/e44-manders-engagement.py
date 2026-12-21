import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e44-manders-engagement', 'artifact': 'episode', 'type': 'attribution', 'story': 'DeClaude backlash', 'quote': 'Josh Manders drew over eighteen thousand likes contrasting labs training on vast public data with restricting user topics'}


def check(ctx):
    return ctx.require('joshmanders', r'@joshmanders:.*other labs trained their models on.*tell us what we are privileged to use', r'(?:over|more than) 18[,.]?000 likes|\b(?:18[,.](?:00[1-9]|0[1-9]\d|[1-9]\d\d)|19[,.]\d{3}) likes', r'\bpublic data\b')


if __name__ == '__main__':
    run_cli(CLAIM, check)
