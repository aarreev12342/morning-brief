"""Everything you are likely to edit lives in this file.

build_brief.py does the work; this file only holds settings and word lists.
"""

# ---------- News sources (name -> RSS URL) ----------
FEEDS = {
    'ET Markets': 'https://economictimes.indiatimes.com/markets/rssfeeds/1977021501.cms',
    'ET Top Stories': 'https://economictimes.indiatimes.com/rssfeedstopstories.cms',
    'Mint Markets': 'https://www.livemint.com/rss/markets',
    'Mint Companies': 'https://www.livemint.com/rss/companies',
    'Inc42': 'https://inc42.com/feed/',
    # Added for stock news. Not yet verified: if one is wrong it shows under "Did not load".
    'ET Stocks': 'https://economictimes.indiatimes.com/markets/stocks/rssfeeds/2146842.cms',
    'BusinessLine Markets': 'https://www.thehindubusinessline.com/markets/stock-markets/feeder/default.rss',
    # Primary sources (regulators). Unverified addresses: if one is wrong or blocks bots it shows under "Did not load".
    'RBI press releases': 'https://www.rbi.org.in/pressreleases_rss.xml',
    'SEBI releases': 'https://www.sebi.gov.in/sebirss.xml',
}

# Optional sources widen the range (opinion, explainers, technology, world economy, sectors, wealth).
# All addresses are UNVERIFIED. A failing optional source never lowers the data-quality grade; it is listed quietly in the footer.
FEEDS_OPTIONAL = {
    'Business Standard Markets': 'https://www.business-standard.com/rss/markets-106.rss',      # returned HTTP 403 to the build
    'Business Standard Companies': 'https://www.business-standard.com/rss/companies-101.rss',  # returned HTTP 403 to the build
    'Damodaran': 'https://aswathdamodaran.blogspot.com/feeds/posts/default',
    'Farnam Street': 'https://fs.blog/feed/',
    'Planet Money': 'https://feeds.npr.org/510289/podcast.xml',
    'Marginal Revolution': 'https://marginalrevolution.com/feed',
    'Project Syndicate': 'https://www.project-syndicate.org/rss',
    'Mint Opinion': 'https://www.livemint.com/rss/opinion',
    'ET Opinion': 'https://economictimes.indiatimes.com/opinion/rssfeeds/897228639.cms',
    'BusinessLine Opinion': 'https://www.thehindubusinessline.com/opinion/feeder/default.rss',
    'BBC Business': 'https://feeds.bbci.co.uk/news/business/rss.xml',
    'Guardian Business': 'https://www.theguardian.com/business/rss',
    'Economist Finance': 'https://www.economist.com/finance-and-economics/rss.xml',
    'BBC Technology': 'https://feeds.bbci.co.uk/news/technology/rss.xml',
    'BBC Science': 'https://feeds.bbci.co.uk/news/science_and_environment/rss.xml',
    'Mint Technology': 'https://www.livemint.com/rss/technology',
    'ET Tech': 'https://economictimes.indiatimes.com/tech/rssfeeds/13357270.cms',
    'BusinessLine Info-tech': 'https://www.thehindubusinessline.com/info-tech/feeder/default.rss',
    'Mint Industry': 'https://www.livemint.com/rss/industry',
    'ET Industry': 'https://economictimes.indiatimes.com/industry/rssfeeds/13352306.cms',
    'Mint Money': 'https://www.livemint.com/rss/money',
    'ET Wealth': 'https://economictimes.indiatimes.com/wealth/rssfeeds/837555174.cms',
    'ET Economy': 'https://economictimes.indiatimes.com/news/economy/rssfeeds/1373380680.cms',
    'BusinessLine Economy': 'https://www.thehindubusinessline.com/economy/feeder/default.rss',
}
# Opinion and explainer sources go straight to their desk whatever the topic.
SOURCE_DESK_FIRST = {
    'Damodaran': 'Learn: Concepts & Explainers', 'Farnam Street': 'Learn: Concepts & Explainers',
    'Planet Money': 'Learn: Concepts & Explainers',
    'Marginal Revolution': 'Ideas & Opinion', 'Project Syndicate': 'Ideas & Opinion', 'Mint Opinion': 'Ideas & Opinion',
    'ET Opinion': 'Ideas & Opinion', 'BusinessLine Opinion': 'Ideas & Opinion',
}
# Topical sources: used only when no finance rule matched the headline (so a deal stays a deal).
SOURCE_DESK_FALLBACK = {
    'BBC Business': 'Global Economy & Geopolitics', 'Guardian Business': 'Global Economy & Geopolitics',
    'Economist Finance': 'Global Economy & Geopolitics',
    'BBC Technology': 'Technology & Science', 'BBC Science': 'Technology & Science', 'Mint Technology': 'Technology & Science',
    'ET Tech': 'Technology & Science', 'BusinessLine Info-tech': 'Technology & Science',
    'Mint Industry': 'Sectors & Industries', 'ET Industry': 'Sectors & Industries',
    'Mint Money': 'Wealth & Personal Finance', 'ET Wealth': 'Wealth & Personal Finance',
    'ET Economy': 'Macro Indicators', 'BusinessLine Economy': 'Macro Indicators',
}
# Slow-moving sources are kept longer than the default 48 hours (hours).
SOURCE_MAX_AGE_HOURS = {'Damodaran': 24 * 30, 'Farnam Street': 24 * 10, 'Planet Money': 24 * 8, 'Marginal Revolution': 72,
                        'Project Syndicate': 96, 'Economist Finance': 72}
NON_LEAD_DESKS = {'Learn: Concepts & Explainers', 'Ideas & Opinion', 'Wealth & Personal Finance', 'Technology & Science',
                  'Sectors & Industries', 'Global Economy & Geopolitics'}

ITEMS_PER_SOURCE = 12      # newest N items taken from each feed
MAX_AGE_HOURS = 48         # ignore anything older than this
MAX_TOP_DEALS = 5
MAX_PER_RADAR_CATEGORY = 6
MAX_PER_DESK = 5
DESK_CAPS = {'Market Pulse & Global Cues': 4}   # per-desk override of MAX_PER_DESK
# Stock-news desks are decided by the headline only (summaries often mention 'upgrades' etc. in passing).
SUMMARY_PASS_SKIP = {'Learn: Concepts & Explainers', 'Technology & Science', 'Global Economy & Geopolitics', 'Sectors & Industries', 'Wealth & Personal Finance', 'Ideas & Opinion', 'Private Credit & Distressed Debt', 'Finance Logic & Market Structure', 'Companies & Earnings', 'Companies & Strategy', 'Broker Calls & Stock Movers', 'Corporate Actions',
                     'Trading Ideas (low priority)'}
AI_MAX_STORIES = 4         # how many top stories get Gemini-written concepts
GEMINI_MODEL = 'gemini-3.8-flash'   # change here if Google renames the model

# ---------- Market tables (name -> Yahoo Finance symbol) ----------
# Global index board, grouped by region (name -> Yahoo Finance symbol).
# MSCI indices have no free Yahoo data, so ETFs that track them are used as proxies.
GLOBAL_INDICES = {
    'India': {
        'Nifty 50': '^NSEI', 'Sensex': '^BSESN', 'Nifty Bank': '^NSEBANK',
        'Nifty IT': '^CNXIT', 'Nifty Midcap 50': '^NSEMDCP50',
    },
    'US': {
        'S&P 500': '^GSPC', 'Nasdaq Composite': '^IXIC', 'Nasdaq 100': '^NDX',
        'Dow Jones': '^DJI', 'Russell 2000': '^RUT',
    },
    'Europe': {
        'FTSE 100': '^FTSE', 'DAX': '^GDAXI', 'CAC 40': '^FCHI',
        'Euro Stoxx 50': '^STOXX50E', 'STOXX Europe 600': '^STOXX',
    },
    'Asia-Pacific': {
        'Nikkei 225': '^N225', 'Hang Seng': '^HSI', 'Shanghai Composite': '000001.SS',
        'KOSPI': '^KS11', 'S&P/ASX 200': '^AXJO',
    },
    'Global / EM (ETF proxies)': {
        'MSCI World (URTH)': 'URTH', 'MSCI Emerging Mkts (EEM)': 'EEM',
        'MSCI India (INDA)': 'INDA', 'MSCI ACWI (ACWI)': 'ACWI',
    },
}

# Volatility, rates, currency, commodities.
MACRO = {
    'India VIX': '^INDIAVIX',
    'US VIX': '^VIX',
    'US 10Y yield (%)': '^TNX',
    'Dollar index': 'DX-Y.NYB',
    'USD/INR': 'INR=X',
    'Brent crude ($)': 'BZ=F',
    'Gold ($/oz)': 'GC=F',
    'Silver ($/oz)': 'SI=F',
}

WATCHLIST = {
    'Max Healthcare': 'MAXHEALTH.NS',
    'Bharat Electronics': 'BEL.NS',
    'Reliance': 'RELIANCE.NS',
    'HDFC Bank': 'HDFCBANK.NS',
    'TCS': 'TCS.NS',
    'Bajaj Finance': 'BAJFINANCE.NS',
}

# Real sector-index moves (replaces the old placeholder "Watch" table).
# If Yahoo does not return one of these it simply shows under "Did not load".
SECTORS = {
    'Banks': '^NSEBANK',
    'IT': '^CNXIT',
    'Pharma': '^CNXPHARMA',
    'FMCG': '^CNXFMCG',
    'Auto': '^CNXAUTO',
    'Metals': '^CNXMETAL',
    'Energy': '^CNXENERGY',
}

# ---------- Headline filters ----------
NON_FINANCE_WORDS = [
    'bollywood', 'movie', 'film', 'cricket', 'football', 'celebrity',
    'election', 'riot', 'murder', 'crime', 'viral', 'gold paste',
    'emergency fund', 'retiree', 'leave encashment', 'oral gift',
    'fake commute', 'separation push', 'russia trip', 'peter lynch',
    'warren buffett', 'dussehra', 'diwali', 'smart kitchens', 'pf limit',
    'data breach claims', 'labour law', 'wedding', 'et wealth',
]

# Dropped completely when the HEADLINE contains one of these (lifestyle / retail-content noise).
DROP_HEADLINE_WORDS = ["here's how", 'banks open or closed', 'bank holiday', 'wedding',
                       'buys property', 'buys apartment', 'buys flat', 'buys bungalow', 'buys villa', 'buys house',
                       'buys penthouse', 'property purchase', 'purchases property', 'buys luxury']

# ---------- Desk rules (core list) ----------
# Checked top to bottom, first match wins. Each entry: (desk, radar_category, words)
# radar_category is None for desks that are not "deals".
# Headlines are checked first (more reliable); only if nothing matches does it look at the
# longer summary text (and the Earnings desk is skipped in that second pass).
DESK_RULES = [
    ('Learn: Concepts & Explainers', None, ['explained', 'explainer', 'decoded', 'demystified', 'demystifying', 'primer',
        'simple guide', 'in simple terms', '101', 'what is a', 'what is an', 'how does a', 'how do banks'], True),
    ('Market Pulse & Global Cues', None, ['global market today', 'asian stocks', 'global equities', 'results today',
        'q2 results today', 'q3 results today', 'q1 results today', 'q4 results today', "mutual funds' nifty",
        '& more'], True),
    ('Companies & Earnings', None, ['steep losses', 'posts loss', 'posts losses', 'net loss widens'], True),
    ('Finance Logic & Market Structure', None, ['market structure', 'securities law', 'insider trading', 'short seller',
        'short-seller', 'spac', 'tokenised', 'tokenized', 'clearing corporation', 'settlement cycle', 'circuit breaker',
        'index inclusion', 'margin rules', 'sec charges', 'sec sues'], True),
    # Headline-only placement fixes (checked before everything else).
    ('Central Banks & Policy', None, ['money market operations', 'money-market operations', 'reserve money',
        'liquidity adjustment', 'standing deposit facility', 'treasury bills auction', 'auction results'], True),
    ('M&A & Investment Banking', 'M&A / Control Deals', ['cci approves', 'cci approval', 'cci nod', 'cci clears',
        'competition commission'], True),
    ('M&A & Investment Banking', 'PE & Growth Equity', ['to invest up to', 'invest up to', 'strategic investment',
        'to invest $', 'to invest rs', 'to invest ₹'], True),
    ('Companies & Strategy', None, ['naming rights', 'cabin revamp', 'cabin', 'revamp', 'lifestyle', 'sponsorship',
        'brand ambassador', 'scandal', 'jensen huang'], True),
    # Headline-only rules (4th item True): roundups, live blogs and technical-trading noise.
    ('Trading Ideas (low priority)', None, [
        'marubozu', 'rsi trending', 'rsi upswing', 'stockedge', 'technical outlook', 'trade strategy',
        'intraday', 'candlestick', 'breakout stocks', 'support and resistance', 'stock picks',
        'stocks to buy', 'recommends three stocks', 'recommends 3 stocks', 'do you own', 'multibagger',
        'technical experts', 'technical expert', 'volume shocker', 'stock recommendations', 'dividend alert',
        'penny stock', 'stocks under', 'stock under'], True),
    ('Broker Calls & Stock Movers', None, ['stocks in focus', 'stocks to watch'], True),
    ('Market Pulse & Global Cues', None, [
        'live updates', 'stock market live', 'sensex today', 'nifty today', 'opening bell',
        'closing bell'], True),
    ('Private Credit & Distressed Debt', 'Debt / Restructuring', [
        'private credit', 'direct lending', 'nclt', 'chapter 11', 'bond sale',
        'corporate bond', 'corporate bonds', 'bond issuance', 'syndicated loan',
        'refinancing', 'refinance', 'leveraged finance', 'mezzanine', 'insolvency',
        'bankruptcy', 'debt recast', 'debt restructuring', 'loan restructuring', 'distressed']),
    ('IPOs & Block Deals', 'IPO & Block Deals', [
        'ipo', 'ipos', 'sme ipo', 'drhp', 'anchor investor', 'anchor book', 'qip', 'rights issue',
        'fpo', 'follow-on', 'block deal', 'block deals', 'bulk deal', 'bulk deals', 'price band', 'gmp']),
    ('PE Fundraising & Dry Powder', 'PE Fundraising', [
        'dry powder', 'final close', 'first close', 'new fund', 'fund size', 'limited partners',
        'sovereign wealth', 'gic', 'temasek', 'mubadala', 'lp commitment', 'raises fund']),
    ('LBO, Growth & Secondary Buyouts', 'PE & Growth Equity', [
        'private equity', 'pe firm', 'buyout', 'leveraged buyout', 'lbo', 'growth equity',
        'secondary sale', 'minority stake', 'stake sale']),
    ('M&A & Investment Banking', 'M&A / Control Deals', [
        'acquisition', 'acquisitions', 'acquire', 'acquires', 'acquired', 'merger', 'mergers', 'merges', 'majority stake',
        'takeover', 'open offer', 'demerger', 'divest', 'divestment']),
    ('LBO, Growth & Secondary Buyouts', 'PE & Growth Equity', [
        'stake in', 'stake to', 'stake', 'stakes', 'offload', 'offloads']),
    ('LBO, Growth & Secondary Buyouts', 'VC / Startup Funding', [
        'series a', 'series b', 'series c', 'seed funding', 'venture capital',
        'vc funding', 'startup raises', 'startup funding', 'raises ₹', 'raises $', 'raises rs']),
    ('Corporate Actions', None, [
        'layoffs', 'layoff', 'job cuts', 'retrenchment', 'buyback', 'buybacks', 'dividend', 'dividends', 'stock split', 'bonus issue', 'delisting', 'order win',
        'bags', 'bags order', 'wins order', 'secures order', 'order inflow', 'capex']),
    ('Broker Calls & Stock Movers', None, [
        'upgrades to', 'upgraded to', 'downgrades to', 'downgraded to', 'upgrade to buy', 'downgrade to sell',
        'initiates coverage', 'retains buy', 'maintains buy', 'retains sell', 'maintains sell', 'retains hold',
        'price target', 'target price', 'brokerage', 'buy rating',
        'sell rating', 'overweight', 'outperform rating', 'underperform rating', 'stocks to watch',
        'stocks to buy', 'stock picks', 'buy or sell', 'top gainers', 'top losers',
        'shares jump', 'shares surge', 'shares rally', 'shares fall', 'shares tumble',
        'shares slump', 'stock jumps', 'stock surges', 'stock falls', 'stock rallies']),
    ('Companies & Earnings', None, [
        'q1', 'q2', 'q3', 'q4', 'results', 'earnings', 'net profit', 'profit after tax', 'pat',
        'profit jumps', 'profit rises', 'profit falls', 'profit drops', 'profit surges',
        'profit declines', 'first quarter', 'second quarter', 'third quarter',
        'fourth quarter', 'guidance']),
    ('Market Pulse & Global Cues', None, [
        'nasdaq', 'dow jones', 'wall street', 'us stocks', 's&p 500', 'nifty', 'sensex',
        'gold', 'silver', 'crude', 'brent', 'european stocks', 'asian markets']),
    ('Macro Indicators', None, [
        'gdp', 'cpi', 'wpi', 'pmi', 'inflation', 'iip', 'jobs data', 'payrolls', 'nonfarm',
        'unemployment', 'fiscal deficit', 'trade deficit', 'gst collections', 'union budget']),
    ('Central Banks & Policy', None, [
        'rbi', 'repo rate', 'monetary policy', 'fed', 'federal reserve', 'ecb',
        'interest rate', 'interest rates', 'rate cut', 'rate cuts', 'rate hike', 'rate hikes', 'liquidity', 'sebi',
        'regulatory', 'regulation', 'yield', 'yields', 'g-sec', '10-year']),
    # Wider-lens desks: only reached when no finance rule above matched the headline.
    ('Global Economy & Geopolitics', None, ['tariff', 'tariffs', 'trade war', 'trade deal', 'sanctions', 'opec', 'eurozone', 'ecb',
        'bank of japan', 'boj', 'bank of england', 'imf', 'world bank', 'g20', 'g7', 'recession', 'geopolitical', 'ukraine',
        'gaza', 'middle east', 'hormuz', 'china economy', 'chinese economy', 'us economy', 'jobs report', 'payrolls',
        'shipping attacks', 'supply chain'], True),
    ('Technology & Science', None, ['ai', 'artificial intelligence', 'openai', 'anthropic', 'nvidia', 'chip', 'chips',
        'semiconductor', 'quantum', 'cybersecurity', 'robotics', 'data centre', 'data centres', 'data center', 'cloud',
        'software', 'generative', 'llm', 'gpu', 'bitcoin', 'crypto', 'satellite', 'battery', 'drone', 'drones'], True),
    ('Sectors & Industries', None, ['auto sales', 'car sales', 'two-wheeler', 'ev sales', 'electric vehicle', 'electric vehicles',
        'airline', 'airlines', 'aviation', 'passenger traffic', 'railways', 'shipping', 'cement', 'steel prices',
        'power demand', 'coal', 'solar', 'renewable', 'telecom tariff', 'smartphone', 'hospital', 'hospitals',
        'real estate', 'housing sales', 'fmcg', 'retail sales', 'e-commerce', 'agriculture', 'monsoon', 'fertiliser',
        'textile', 'defence', 'shipbuilding', 'sector outlook'], True),
    ('Wealth & Personal Finance', None, ['mutual fund', 'mutual funds', 'sip', 'tax saving', 'income tax', 'itr', 'ppf', 'nps',
        'fixed deposit', 'fd rates', 'home loan', 'credit card', 'health insurance', 'retirement', 'financial planning',
        'epfo', 'pension', 'wealth', 'savings account'], True),
]
DEFAULT_DESK = 'Market Pulse & Global Cues'

# Stories that fall into the default desk with low importance are dropped unless they
# contain at least one of these words (removes stray general news).
MARKET_WORDS = [
    'stock', 'stocks', 'market', 'markets', 'share', 'shares', 'nifty', 'sensex', 'rupee',
    'rbi', 'sebi', 'bank', 'banks', 'ipo', 'fund', 'funds', 'investor', 'investors', 'gold',
    'crude', 'oil', 'bond', 'bonds', 'economy', 'gdp', 'inflation', 'tax', 'trading', 'equity',
]

# Order in which desks appear on the page (Top Deals + Deal Radar come first).
DESK_ORDER = [
    'PE Fundraising & Dry Powder',
    'LBO, Growth & Secondary Buyouts',
    'M&A & Investment Banking',
    'IPOs & Block Deals',
    'Private Credit & Distressed Debt',
    'Finance Logic & Market Structure',
    'Companies & Earnings',
    'Companies & Strategy',
    'Broker Calls & Stock Movers',
    'Corporate Actions',
    'Central Banks & Policy',
    'Macro Indicators',
    'Market Pulse & Global Cues',
    'Learn: Concepts & Explainers',
    'Technology & Science',
    'Global Economy & Geopolitics',
    'Sectors & Industries',
    'Wealth & Personal Finance',
    'Ideas & Opinion',
    'Trading Ideas (low priority)',
]
DEAL_DESKS = DESK_ORDER[:5]
RADAR_ORDER = [
    'M&A / Control Deals', 'PE & Growth Equity', 'VC / Startup Funding',
    'PE Fundraising', 'IPO & Block Deals', 'Debt / Restructuring',
]

HIGH_VALUE_DEAL_WORDS = [
    'acquisition', 'acquires', 'acquired', 'merger', 'takeover', 'buyout',
    'private equity', 'ipo', 'drhp', 'qip', 'block deal', 'rights issue',
    'fundraise', 'raises', 'stake sale', 'minority stake', 'insolvency',
    'bond sale', 'refinancing',
]

STAGE_RULES = [  # first match wins
    ('Subscribed', ['subscribed', 'oversubscribed', 'oversubscription']),
    ('IPO Open', ['set to open', 'opens on', 'will open', 'ipo to open', 'bidding opens', 'issue opens']),
    ('Closed', ['closes with', 'closes on', 'subscription closes', 'ipo closes', 'closed with']),
    ('Listed', ['lists on', 'listing today', 'debuts', 'made its debut', 'listing performance']),
    ('Rumor', ['may', 'eyes', 'plans', 'considering', 'reportedly', 'weighs', 'potential']),
]

# "Why it matters" lines, first match wins.
WHY_RULES = [
    (['block deal', 'block deals', 'bulk deal', 'bulk deals'], 'Shows who sold and who bought. Large exits by early backers can create supply overhang and signal how they value the stock.'),
    (['subscribed', 'oversubscribed'], 'High subscription indicates strong investor demand and helps gauge IPO pricing and listing expectations.'),
    (['gmp'], 'GMP reflects unofficial grey-market expectations ahead of listing; it is not a guarantee of returns.'),
    (['anchor'], 'Anchor-book demand shows early institutional interest in the IPO.'),
    (['valuation'], 'Valuation commentary helps judge whether an offering is priced conservatively or aggressively versus peers.'),
    (['bond', 'refinancing'], 'Reflects credit-market conditions, borrowing costs and companies\' ability to raise debt.'),
    (['acquisition', 'acquire', 'acquires', 'merger', 'takeover', 'majority stake'], 'Signals consolidation, valuation trends and likely future deal activity in the sector.'),
    (['private equity', 'buyout', 'venture capital', 'funding', 'raises'], 'Shows investor appetite, financing conditions and valuation trends for private companies.'),
    (['rbi', 'repo', 'inflation', 'gdp', 'fed'], 'Affects interest rates, liquidity, borrowing costs, equity valuations and deal activity.'),
    (['results', 'earnings', 'profit', 'loss'], 'Helps assess business performance, margins, guidance and investment relevance.'),
]
WHY_RULE_DESKS = {'IPOs & Block Deals'}   # keyword rules above apply only on these desks; other desks use the desk template
# Narrow special cases checked before the desk template: (headline words, line).
WHY_SPECIAL = [
    (['cci approves', 'cci approval', 'cci nod', 'cci clears', 'approval', 'approves', 'approved'],
     'Regulatory approval: check the parties, the stake, whether conditions were attached, and the timeline to completion.'),
    (['layoffs', 'layoff', 'job cuts', 'retrenchment'],
     'Layoffs signal cost pressure or a strategy shift: compare the scale with total headcount and ask whether it reflects weaker demand or an efficiency push.'),
    (['naming rights', 'sponsorship', 'brand ambassador'],
     'Marketing deals are a cash outflow for a brand: judge the cost against the reach gained and how it fits the company\'s growth plans.'),
    (['to invest up to', 'invest up to', 'strategic investment'],
     'Strategic investments show where capital is flowing: look at who is funding whom, what the money buys (capacity, equity, supply) and how dependent each side becomes.'),
]
WHY_DEFAULT = ''   # no generic filler: if nothing specific applies, the line is simply not shown
# Used when no keyword rule above matches: one question-led line per desk.
WHY_BY_DESK = {
    'Learn: Concepts & Explainers': 'Read this for the idea, not the news: ask what rule or mechanism it teaches and where else it applies.',
    'Technology & Science': 'Technology shifts change which companies win: ask who gains pricing power, who is disrupted, and what it costs to compete.',
    'Global Economy & Geopolitics': 'Global shocks reach India through oil, the dollar, capital flows and exports: trace which channel this one uses.',
    'Sectors & Industries': 'Sector trends decide which companies grow: look at demand, pricing, capacity and who is gaining share.',
    'Wealth & Personal Finance': 'Household money decisions drive flows into markets: see what changes for savers, borrowers or investors.',
    'Ideas & Opinion': 'An argument, not a fact: note the claim, the evidence offered, and what would prove it wrong.',
    'IPOs & Block Deals': 'Check what is being sold (a fresh issue gives the company new money, an offer for sale does not), what the proceeds are used for, valuation versus listed peers, and listing risk.',
    'Companies & Strategy': 'A company decision that matters only if it changes revenue, costs or competitive position: ask how big it is relative to the business.',
    'PE Fundraising & Dry Powder': 'Shows how much capital is available to deploy and which investors are backing fund managers.',
    'LBO, Growth & Secondary Buyouts': 'Look at the stake bought, the price paid, who is selling and how the deal is financed.',
    'M&A & Investment Banking': 'Look at buyer, target, consideration, strategic logic, synergies, financing and integration risk.',
    'Private Credit & Distressed Debt': 'Shows lending conditions outside banks and how stressed borrowers are being handled: check the borrower, the lender, pricing and security.',
    'Companies & Earnings': 'Look beyond profit: revenue growth, margin direction, cash flow and management guidance.',
    'Broker Calls & Stock Movers': 'Broker views move stocks in the short run; compare the target price with valuation and the reason given.',
    'Corporate Actions': 'Buybacks and dividends return cash to shareholders; check the size relative to market value and why now.',
    'Central Banks & Policy': 'Identify the policy lever, the liquidity impact, which institutions are affected, and how it transmits to markets and rates.',
    'Macro Indicators': 'Follow the chain: data, then rate expectations, then yields and currency, then equity valuations.',
}


# ---------- Concepts: name -> (trigger words, beginner definition) ----------
CONCEPTS = {
    'fresh issue vs offer for sale': (['fresh issue', 'offer for sale', 'ofs', 'all-fresh', 'fresh equity'], 'Fresh issue: the company receives new capital, which can fund growth or repay debt. Offer for sale (OFS): existing shareholders sell their shares and the company receives nothing.'),
    'anchor investors': (['anchor investor', 'anchor book'], 'Large institutional investors invited to invest in an IPO before it opens to the public. Their participation signals confidence and provides early demand.'),
    'book building': (['book building', 'price band', 'issue price'], 'The process where investors bid for IPO shares within a price band, helping determine the final issue price.'),
    'IPO valuation': (['ipo valuation', 'valued at'], 'The estimated value of a company at the time of its IPO, usually based on earnings, growth and comparable companies.'),
    'DRHP': (['drhp'], 'Draft Red Herring Prospectus. The preliminary document filed before an IPO containing company financials, risks and offer details.'),
    'IPO': (['ipo'], 'Initial Public Offering. The process by which a private company sells shares to public investors for the first time.'),
    'QIP': (['qip'], 'Qualified Institutional Placement. A way for listed companies to raise money by selling shares to qualified institutional investors.'),
    'block deal': (['block deal', 'block deals', 'bulk deal', 'bulk deals'], 'A large trade executed between two parties, usually institutional investors, through a stock exchange.'),
    'dilution': (['dilution'], 'The reduction in existing shareholders\' ownership percentage when new shares are issued.'),
    'rights issue': (['rights issue'], 'An offer to existing shareholders to buy additional shares, usually at a discount.'),
    'buyback': (['buyback'], 'When a company repurchases its own shares, often to return cash or improve per-share metrics.'),
    'promoter stake': (['promoter stake', 'promoter holding'], 'The ownership held by a company\'s founders, promoters or promoter group.'),
    'control premium': (['majority stake', 'takeover', 'control premium'], 'The extra price paid to acquire a controlling stake in a company.'),
    'minority stake': (['minority stake', 'minority investment'], 'An investment where the investor buys less than 50% ownership and does not gain control.'),
    'private equity': (['private equity', 'pe firm', 'buyout'], 'Investment funds that buy or invest in private companies, often aiming to improve them and exit later.'),
    'venture capital': (['venture capital', 'vc funding', 'series a', 'series b', 'series c'], 'Investment in early or growth-stage companies, usually in exchange for equity.'),
    'fundraising': (['fundraise', 'funding', 'raises'], 'The process of raising capital from investors.'),
    'exit': (['exit', 'stake sale', 'divestment'], 'When an investor sells its ownership in a company, such as through a sale, IPO or secondary transaction.'),
    'valuation multiple': (['valuation', 'valued at'], 'A ratio used to value a company, such as EV/EBITDA or P/E.'),
    'enterprise value': (['enterprise value'], 'The total value of a company, including equity value and net debt.'),
    'LBO financing': (['lbo', 'leveraged buyout'], 'Funding used in a leveraged buyout, where a large part of the purchase price is financed with debt.'),
    'leverage': (['leveraged', 'leverage'], 'The use of borrowed money to finance an investment or acquisition.'),
    'acquisition financing': (['acquisition financing', 'acquisition loan'], 'Debt or equity raised to fund an acquisition.'),
    'refinancing': (['refinancing', 'refinance'], 'Replacing existing debt with new debt, often to reduce cost or extend maturity.'),
    'bond yield': (['bond yield', 'yields'], 'The return an investor earns from a bond, influenced by its price, coupon and maturity.'),
    'credit spread': (['credit spread', 'credit rating'], 'The extra yield investors demand for taking credit risk over a safer benchmark bond.'),
    'repo rate': (['repo rate', 'repo'], 'The rate at which banks borrow short-term funds from the RBI.'),
    'monetary policy': (['monetary policy', 'rbi policy'], 'Central-bank actions that influence interest rates, money supply and liquidity.'),
    'liquidity': (['liquidity'], 'The availability of money or easily tradable assets in the financial system.'),
    'inflation': (['inflation', 'cpi', 'wpi'], 'The rate at which general prices rise over time.'),
    'interest rate': (['interest rate', 'rate cut', 'rate hike'], 'The cost of borrowing money or the return earned on lending money.'),
    'FII flows': (['fii', 'foreign institutional'], 'Net buying or selling by foreign institutional investors.'),
    'DII flows': (['dii', 'domestic institutional'], 'Net buying or selling by domestic institutional investors.'),
    'sector rotation': (['sector rotation', 'rotation'], 'When investors move money from one sector to another based on economic conditions or valuations.'),
    'currency depreciation': (['rupee', 'depreciation'], 'A fall in the value of one currency relative to another.'),
    'commodity prices': (['crude', 'oil', 'gold', 'silver', 'commodity'], 'Prices of raw materials such as crude oil, gold, metals and agricultural goods.'),
    'EBITDA margin': (['ebitda', 'margin'], 'EBITDA divided by revenue; it measures operating profitability.'),
    'operating leverage': (['operating leverage', 'margin expansion'], 'How much a company\'s profits change when revenue changes.'),
    'guidance': (['guidance'], 'Management\'s forecast or outlook for future performance.'),
    'free cash flow': (['free cash flow', 'cash flow'], 'Cash generated by a business after operating expenses and capital expenditure.'),
    'earnings': (['results', 'earnings', 'profit', 'loss'], 'A company\'s reported profit or loss over a period.'),
    'broker call': (['upgrade', 'downgrade', 'price target', 'target price'], 'A brokerage\'s investment recommendation, such as buy, sell, upgrade or downgrade.'),
}

# Concepts shown first when a story matches several (most PE/IB-relevant first).
CONCEPT_PRIORITY = [
    'fresh issue vs offer for sale',
    'control premium', 'valuation multiple', 'enterprise value', 'LBO financing',
    'acquisition financing', 'exit', 'private equity', 'venture capital',
    'anchor investors', 'book building', 'IPO valuation', 'DRHP', 'QIP',
    'block deal', 'promoter stake', 'refinancing', 'bond yield',
]


# ---------- Watchlist news matching (headline only, whole words) ----------
# Company name -> words that identify it in a headline. Default is the full lowercase name.
WATCHLIST_ALIASES = {
    'Max Healthcare': ['max healthcare'],
    'Bharat Electronics': ['bharat electronics', 'bel'],
    'Reliance': ['reliance industries', 'reliance retail', 'reliance jio', 'jio platforms', 'ril'],
    'HDFC Bank': ['hdfc bank'],
    'TCS': ['tcs', 'tata consultancy'],
    'Bajaj Finance': ['bajaj finance'],
}

# A story is not counted as a "top deal" if its headline has one of these (commentary, not a transaction).
TOP_DEAL_EXCLUDE = ['why', 'how', 'what', 'explains', 'interview', 'opinion', 'view', 'views']


# ---------- Newspaper page + AI settings ----------
WIRE_ITEMS = 14              # length of the "Latest wire" list
EARNINGS_ROWS_MAX = 8        # results stories sent to the AI for the earnings table
AI_ARTICLES_MAX = 4          # lead story + top deals that get a full-article summary / deal card
AI_ARTICLE_CHARS = 3500      # how much article text the AI reads per story
REFRESH_SECONDS = 300        # open page checks for a newer edition this often

# Names (as in the tables) shown in the scrolling strip under the title.
TICKER = ['Nifty 50', 'Sensex', 'Nifty Bank', 'S&P 500', 'Nasdaq Composite', 'FTSE 100',
          'Nikkei 225', 'Brent crude ($)', 'Gold ($/oz)', 'USD/INR', 'US 10Y yield (%)', 'India VIX']

# ---------- Hard time limits (seconds) so a slow outside service can never hang a build ----------
AI_CALL_TIMEOUT = 40      # per Gemini attempt
AI_TOTAL_BUDGET = 200     # all Gemini work in one run; after this the page is built without more AI
QUOTE_TIMEOUT = 25        # per price lookup


# ---------- Upgrade-plan settings ----------
# Why-it-matters is shown for stories at or above this importance (1-5).
WHY_MIN_IMPORTANCE = 3
AI_WHY_MAX = 14              # stories per run that get an AI-written, story-specific "why it matters"

# Your own watchlist notes. Edit these; they are shown exactly as written.
# catalyst = what you are watching for next. thesis = your one-line view (leave '' to hide).
WATCHLIST_NOTES = {
    'Max Healthcare': {'catalyst': 'Occupancy, ARPOB, bed additions', 'thesis': ''},
    'Bharat Electronics': {'catalyst': 'Order inflow, execution, margins', 'thesis': ''},
    'Reliance': {'catalyst': 'O2C margins, Jio, retail', 'thesis': ''},
    'HDFC Bank': {'catalyst': 'Q3 earnings, NIM, credit growth', 'thesis': ''},
    'TCS': {'catalyst': 'Client spending, deal wins', 'thesis': ''},
    'Bajaj Finance': {'catalyst': 'AUM growth, asset quality', 'thesis': ''},
}
# A headline mentioning the company AND one of these words shows as an alert badge next to it.
WATCHLIST_ALERT_WORDS = {
    'Results': ['q1', 'q2', 'q3', 'q4', 'results', 'net profit'],
    'Dividend': ['dividend'],
    'Buyback': ['buyback'],
    'Stake / block deal': ['block deal', 'bulk deal', 'stake'],
    'Broker call': ['target price', 'price target', 'upgrades', 'downgrades', 'upgraded', 'downgraded', 'initiates coverage'],
}

# Source tiers shown as a small badge. Anything not listed is "Press".
SOURCE_TIERS = {
    'RBI press releases': 'Primary', 'SEBI releases': 'Primary',
    'Inc42': 'Startup press',
    'Money Stuff': 'Market structure',
}
DEFAULT_TIER = 'News'

# A "Top deal" headline must contain one of these (a real transaction, not commentary).
TRANSACTION_WORDS = [
    'acquire', 'acquires', 'acquired', 'acquisition', 'merger', 'merges', 'buyout', 'takeover', 'open offer',
    'stake', 'stakes', 'raises', 'raised', 'funding', 'ipo', 'drhp', 'qip', 'rights issue', 'block deal',
    'block deals', 'bulk deal', 'bulk deals', 'offload', 'offloads', 'sells', 'buys', 'invests', 'to invest', 'invest up to',
    'files draft papers', 'bond sale', 'demerger', 'divest', 'divestment', 'to buy', 'to sell']

# Headlines about investor flows (shown together under Markets).
FLOW_WORDS = ['fpi', 'fpis', 'fii', 'fiis', 'dii', 'diis', 'foreign portfolio', 'foreign institutional',
              'institutional flows', 'net bought', 'net sold']
MAX_FLOW_ITEMS = 5

# Topics checked for headlines pointing in opposite directions.
CONFLICT_TOPICS = {
    'Indian bond yields': ['yield', 'yields', 'g-sec', 'bond', 'bonds'],
    'Rupee': ['rupee'],
    'Crude oil': ['crude', 'brent'],
    'Gold': ['gold'],
}
UP_WORDS = ['rise', 'rises', 'rose', 'jump', 'jumps', 'surge', 'surges', 'harden', 'hardens', 'climb',
            'climbs', 'gain', 'gains', 'rally', 'rallies', 'higher', 'firm', 'firms', 'strengthen']
DOWN_WORDS = ['fall', 'falls', 'fell', 'drop', 'drops', 'dips', 'dip', 'slip', 'slips', 'ease', 'eases',
              'decline', 'declines', 'slide', 'slides', 'lower', 'weak', 'weaken', 'plunge', 'tumble', 'slump']

# India macro snapshot. These numbers do not come from any feed: fill in the latest value and date from the
# primary source yourself (RBI, MOSPI, NSDL). Rows with an empty value are hidden. Example row:
#   {'name': 'RBI repo rate', 'value': '', 'as_of': '', 'source': 'https://www.rbi.org.in'},
MACRO_MANUAL = [
    {'name': 'RBI repo rate', 'value': '', 'as_of': '', 'source': 'https://www.rbi.org.in'},
    {'name': 'CPI inflation (India)', 'value': '', 'as_of': '', 'source': 'https://mospi.gov.in'},
    {'name': 'WPI inflation (India)', 'value': '', 'as_of': '', 'source': 'https://eaindustry.nic.in'},
    {'name': 'India 10-year G-sec yield', 'value': '', 'as_of': '', 'source': 'https://www.ccilindia.com'},
    {'name': 'Forex reserves', 'value': '', 'as_of': '', 'source': 'https://www.rbi.org.in'},
    {'name': 'Bank credit growth', 'value': '', 'as_of': '', 'source': 'https://www.rbi.org.in'},
    {'name': 'Deposit growth', 'value': '', 'as_of': '', 'source': 'https://www.rbi.org.in'},
]

# Where to check the facts yourself (shown at the bottom of the Study desk).
PRIMARY_LINKS = [
    ('RBI', 'https://www.rbi.org.in'), ('SEBI', 'https://www.sebi.gov.in'),
    ('NSE announcements', 'https://www.nseindia.com/companies-listing/corporate-filings-announcements'),
    ('BSE announcements', 'https://www.bseindia.com/corporates/ann.html'),
    ('MOSPI', 'https://mospi.gov.in'), ('FPI data (NSDL)', 'https://www.fpi.nsdl.co.in'),
    ('CCIL (G-sec yields)', 'https://www.ccilindia.com'), ('IMF data', 'https://www.imf.org/en/Data'),
]

# Research-question templates used when Gemini is unavailable. {h} is the story headline.
RESEARCH_BY_DESK = {
    'Learn: Concepts & Explainers': 'From "{h}": what is the core idea, and can you apply it to one listed Indian company?',
    'Technology & Science': 'In "{h}": which listed companies win or lose, and over what time frame?',
    'Global Economy & Geopolitics': 'In "{h}": through which channel (oil, dollar, flows, exports) does this reach India?',
    'Sectors & Industries': 'In "{h}": is demand, pricing or capacity driving this, and who is gaining share?',
    'Companies & Strategy': 'In "{h}": is this large enough to change revenue or costs, or is it mainly branding?',
    'IPOs & Block Deals': 'In "{h}": what is being sold (fresh issue or offer for sale), what will the money be used for, and how is it priced against listed peers?',
    'LBO, Growth & Secondary Buyouts': 'In "{h}": who is buying and selling, at what price, and what does it say about how investors value the company?',
    'M&A & Investment Banking': 'In "{h}": what is the buyer paying, how is it funded, and what is the strategic logic?',
    'PE Fundraising & Dry Powder': 'In "{h}": how large is the fund, who are the investors, and where will the capital be deployed?',
    'Private Credit & Distressed Debt': 'In "{h}": who is lending or restructuring, on what terms, and what does it say about credit conditions?',
    'Companies & Earnings': 'In "{h}": did revenue growth or margins drive the profit change, and what did management guide for next quarter?',
    'Corporate Actions': 'In "{h}": how big is the action compared with market value, and why now?',
    'Broker Calls & Stock Movers': 'In "{h}": what reason did the broker give, and does the target price fit the valuation?',
    'Central Banks & Policy': 'In "{h}": through which channel (rates, currency, flows) does this reach Indian equities and bonds?',
    'Macro Indicators': 'In "{h}": which way does this move rate expectations, and who gains or loses?',
}

# ---------- Deal log (kept in your repo so it builds up over time) ----------
DEAL_LOG_PATH = 'data/deals.csv'
DEAL_LOG_MAX_ROWS = 400
DEAL_LOG_SHOW = 25

# ---------- AI reliability ----------
AI_RETRIES = 2               # extra tries (with a short pause) when Gemini answers 503/429/timeout
AI_CACHE_TTL_HOURS = 24      # a good AI answer is reused for this long
AI_SYNOPSIS_MAX = 48         # stories per run that get a newspaper-style paragraph (only new ones cost an API call)
AI_SYNOPSIS_BATCH = 12       # stories per Gemini request
SYNOPSIS_MIN_SOURCE_CHARS = 60   # skip stories whose feed summary is too thin to expand
EARNINGS_CARDS = 3           # results stories that get the full earnings card (article text is read)


# ---------- Fix pass 2 settings ----------
YIELD_NAMES = {'US 10Y yield (%)'}          # shown as a change in basis points, not a percent change
PROMO_WORDS = ['joins ranks', 'mega ipo', "world's biggest", "world's largest", 'blockbuster', 'historic', 'massive']
WRAP_WORDS = ['futures', 'wall street', 'stocks to watch', 'live updates', 'opening bell']
EVENT_WORDS = {'ipo', 'listing', 'valuation', 'stake', 'acquisition', 'acquire', 'acquires', 'merger', 'buyout',
               'layoffs', 'roadshow', 'drhp', 'approval', 'funding', 'raises', 'invest', 'investment'}


# ---------- Learning layer: Money Stuff, private-markets intelligence, concall watch ----------
# Bloomberg Opinion author feed for Matt Levine (UNVERIFIED address; if it fails it is listed under "Did not load").
MONEY_STUFF = {
    'name': 'Money Stuff',
    'url': 'https://www.bloomberg.com/opinion/authors/ARbTQlRLRjE/matthew-s-levine.rss',
    'page': 'https://www.bloomberg.com/opinion/authors/ARbTQlRLRjE/matthew-s-levine',
}
MONEY_STUFF_BOOST = ['deal', 'deals', 'market', 'markets', 'regulation', 'sec', 'ai', 'ipo', 'private credit', 'merger',
                     'takeover', 'securities', 'stock', 'stocks', 'bond', 'bonds', 'crypto', 'private equity']
CONCALL_LINKS_PATH = 'data/concall_links.csv'      # you fill this in by hand
CONCALL_FIELDS = ['company', 'quarter', 'results_date', 'earnings_release_url', 'presentation_url',
                  'transcript_url', 'investor_relations_url', 'guidance', 'capex', 'key_risks']
CONCALL_GENERIC_LINKS = [('BSE announcements', 'https://www.bseindia.com/corporates/ann.html'),
                         ('NSE announcements', 'https://www.nseindia.com/companies-listing/corporate-filings-announcements')]
PITCHBOOK_PATH = 'data/pitchbook_style_deals.csv'
PITCHBOOK_FIELDS = ['date', 'company', 'investor', 'deal_type', 'sector', 'geography', 'deal_value', 'stake',
                    'valuation', 'stage', 'use_of_proceeds', 'strategic_rationale', 'exit_route', 'source_url']
SECTOR_KEYWORDS = [
    ('NBFC / financial services', ['nbfc', 'finance', 'bank', 'banks', 'insurance', 'lender', 'lending', 'fintech', 'amc']),
    ('Technology / AI', ['ai', 'software', 'tech', 'semiconductor', 'chip', 'chips', 'saas', 'cloud', 'data centre', 'data center']),
    ('Healthcare / pharma', ['pharma', 'hospital', 'hospitals', 'healthcare', 'drug', 'biotech', 'diagnostics']),
    ('Real estate', ['real estate', 'developers', 'realty', 'estates', 'housing']),
    ('Energy / power', ['oil', 'gas', 'power', 'solar', 'renewable', 'energy', 'coal']),
    ('Consumer / retail', ['retail', 'consumer', 'fmcg', 'restaurant', 'jewellery', 'ecommerce', 'e-commerce', 'foods']),
    ('Industrials / infra', ['steel', 'cement', 'infra', 'infrastructure', 'logistics', 'airport', 'port', 'railway', 'defence']),
    ('Telecom / media', ['telecom', 'media', 'broadcast', 'streaming']),
]
EXIT_WORDS = ['exit', 'exits', 'exited', 'sells stake', 'offloads', 'offload', 'divests', 'divest', 'stake sale', 'sells']
IPO_BOUND_WORDS = ['drhp', 'sebi nod', 'sebi approval', 'sebi approves', 'gets sebi', 'files for ipo', 'files ipo',
                   'plans ipo', 'ipo-bound', 'to launch ipo', 'ipo plans', 'ipo roadshow', 'circulated']


# ---------- Desk colours (used for headings, borders and tags) ----------
DESK_COLORS = {
    'PE Fundraising & Dry Powder': '#b3261e', 'LBO, Growth & Secondary Buyouts': '#c2410c',
    'M&A & Investment Banking': '#be123c', 'IPOs & Block Deals': '#d97706',
    'Private Credit & Distressed Debt': '#7c3aed', 'Finance Logic & Market Structure': '#0f766e',
    'Companies & Earnings': '#1d4ed8', 'Companies & Strategy': '#0369a1', 'Broker Calls & Stock Movers': '#4f46e5',
    'Corporate Actions': '#a21caf', 'Central Banks & Policy': '#1e40af', 'Macro Indicators': '#047857',
    'Market Pulse & Global Cues': '#475569', 'Learn: Concepts & Explainers': '#0d9488',
    'Technology & Science': '#6d28d9', 'Global Economy & Geopolitics': '#b45309', 'Sectors & Industries': '#15803d',
    'Wealth & Personal Finance': '#db2777', 'Ideas & Opinion': '#9a3412', 'Trading Ideas (low priority)': '#64748b',
}


# ---------- More concepts, shown as chips and in "Terms in today's news" (keywords, meaning) ----------
CONCEPTS.update({
    'CCPS': (['ccps', 'compulsorily convertible preference'], 'Compulsorily convertible preference shares: shares that rank ahead of ordinary shares until they convert into equity on a fixed date or price. Investors use them to fix the entry price and keep some downside protection.'),
    'preferential allotment': (['preferential allotment', 'preferential issue', 'warrants'], 'New shares or warrants issued to a chosen investor, often a promoter, at a pre-agreed price instead of to the public.'),
    'yield curve': (['yield curve', 'inversion', 'inverted'], 'A chart of bond yields across maturities. When short-term yields rise above long-term yields (an inversion), markets often read it as a sign of slower growth ahead.'),
    'duration': (['duration'], 'How sensitive a bond\'s price is to interest rates. A bond with duration 5 loses roughly 5% of its price if yields rise by 1 percentage point.'),
    'carry trade': (['carry trade'], 'Borrowing in a low-interest currency to invest in a higher-yielding one. It works until the currencies move against the trade, which can force sudden unwinding.'),
    'basis points': (['bps', 'basis points', 'basis point'], 'One hundredth of a percentage point. A move from 5.00% to 5.25% is 25 basis points.'),
    'fiscal deficit': (['fiscal deficit'], 'The gap between what the government spends and what it earns, excluding borrowing. It is financed by borrowing, which can push bond yields up.'),
    'current account deficit': (['current account deficit', 'cad'], 'When a country pays more abroad for goods, services and income than it earns. It must be funded by foreign capital, which links it to the currency.'),
    'CRR and SLR': (['crr', 'slr', 'cash reserve ratio', 'statutory liquidity'], 'Cash reserve ratio: the share of deposits banks must keep with the RBI as cash. Statutory liquidity ratio: the share they must hold in safe, liquid assets such as government bonds.'),
    'NPA': (['npa', 'npas', 'non-performing', 'gross npa'], 'Non-performing asset: a loan on which the borrower has stopped paying interest or principal for over 90 days.'),
    'PMI': (['pmi', 'purchasing managers'], 'A survey index of business activity. Above 50 means the sector is expanding; below 50 means it is contracting.'),
    'market cap vs enterprise value': (['market capitalisation', 'market cap', 'm-cap'], 'Market cap is the value of a company\'s shares. Enterprise value adds debt and subtracts cash, so it shows what it costs to buy the whole business.'),
    'beta': (['beta'], 'How much a stock tends to move compared with the market. A beta of 1.3 means it has tended to move 13% when the market moves 10%.'),
    'dividend yield': (['dividend yield', 'record date', 'ex-dividend', 'interim dividend'], 'Annual dividend divided by the share price. The record date decides who receives the dividend.'),
    'IRR and MOIC': (['irr', 'moic'], 'Two ways to measure an investment return. MOIC is total money back divided by money put in. IRR is the yearly rate that makes the cash flows add up to zero, so it depends on timing.'),
    'dry powder': (['dry powder'], 'Capital that private equity funds have raised from investors but not yet invested.'),
    'carried interest': (['carried interest', 'carry', 'hurdle rate'], 'The share of profits (often 20%) a fund manager keeps once investors have earned a minimum return called the hurdle rate.'),
    'open offer': (['open offer'], 'In India, a buyer who crosses 25% of a listed company must offer to buy a further stake from public shareholders under the SEBI takeover code.'),
    'greenshoe': (['greenshoe', 'over-allotment'], 'An option to sell extra IPO shares if demand is strong, used by underwriters to stabilise the price after listing.'),
    'lock-in': (['lock-in', 'lock in', 'lockin'], 'A period after an IPO during which certain shareholders cannot sell. It prevents a rush of selling right after listing.'),
    'short squeeze': (['short squeeze'], 'A sharp rise caused by short sellers buying back shares to limit losses, which pushes the price up further.'),
    'working capital': (['working capital'], 'Money tied up in running the business day to day: inventory and money owed by customers, minus money owed to suppliers.'),
    'moat': (['moat'], 'A lasting advantage that protects a company\'s profits from competitors, such as brand, scale, network effects or switching costs.'),
    'quantitative easing': (['quantitative easing', 'quantitative tightening', 'qe', 'qt'], 'A central bank buying (easing) or shedding (tightening) bonds to add or remove money from the financial system.'),
    'tariff': (['tariff', 'tariffs'], 'A tax on imports. It raises the price of foreign goods and can shift trade, inflation and company margins.'),
    'GDP': (['gdp', 'gross domestic product'], 'The total value of goods and services produced in an economy over a period; the standard measure of economic size and growth.'),
})
CONCEPT_PRIORITY += ['CCPS', 'yield curve', 'duration', 'carry trade', 'IRR and MOIC', 'dry powder', 'carried interest',
                     'open offer', 'greenshoe', 'lock-in', 'fiscal deficit', 'current account deficit', 'CRR and SLR', 'NPA']

# ---------- Concept of the day (rotates by date; no API call). (name, definition, worked example, PE / IB angle) ----------
LESSON_BANK = [
    ('Enterprise value vs equity value',
     'Equity value is what the shares are worth. Enterprise value (EV) = equity value + debt - cash (and adds minority interests and preference shares). It is the price of the whole business.',
     'Market cap 1,000; debt 400; cash 100. EV = 1,000 + 400 - 100 = 1,300.',
     'A buyer takes over the debt too, so deals are priced on EV, not market cap.'),
    'EV/EBITDA',
    ('EV/EBITDA',
     'EV divided by EBITDA (earnings before interest, tax, depreciation and amortisation). It compares companies with different debt levels and tax rates.',
     'EV 1,300 and EBITDA 130 gives 10x. A rival at 8x looks cheaper, but check growth and quality first.',
     'Entry and exit multiples drive private equity returns, so every deal is quoted this way.'),
    ('IRR vs MOIC',
     'MOIC is total money returned divided by money invested. IRR is the yearly return that sets the cash flows to zero, so timing matters.',
     'Invest 100, get 250 after 5 years. MOIC = 2.5x. IRR = 2.5^(1/5) - 1, about 20.1% a year. The same 2.5x in 3 years is about 35.7%.',
     'Funds report both. A quick exit lifts IRR even if MOIC stays the same.'),
    ('How an LBO makes money',
     'In a leveraged buyout the buyer funds a purchase with a lot of debt and a little equity, then repays the debt from the company\'s cash flow. Returns come from three sources: earnings growth, debt paydown, and a change in the exit multiple.',
     'Buy at EV 1,000 (10x EBITDA of 100) with debt 600, equity 400. After 5 years EBITDA is 140, the multiple is still 10x, and debt falls to 300. Exit EV 1,400 minus debt 300 = equity 1,100, so MOIC = 2.75x. Gain of 700 = 400 from growth + 300 from debt paydown.',
     'This split tells you whether a deal needs the multiple to rise, which is the riskiest source.'),
    ('Anchor investors in an IPO',
     'Large institutions allotted shares at the IPO price the day before the issue opens. Under SEBI rules half of their shares are locked in for 30 days and the rest for 90 days.',
     'If a 1,000 crore IPO has 300 crore from anchors, public investors see strong institutional demand before bidding.',
     'A strong anchor book signals confidence but does not guarantee listing gains.'),
    ('Fresh issue vs offer for sale',
     'In a fresh issue the company gets new money. In an offer for sale (OFS) existing shareholders sell and the company gets nothing.',
     'An IPO of 500 crore with 400 fresh and 100 OFS adds 400 crore to the company; the 100 crore goes to the sellers.',
     'A mostly-OFS IPO often means early investors are exiting; check who is selling and why.'),
    ('The yield curve',
     'A line showing bond yields from short to long maturities. Normally longer bonds yield more. When short yields exceed long ones the curve is inverted, which has often come before slowdowns.',
     'If the 2-year yields 5% and the 10-year 4.5%, the curve is inverted by 50 basis points.',
     'It shapes borrowing costs for leveraged deals and the valuations investors will pay.'),
    ('Bond duration',
     'Duration estimates how much a bond\'s price changes when interest rates move. It is roughly the % price change for a 1 percentage point change in yield.',
     'A bond with duration 7 loses about 7% if yields rise 1 point, and gains about 7% if yields fall 1 point.',
     'Rising yields hurt long-duration assets, including the present value of far-off profits in growth companies.'),
    ('Credit spread',
     'The extra yield a corporate bond pays over a government bond of the same maturity. It is the market\'s price of default risk.',
     'Government 10-year at 7.0%; a company bond at 8.5%. Spread = 150 basis points.',
     'Wider spreads mean debt is costlier, which squeezes buyout financing and private credit pricing.'),
    ('Operating leverage',
     'When a business has high fixed costs, a small rise in sales produces a larger rise in profit, and a small fall does larger damage.',
     'Revenue 100, fixed costs 40, variable costs 40, profit 20. Revenue up 10% to 110: variable costs 44, profit 26, a 30% jump.',
     'It explains why profits swing more than revenue for airlines, steel and hospitals.'),
    ('Free cash flow',
     'Free cash flow (FCF) is cash from operations minus capital expenditure. It is the cash left for lenders and owners.',
     'Operating cash flow 200, capex 120. FCF = 80.',
     'FCF repays acquisition debt, so lenders and PE firms focus on it more than on reported profit.'),
    ('DCF and the discount rate',
     'A discounted cash flow (DCF) values a business as the present value of its future free cash flows. The discount rate, often the WACC (weighted average cost of capital), turns future cash into today\'s value.',
     'Receiving 110 in one year at a 10% discount rate is worth 110 / 1.10 = 100 today.',
     'A small change in the discount rate moves valuations a lot, which is why higher yields lower stock values.'),
    ('Economic moat',
     'A durable advantage that protects profits from competition: brand, scale, network effects, switching costs or regulation.',
     'A payments network becomes more useful as more people join, so rivals struggle to catch up.',
     'Investors pay higher multiples for companies they believe have a moat that lasts.'),
    ('CRR, SLR and repo',
     'The repo rate is what the RBI charges banks for short-term loans. The cash reserve ratio (CRR) is the share of deposits banks keep with the RBI. The statutory liquidity ratio (SLR) is the share they hold in safe assets such as government bonds.',
     'A CRR cut frees cash for lending; a repo cut lowers banks\' funding cost.',
     'These levers set liquidity and lending rates across the economy.'),
    ('Fiscal deficit',
     'The government\'s spending minus its receipts, excluding borrowing. It shows how much the government must borrow in a year.',
     'Spending 50 and receipts 45 gives a deficit of 5, about 10% of spending.',
     'Heavy borrowing can push up bond yields, raising costs for companies too.'),
    ('Current account deficit and the rupee',
     'The current account tracks a country\'s trade and income with the world. A deficit has to be financed by foreign capital, so the currency depends on investor flows.',
     'India imports more oil than it exports goods worth; the gap must be funded by FDI and portfolio inflows.',
     'When flows reverse, the rupee falls, which hurts importers and helps exporters.'),
    ('Basis points and why they matter',
     'A basis point is 0.01 percentage point. Rates and spreads are quoted this way to avoid confusion between % and percentage points.',
     'A rise from 6.50% to 6.75% is 25 basis points, not 0.25%.',
     'Loan pricing is quoted in basis points over a benchmark.'),
    ('Control vs minority stakes in India',
     'Crossing 25% in a listed company triggers a mandatory open offer under the SEBI takeover code. Above 25% a holder can block special resolutions (which need 75%). Above 50% gives control of ordinary decisions.',
     'A fund buying 16% is a minority investor; buying 26% has to offer to buy more from the public.',
     'Stake size decides the rights an investor needs to negotiate: board seats, veto rights and exit terms.'),
    ('CCPS and structured investments',
     'Compulsorily convertible preference shares are preference shares that must convert into equity later. Until then they rank above ordinary shares for dividends and in a wind-up.',
     'An investor puts in 100 crore as CCPS, converting at a fixed price in 18 months, locking in the entry price.',
     'Structures like this let investors protect the downside while giving promoters time and a known price.'),
    ('QIP, rights issue and preferential allotment',
     'Three ways a listed company raises equity. A QIP sells to institutions. A rights issue offers new shares to existing shareholders. A preferential allotment sells to chosen investors, often promoters.',
     'A QIP of 1,000 crore at a small discount to market is quick; a rights issue takes longer but keeps existing holders whole.',
     'The route reveals who the company wants as a shareholder and how urgent the need for cash is.'),
    ('Dry powder and the J-curve',
     'Dry powder is committed capital a fund has not yet invested. The J-curve is the typical dip in a fund\'s reported returns in early years (fees and write-downs) before gains arrive.',
     'A fund of 1,000 crore that has invested 600 has 400 crore of dry powder.',
     'Lots of dry powder means more buyers chasing deals, which can push prices up.'),
    ('Carried interest and the hurdle rate',
     'Carried interest is the share of profits (often 20%) that managers keep after investors earn a minimum return called the hurdle rate (often around 8% a year).',
     'Investors put in 100 and the fund returns 160. Profit is 60, and a 20% carry on profits above the hurdle goes to managers.',
     'It is why PE managers earn most from the upside of exits.'),
    ('P/E, forward P/E and PEG',
     'P/E is price divided by earnings per share. Forward P/E uses expected earnings. The PEG divides P/E by the growth rate, so fast growers can look fair even with a high P/E.',
     'Price 600, EPS 20: P/E 30. If earnings grow 30% a year, PEG = 30 / 30 = 1.',
     'Compare multiples within the same sector and growth range.'),
    ('Beta',
     'Beta measures how a stock has moved relative to the market. Above 1 means more volatile than the market; below 1, less.',
     'Beta 1.3: if the index falls 10%, the stock has tended to fall about 13%.',
     'Beta feeds the cost of equity in a valuation model.'),
    ('Working capital',
     'The money tied up in day-to-day operations: inventory and receivables minus payables. Growing businesses often need more of it.',
     'A distributor with 90 days of inventory and 60 days of credit to customers needs cash before it is paid.',
     'Lenders watch working capital because cash tied up here cannot repay debt.'),
    ('Tariffs and trade',
     'A tariff is a tax on imports. It raises the price of foreign goods, which can protect local producers but also lift costs and inflation.',
     'A 20% tariff on an imported part of 100 raises its landed cost to 120 before any other costs.',
     'Tariffs change margins, supply chains and which countries attract new factories.'),
    ('Quantitative easing and tightening',
     'In quantitative easing a central bank buys bonds to add money and push yields down. Quantitative tightening reverses it.',
     'If the central bank buys 100 of bonds, prices rise and yields fall, making borrowing cheaper.',
     'QE lowers discount rates, which supported asset prices; tightening works the other way.'),
    ('Greenshoe option',
     'A greenshoe lets underwriters sell up to about 15% more shares than the base IPO if demand is strong, and buy shares back if the price falls, to steady trading.',
     'A 1,000 crore base issue with a 15% greenshoe could grow to 1,150 crore.',
     'Signals strong demand and supports price stability after listing.'),
]
LESSON_BANK = [x for x in LESSON_BANK if not isinstance(x, str)]
