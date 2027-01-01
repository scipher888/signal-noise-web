import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e110-hugging-face-release', 'artifact': 'episode', 'type': 'attribution', 'story': 'River one', 'quote': 'River AI, led by former xAI co-founder Igor Babuschkin, released open weights on Hugging Face for River one Base'}


def check(ctx):
    q = ctx.find('drtomslens', r'at River AI, led by Igor Babuschkin \(cofounder of xAI')
    if not q:
        return ctx.need('drtomslens', None, 'Verify leadership attribution.')
    return ctx.require('river', r'We are releasing the complete open weights of River-1-Base on Hugging Face', note=q)


if __name__ == '__main__':
    run_cli(CLAIM, check)
