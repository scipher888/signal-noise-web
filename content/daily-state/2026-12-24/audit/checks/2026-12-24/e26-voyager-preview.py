import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e26-voyager-preview', 'artifact': 'episode', 'type': 'qualifier', 'story': 'GPT-Ada showcase', 'quote': 'a company preview of its gated Voyager model GPT-Ada'}


def check(ctx):
    return ctx.require('openai', r'we.re sharing a deeper preview', r'Through OpenAI Voyager.*select companies and research organizations earlier access', r'One of the first models in the program is GPT[‑-]Ada')


if __name__ == '__main__':
    run_cli(CLAIM, check)
