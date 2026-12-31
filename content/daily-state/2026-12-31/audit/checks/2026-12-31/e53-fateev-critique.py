import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e53-fateev-critique', 'artifact': 'episode', 'type': 'attribution', 'story': 'Gemini breach', 'quote': "Commentator Alexey Fateev accused him of reversing his recent opposition to compute caps right after a rival's hack to lock out startups and open-weight labs"}


def check(ctx):
    return ctx.require('superalesha', r'@superalesha:', r'about face from just 30 days ago', r'argued AGAINST hard compute caps', r'now that Google DeepMind gets hacked', r'small labs, startups, and open weights models will be doomed', r'ban everyone else from competing with Anthropic', note='Accusation, not verified intent or policy effect.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
