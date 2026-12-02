import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e72-ergo-text-only', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Ergo', 'quote': 'Ergo is also text-only'}


def check(ctx):
    return ctx.require('amazon', r'\btext[- ]only\b|supported modalities\s*[:=]?\s*text\s*\(only\)', note='Text-token pricing does not establish exclusive modality support.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
