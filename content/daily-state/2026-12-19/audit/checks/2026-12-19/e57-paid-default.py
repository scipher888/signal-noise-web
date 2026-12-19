import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e57-paid-default', 'artifact': 'episode', 'type': 'qualifier', 'story': 'GPT-Live-1.2', 'quote': 'it becomes the default voice model across paid ChatGPT tiers, Codex, and Dots'}


def check(ctx):
    return ctx.support_or_contradict('openai', r'GPT[-‑]Live[-‑]1\.2 is now the default voice model.*all paid tiers including Go', r'GPT[-‑]Live[-‑]1\.2 Quip is now the default voice model for Free and Go users', 'The regular model is default for Plus, Pro, Business, and Enterprise, not Go; Go has Quip.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
