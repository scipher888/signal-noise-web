import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e55-lambert-tools', 'artifact': 'episode', 'type': 'attribution', 'story': 'Developer boycott', 'quote': 'researcher Nathan Lambert switched seamlessly to Gemini Neon, Antigravity, and Perplexity Computer'}


def check(ctx):
    return ctx.require('natolambert', r'AI researcher at Allen Institute for AI', r'Replacing my Claude usage fully with Gemini Neon, Antigravity, and Perplexity Computer has been seamless', note='Lambert’s account of his own workflow.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
