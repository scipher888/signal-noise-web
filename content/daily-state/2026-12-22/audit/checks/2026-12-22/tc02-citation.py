import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'tc02-citation', 'artifact': 'takeaways', 'type': 'citation', 'story': 'takeaway 2', 'quote': None}
URL = 'https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6'
ALLOWED = ['https://anthropic.com/news/updating-claudes-constitution', 'https://anthropic.com/research/ai-changing-ai-research', 'https://openai.com/index/next-generation-game-development', 'https://openai.com/index/voyager/', 'https://rameznaam.com/p/what-happens-when-ai-aligns-itself', 'https://simonwillison.net/2026/Dec/21/claude-5-6', 'https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6', 'https://www.theverge.com/ai-artificial-intelligence/1060317/claude-opus-sonnet-5-6-ai-restrictions', 'https://x.com/AmandaAskell/status/2135103250059989411', 'https://x.com/AnthropicAI/status/2135070130212159638', 'https://x.com/AnthropicAI/status/2135163825662177436', 'https://x.com/Da7_Tech/status/2135031278906880051', 'https://x.com/Miles_Brundage/status/2135122910713192957', 'https://x.com/Miles_Brundage/status/2135262752948273523', 'https://x.com/OpenAI/status/2135014448427565210', 'https://x.com/QuixiAI/status/2135115794841477169', 'https://x.com/SemiAnalysis_/status/2135097998149394837', 'https://x.com/TheZvi/status/2135036977305043053', 'https://x.com/dummerspast39/status/2135036598995616054', 'https://x.com/emollick/status/2135097816351699390', 'https://x.com/gdb/status/2135039666764259504', 'https://x.com/kimmonismus/status/2135044034691227922', 'https://x.com/michele_merelli/status/2135333445949923730', 'https://x.com/ramez/status/2135138054960754750', 'https://x.com/ramez/status/2135172530004693387', 'https://x.com/ramez/status/2135210627174121858', 'https://x.com/sama/status/2135018874408239401', 'https://x.com/simonw/status/2135160944611459135', 'https://x.com/swyx/status/2135134970553528709']


def check(ctx):
    if URL and URL in ALLOWED:
        return ctx.ok(None, None, 'Takeaway 2 cites ' + URL + ', which is listed in the episode sources.json.')
    return ctx.fail(None, None, 'Takeaway 2 cites %s, which is not in the episode sources.json.' % (URL or 'no URL'))


if __name__ == '__main__':
    run_cli(CLAIM, check)
