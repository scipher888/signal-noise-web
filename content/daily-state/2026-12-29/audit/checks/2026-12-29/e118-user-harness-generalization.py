import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e118-user-harness-generalization', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Developer boycott', 'quote': 'models that argue against user harnesses'}


def check(ctx):
    q = ctx.find('gegam245074', r'Opus stops and starts arguing with Fable 5\.2')
    return ctx.fail('gegam245074', q, 'A single anecdote about one model arguing with another does not establish that models argue against user harnesses generally.') if q else ctx.need('gegam245074', None, 'Need evidence for the behavior and its scope.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
