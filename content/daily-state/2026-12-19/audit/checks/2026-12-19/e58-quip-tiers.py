import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e58-quip-tiers', 'artifact': 'episode', 'type': 'attribution', 'story': 'GPT-Live-1.2', 'quote': 'GPT-Live-1.2 Quip serves Free and Go users'}


def check(ctx):
    return ctx.require('openai', r'GPT[-‑]Live[-‑]1\.2 Quip is (?:now )?the default voice model for Free and Go users')


if __name__ == '__main__':
    run_cli(CLAIM, check)
