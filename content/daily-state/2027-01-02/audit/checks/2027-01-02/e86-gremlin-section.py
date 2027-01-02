import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e86-gremlin-section', 'artifact': 'episode', 'type': 'attribution', 'story': 'Grok terms', 'quote': "Commentator Token Gremlin spotlighted Section four of SpaceXSI's October twenty twenty-six consumer terms"}


def check(ctx):
    q = ctx.find('tokengremlin', r'Everything you send to Grok.*irrevocable, perpetual, transferable')
    return ctx.ok('tokengremlin', q, 'The post quotes the clause even without naming its section number.') if q and ctx.find('tokengremlin', r'consumer Terms of Service, updated October 27, 2026') and ctx.find('grok5', r'4\. User Content') and ctx.find('grok5', r'you grant an irrevocable, perpetual, transferable') else ctx.need('tokengremlin', q, 'Identify the clause and confirm the version.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
