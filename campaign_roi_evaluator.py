"""Marketing campaign ROI evaluator."""
from dataclasses import dataclass

@dataclass
class Campaign:
    name: str
    spend: float
    impressions: int
    clicks: int
    conversions: int
    revenue: float

    @property
    def ctr(self): return self.clicks/self.impressions*100 if self.impressions else 0
    @property
    def cpc(self): return self.spend/self.clicks if self.clicks else 0
    @property
    def cvr(self): return self.conversions/self.clicks*100 if self.clicks else 0
    @property
    def cpa(self): return self.spend/self.conversions if self.conversions else float("inf")
    @property
    def roas(self): return self.revenue/self.spend if self.spend else 0
    @property
    def profit(self): return self.revenue - self.spend


def break_even_roas(gross_margin_pct):
    """ROAS needed to break even at a given gross margin."""
    return 100 / gross_margin_pct if gross_margin_pct else float("inf")

def scaled_profit(campaign, budget_multiplier):
    """Naive profit if spend and revenue scale linearly."""
    return campaign.profit * budget_multiplier

def efficiency_score(campaign):
    """Blend ROAS and conversion rate into one score."""
    return round(campaign.roas * 10 + campaign.cvr, 1)


def main():
    campaigns = [
        Campaign("Google Search", 25000, 180000, 7200, 540, 162000),
        Campaign("Instagram Reels", 18000, 420000, 8400, 336, 84000),
        Campaign("YouTube Ads", 12000, 300000, 3600, 144, 43200),
        Campaign("WhatsApp Broadcast", 4000, 20000, 2400, 360, 72000),
        Campaign("Influencer Post", 30000, 500000, 5000, 150, 37500),
    ]
    print(f"{'Campaign':<20}{'CTR%':>6}{'CPC':>7}{'CVR%':>6}{'CPA':>8}{'ROAS':>7}{'Profit':>10}")
    for c in sorted(campaigns, key=lambda x: x.roas, reverse=True):
        print(f"{c.name:<20}{c.ctr:>5.1f}%{c.cpc:>7.1f}{c.cvr:>5.1f}%{c.cpa:>8.0f}{c.roas:>6.1f}x{c.profit:>10,.0f}")
    total_spend = sum(c.spend for c in campaigns)
    total_rev = sum(c.revenue for c in campaigns)
    print(f"\nTotal spend Rs {total_spend:,.0f}, revenue Rs {total_rev:,.0f}, "
          f"blended ROAS {total_rev/total_spend:.2f}x")
    best = max(campaigns, key=lambda x: x.roas)
    worst = min(campaigns, key=lambda x: x.roas)
    print(f"Scale up: {best.name} ({best.roas:.1f}x ROAS)")
    print(f"Cut/fix:  {worst.name} ({worst.roas:.1f}x ROAS, profit Rs {worst.profit:,.0f})")
    print(f"Suggestion: shift 30% of {worst.name} budget (Rs {worst.spend*0.3:,.0f}) to {best.name}.")
    print(f"Break-even ROAS at 40% margin: {break_even_roas(40):.2f}x; best efficiency score {efficiency_score(best)}")
    assert best.roas > worst.roas

if __name__ == "__main__":
    main()
