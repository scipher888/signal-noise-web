import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e31-identity-at-heart', 'artifact': 'episode', 'type': 'opinion', 'story': 'LangChain Persistent Agents', 'quote': "That same multiplayer identity puzzle sits at the heart of LangChain's forty-two-minute white paper"}


def check(ctx):
    return ctx.need('langchain', ctx.find('langchain', r'Multiplayer permissions are hard to manage because every message in a session can come from a different person'), 'Whether multiplayer identity sits at the heart of the paper is interpretive.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
