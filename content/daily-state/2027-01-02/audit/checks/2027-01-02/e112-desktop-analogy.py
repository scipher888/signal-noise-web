import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e112-desktop-analogy', 'artifact': 'episode', 'type': 'comparison', 'story': 'Ajax and Odysseus commentary', 'quote': 'Just as desktop computing opened up once lean systems were paired with sharper local tooling, small open models combined with tight harnesses are breaking the assumption that only massive cloud endpoints can drive capable agent loops'}


def check(ctx):
    return ctx.need('pewdiepie2', ctx.find('pewdiepie2', r'calling tools through the Odysseus harness, and it runs entirely on your own hardware'), 'The local example does not establish the historical analogy or the broader trend.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
