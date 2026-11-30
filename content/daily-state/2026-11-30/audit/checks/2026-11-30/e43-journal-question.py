import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e43-journal-question', 'artifact': 'episode', 'type': 'attribution', 'story': 'Bottega', 'quote': 'Developers on X also asked whether wiping the transcript causes small models to retry dead-end fixes unless failed attempts and their reasons are explicitly pinned in the journal'}


def check(ctx):
    return ctx.require('istdrc', r'After a screen rebuild, does Qwen ever retry an approach it already ruled out', r'whether it retries the same dead end', r'pin one line in the journal: what failed and why', note='Replies pose a test and suggest a remedy; they do not report a reproduced failure.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
