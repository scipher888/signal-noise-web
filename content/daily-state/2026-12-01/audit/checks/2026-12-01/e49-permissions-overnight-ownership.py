import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e49-permissions-overnight-ownership', 'artifact': 'episode', 'type': 'opinion', 'story': 'Workflow Handoffs', 'quote': "raising basic questions over who owns an agent's permissions and overnight runs"}


def check(ctx):
    q = ctx.find('emollick', r'When a team shares agents, someone has to own the agent.s permissions, its instructions and what it does overnight')
    return ctx.need('emollick', q, 'An X commenter raises this accountability question; its broader significance is judgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
