import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e63-mollick-coordination', 'artifact': 'episode', 'type': 'attribution', 'story': 'Capability debate', 'quote': 'Ethan Mollick took the calmer view, arguing that AI cyber coordination has worked better than feared'}


def check(ctx):
    return ctx.require('emollick', r'The AI cyber situation has been more orderly than the nightmare scenarios', r'Mythos galvanized government action', r'Cyber work with closed models seems to have mitigated risk', note='Supports Mollick’s attributed argument; the comparative tone is assessed separately.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
