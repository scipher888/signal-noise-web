import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e37-yesterdays-tooling', 'artifact': 'episode', 'type': 'opinion', 'story': 'LangChain Persistent Agents', 'quote': "its breakdown explains why yesterday's tooling no longer fits"}


def check(ctx):
    return ctx.need('langchain', ctx.find('langchain', r'For simpler chat-based agents, the infrastructure was not complicated'), 'Whether prior tooling no longer fits is an editorial judgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
