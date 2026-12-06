import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e12-benchmark-link', 'artifact': 'episode', 'type': 'attribution', 'story': 'Self-sustaining agents', 'quote': 'pointing back to his 2023 Modern Turing Test and a new Andon Labs benchmark'}


def check(ctx):
    return ctx.require('mustafasuleyman', r'I proposed this approach back in 2023', r'I called it The Modern Turing Test', r'^This new Andon Labs benchmark is one to watch', note='Suleyman calls it a new benchmark; a reply, not his visible post, names Andon Labs.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
