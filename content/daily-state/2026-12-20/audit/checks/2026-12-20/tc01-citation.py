import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'tc01-citation', 'artifact': 'takeaways', 'type': 'citation', 'story': 'takeaway 1', 'quote': None}
URL = 'https://www.npr.org/2026/12/19/nx-s1-6081685/openai-anthropic-prioritized-winning-over-safety'
ALLOWED = ['https://compute.cheap/models/deepseek-v4-1-flash', 'https://dumpclaude.com/', 'https://github.com/openai/math/tree/82134501e62799757b9ca899d24403885c3dd1bf/preprints/The-rank-conjecture-of-Birch-and-Swinnerton-Dyer-for-elliptic-curves-over-Q-December-19-2026', 'https://github.com/the-shop/mitnc', 'https://lukasschwab.me/blog/gen/dont-pay-claude-api-rates.html', 'https://www.npr.org/2026/12/19/nx-s1-6081685/openai-anthropic-prioritized-winning-over-safety', 'https://x.com/Haleeeemahh/status/2134462569037369426', 'https://x.com/Jtyles/status/2134296828879212923', 'https://x.com/Kalshi/status/2134355332054855774', 'https://x.com/MIEm1enssm/status/2134330838104113390', 'https://x.com/Polymarket/status/2134335386981749071', 'https://x.com/SumolaIdowu/status/2134614099686215854', 'https://x.com/buckleyplanet/status/2134605360111435876', 'https://x.com/dummerspast39/status/2134432173461582298', 'https://x.com/fchollet/status/2134320626232123636', 'https://x.com/natolambert/status/2134323421626404967', 'https://x.com/ramez/status/2134439575464628440', 'https://x.com/tQuietEngineer/status/2134519295443140846', 'https://x.com/texhnogatsby/status/2134416642524553638']


def check(ctx):
    if URL and URL in ALLOWED:
        return ctx.ok(None, None, 'Takeaway 1 cites ' + URL + ', which is listed in the episode sources.json.')
    return ctx.fail(None, None, 'Takeaway 1 cites %s, which is not in the episode sources.json.' % (URL or 'no URL'))


if __name__ == '__main__':
    run_cli(CLAIM, check)
