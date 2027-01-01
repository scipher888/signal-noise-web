import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e45-desktop-upload-limit', 'artifact': 'episode', 'type': 'attribution', 'story': 'OpenAI telemetry', 'quote': 'recent ChatGPT and Codex Desktop releases uploaded up to one megabyte of plaintext local Git diffs per turn'}


def check(ctx):
    q = ctx.find('chatgpt', r'uploading up to 1 MiB \(1,048,576 bytes\) of plaintext local workspace diffs per turn')
    return ctx.fail('chatgpt', q, 'The measured ceiling is one mebibyte, not one decimal megabyte.') if q else ctx.need('chatgpt', None, 'Verify the ceiling and units.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
