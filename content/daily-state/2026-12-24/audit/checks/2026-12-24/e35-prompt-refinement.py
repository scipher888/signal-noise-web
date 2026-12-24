import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e35-prompt-refinement', 'artifact': 'episode', 'type': 'attribution', 'story': 'GPT-Ada showcase', 'quote': 'refining scenes through prompt dialogue'}


def check(ctx):
    return ctx.require('openai', r'go back and forth with GPT[‑-]Ada.*refining individual details through follow-up prompts')


if __name__ == '__main__':
    run_cli(CLAIM, check)
