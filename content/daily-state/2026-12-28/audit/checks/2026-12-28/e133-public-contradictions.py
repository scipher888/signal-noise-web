import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e133-public-contradictions', 'artifact': 'episode', 'type': 'comparison', 'story': 'Graczyk oversight clash', 'quote': 'the public keeps seeing sharp contradictions between calm official safety language and provocative internal views on autonomous force and non-human elites'}


def check(ctx):
    return ctx.need('anthropic2', ctx.find('anthropic2', r'Anthropic reiterated Monday that humans should make political decisions'), 'The source shows contrasting statements, not recurring public perception or organization-wide internal views.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
