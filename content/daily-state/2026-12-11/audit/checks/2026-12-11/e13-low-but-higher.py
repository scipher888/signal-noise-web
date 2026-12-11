import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e13-low-but-higher', 'artifact': 'episode', 'type': 'attribution', 'story': 'Anthropic risk update', 'quote': 'Yesterday, it kept the low label while warning risk has climbed because its unreleased Model Seven is harder to assess'}


def check(ctx):
    return ctx.require('anthropic', r'Published\s*Dec 10, 2026', r'catastrophic risk from misalignment is “low” but has increased since August', r'Model 7.*?inherently harder than before to be confident in our assessments', r'internal deployment of Model 7', note='Yesterday is relative to the stated December 11 episode date.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
