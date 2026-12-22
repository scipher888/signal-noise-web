import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't09-chip-design-score', 'artifact': 'takeaways', 'type': 'number', 'story': 'OpenAI Voyager', 'quote': '37.1 chip-design GDPx score'}


def check(ctx):
    return ctx.require('openai', r'chip design portion of GDPx', r'GPT-Ada scores 37\.1 in persistent mode')


if __name__ == '__main__':
    run_cli(CLAIM, check)
