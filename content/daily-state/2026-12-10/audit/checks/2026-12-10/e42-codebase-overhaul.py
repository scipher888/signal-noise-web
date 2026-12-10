import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e42-codebase-overhaul', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Heavy workloads', 'quote': 'like asking Codex to overhaul a codebase'}


def check(ctx):
    return ctx.require('openai', r'ChatGPT or Codex query depends on the query', r'If you’re overhauling code, you’re going to use far more resources than if you’re asking ChatGPT for recipe advice')


if __name__ == '__main__':
    run_cli(CLAIM, check)
