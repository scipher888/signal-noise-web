import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e46-multi-day-goals', 'artifact': 'episode', 'type': 'qualifier', 'story': 'LangChain Persistent Agents', 'quote': 'persistent agents pursue multi-day goals'}


def check(ctx):
    return ctx.require('langchain', r'Persistent agents work toward a goal over hours or days', r'The Deep Agents harness plans and delegates multi-day work', note='Multi-day work is a capability, not a minimum duration.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
