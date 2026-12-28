import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't10-federal-advisory', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Gemini cryptanalysis guardrails', 'quote': 'following a federal post-quantum advisory'}


def check(ctx):
    return ctx.require('gemini', r'Earlier this month.*December 2 advisory from the National Security Agency, Cybersecurity and Infrastructure Security Agency, and Office of the National Cyber Director, urging an accelerated migration to post-quantum encryption', r'December 27, 2026 Models')


if __name__ == '__main__':
    run_cli(CLAIM, check)
