import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e93-critics-rights', 'artifact': 'episode', 'type': 'attribution', 'story': 'Grok terms', 'quote': 'Critics argue pasting proprietary repositories or letting agents act under those terms hands away sweeping permanent rights'}


def check(ctx):
    return ctx.need('tokengremlin', ctx.find('tokengremlin', r'Every prompt, every file and every line of code you paste into the consumer app is SpaceXSI.s to use forever'), 'This supports the pasted-code concern, not the claim that merely allowing agent actions grants those rights.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
