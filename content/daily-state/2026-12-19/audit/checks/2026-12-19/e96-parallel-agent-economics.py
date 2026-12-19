import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e96-parallel-agent-economics', 'artifact': 'episode', 'type': 'opinion', 'story': 'Gemini Helium', 'quote': "Matching flagship scores at roughly a third of Opus's task cost turns parallel agent loops from a luxury into routine infrastructure"}


def check(ctx):
    return ctx.need('artificialanlys', ctx.find('artificialanlys', r'level with Claude Opus 5\.5.*~32% of Opus.s Cost per Task'), 'A benchmark cost ratio does not establish adoption or operating economics in production.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
