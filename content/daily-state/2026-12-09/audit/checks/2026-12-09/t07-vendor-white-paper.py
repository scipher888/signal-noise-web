import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't07-vendor-white-paper', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'LangSmith white paper', 'quote': 'a vendor white paper pitching its LangSmith platform'}


def check(ctx):
    return ctx.require('langchain', r'In this white paper, we.ll discuss.*?how LangSmith, the platform for agent engineering, is uniquely suited')


if __name__ == '__main__':
    run_cli(CLAIM, check)
