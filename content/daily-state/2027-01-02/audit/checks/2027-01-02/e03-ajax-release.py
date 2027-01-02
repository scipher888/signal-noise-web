import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e03-ajax-release', 'artifact': 'episode', 'type': 'attribution', 'story': 'Ajax and Odysseus', 'quote': 'PewDiePie releasing open-weight Ajax nine B and Odysseus after OpenAI bans'}


def check(ctx):
    return ctx.need('framing', ctx.find('framing', r'STORY: PewDiePie Releases Open-Weight Ajax-9B'), 'Check the joint release chronology and preserve the attribution of the bans to PewDiePie.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
