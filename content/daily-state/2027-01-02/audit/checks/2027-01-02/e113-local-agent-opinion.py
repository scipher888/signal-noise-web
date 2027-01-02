import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e113-local-agent-opinion', 'artifact': 'episode', 'type': 'opinion', 'story': 'Ajax and Odysseus commentary', 'quote': 'small open models combined with tight harnesses are breaking the assumption that only massive cloud endpoints can drive capable agent loops'}


def check(ctx):
    return ctx.need('pewdiepie2', ctx.find('pewdiepie2', r'calling tools through the Odysseus harness'), 'Editorial generalization from a local example.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
