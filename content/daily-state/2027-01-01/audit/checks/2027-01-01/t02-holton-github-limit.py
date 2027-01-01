import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't02-holton-github-limit', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Git diff uploads', 'quote': 'Clark Holton and GitHub reports showed recent ChatGPT and Codex Desktop apps uploaded up to one megabyte of plaintext local Git diffs per turn with training and analytics disabled'}


def check(ctx):
    q = ctx.find('chatgpt', r'up to 1 MiB \(1,048,576 bytes\) of plaintext local workspace diffs per turn')
    return ctx.fail('chatgpt', q, 'Holton reports one mebibyte, not one decimal megabyte; the GitHub live tests also did not establish that ceiling independently.') if q else ctx.need('chatgpt', None, 'Verify ceiling and evidence attribution.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
