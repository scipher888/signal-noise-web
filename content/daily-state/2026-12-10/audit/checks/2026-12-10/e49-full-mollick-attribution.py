import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e49-full-mollick-attribution', 'artifact': 'episode', 'type': 'attribution', 'story': 'Efficiency comparisons', 'quote': "On X, Wharton professor Ethan Mollick, interpreting OpenAI's numbers without independent replication, noted that a median of zero point three three watt-hours sits right where language models were two years ago and roughly matches a 2009 Google search, even though today's models do far more inference work per request"}


def check(ctx):
    q = ctx.find('emollick', r'median query of 0\.33 Wh is exactly where LLMs were two years ago.*?Google search back in 2009.*?a lot more inference per query')
    affiliation = ctx.find('emollick', r'Wharton.*?without independent replication')
    if not q or not affiliation:
        return ctx.need('emollick', q or affiliation, 'Comparison or replication caveat not established.')
    if not ctx.find('emollick', r'\bprofessor\b'):
        return ctx.need('emollick', affiliation, 'The attributed comparisons are supported; the professor title is not stated.')
    return ctx.ok('emollick', q, affiliation)


if __name__ == '__main__':
    run_cli(CLAIM, check)
