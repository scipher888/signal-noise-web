import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't10-text-only-modality', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Amazon Ergo', 'quote': 'remains text-only'}


def check(ctx):
    return ctx.require('amazon', r'\btext[- ]only\b|supported modalities\s*[:=]?\s*text\s*\(only\)', note='The supplied AWS specifications do not list modalities.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
