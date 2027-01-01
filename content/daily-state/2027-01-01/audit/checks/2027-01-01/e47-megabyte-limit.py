import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e47-megabyte-limit', 'artifact': 'episode', 'type': 'number', 'story': 'OpenAI telemetry', 'quote': 'up to one megabyte of plaintext local Git diffs per turn'}


def check(ctx):
    return ctx.support_or_contradict('chatgpt', r'up to 1 MB \(1,000,000 bytes\) of plaintext local workspace diffs per turn', r'up to 1 MiB \(1,048,576 bytes\) of plaintext local workspace diffs per turn', 'MB and MiB are different units.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
