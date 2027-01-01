import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e72-raw-analytics', 'artifact': 'episode', 'type': 'attribution', 'story': 'OpenAI telemetry', 'quote': 'raw unredacted diffs were collected under analytics'}


def check(ctx):
    return ctx.require('chatgpt', r'uploading up to 1 MiB.*plaintext local workspace diffs.*analytics-events', r'No filename filtering or secret redaction runs')


if __name__ == '__main__':
    run_cli(CLAIM, check)
